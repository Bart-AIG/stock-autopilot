"""Tests for analyst_target.py on a synthetic company."""
from datetime import date

import analyst_target as at

TODAY = date(2026, 12, 7)


def rec(pe_hist=None, eps_fy=None, gaap_fy=None, sector="Technology", sym="TEST", price=100.0):
    pe_hist = pe_hist or {2016 + i: 20 + i for i in range(10)}           # 20..29
    eps_fy = eps_fy or {2024: 4.0, 2025: 4.5, 2026: 5.0, 2027: 6.0, 2028: 7.0}
    gaap_fy = gaap_fy or {y: v for y, v in eps_fy.items() if y <= 2025}
    ratios = [{"date": f"{y}-12-31", "priceToEarningsRatio": v} for y, v in pe_hist.items()]
    est = [{"date": f"{y}-12-31", "epsAvg": v, "epsLow": v * 0.9, "epsHigh": v * 1.1}
           for y, v in eps_fy.items()]
    inc = [{"date": f"{y}-12-31", "epsDiluted": v, "netIncome": 100.0} for y, v in gaap_fy.items()]
    cf = [{"date": f"{y}-12-31", "freeCashFlow": 90.0} for y in gaap_fy]
    return {"symbol": sym, "profile": [{"price": price, "beta": 1.0, "sector": sector,
                                        "marketCap": price * 1e9}],
            "ratios": ratios, "estimates": est, "income": inc, "cash_flow": cf,
            "balance": [{"netDebt": 0}], "pt_consensus": [{"targetConsensus": 150.0}]}


def test_window_value_time_weights_fiscal_years():
    s, e = at.target_window(TODAY)
    v = at.window_value({date(2027, 12, 31): 6.0, date(2028, 12, 31): 7.0}, s, e)
    assert 6.0 <= v < 6.1                     # window ends 2027-12-07: almost all FY2027


def test_window_value_needs_coverage():
    s, e = at.target_window(TODAY)
    assert at.window_value({date(2025, 12, 31): 5.0}, s, e) is None


def test_base_uses_lower_of_5_and_10_year_median():
    m = at.multiples({date(2016 + i, 12, 31): 20 + i for i in range(10)}, TODAY)
    assert m["median_10y"] == 24.5 and m["median_5y"] == 27.0
    assert m["base"] == 24.5 and m["bear"] < m["base"] < m["bull"]


def test_adjusted_eps_restates_gaap_history():
    # Street EPS runs 2x GAAP: GAAP P/E 40 is an adjusted P/E of 20.
    r = rec(pe_hist={2016 + i: 40.0 for i in range(10)},
            gaap_fy={2023: 1.5, 2024: 2.0, 2025: 2.25})
    out = at.target(r, 0.045, TODAY)
    assert out["adj_to_gaap"] == 2.0
    assert abs(out["mult"]["base"] - 20.0) < 1e-6
    assert abs(out["methods"]["A_history"] - 20.0 * out["eps_target"]) < 0.01


def test_buy_price_meets_hurdle_and_reward_risk():
    out = at.target(rec(), 0.045, TODAY)
    base, bear, buy = out["base"], out["bear"], out["buy_price"]
    assert base / buy - 1 >= out["hurdle"] - 1e-6
    assert (base - buy) >= 2 * (buy - bear) - 0.02   # values are rounded to the cent
    assert bear < buy < base


def test_status_bands():
    assert at.status(80, 100, 85, 130).startswith("BELOW BEAR")
    assert at.status(95, 100, 70, 130) == "AT/BELOW BUY PRICE"
    assert at.status(108, 100, 70, 130).startswith("NEAR")
    assert at.status(140, 100, 70, 130).startswith("ABOVE BASE")
    assert at.status(120, 100, 70, 130) == "WAIT"


def test_hurdle_rises_with_beta():
    lo = at.cost_of_equity(0.4, 0.05)[0]
    hi = at.cost_of_equity(1.8, 0.05)[0]
    assert lo == 0.05 + 0.6 * at.ERP and hi > lo


def test_dcf_falls_when_rates_rise():
    assert at.dcf_value(5.0, 0.10, 0.10) < at.dcf_value(5.0, 0.10, 0.08)


def test_cyclical_peak_margin_blends_midcycle():
    r = rec(sector="Basic Materials")
    r["key_metrics"] = [{"date": f"{2016 + i}-12-31", "evToEBITDA": 8.0} for i in range(10)]
    r["income"] = [{"date": f"{2016 + i}-12-31", "ebitda": 20.0, "revenue": 100.0} for i in range(10)]
    r["estimates"] = [{"date": "2027-12-31", "ebitdaAvg": 40e9, "revenueAvg": 100e9}]
    out = at.target(r, 0.045, TODAY)
    assert out["method"] == "EV/EBITDA"
    assert any("peak EBITDA margin" in f for f in out["flags"])
    assert out["bear"] < out["base"]


def test_base_is_median_of_methods():
    out = at.target(rec(), 0.045, TODAY)
    vals = sorted(out["methods"].values())
    assert set(out["methods"]) == {"A_history", "B_growth", "C_dcf", "D_street"}
    assert abs(out["base"] - (vals[1] + vals[2]) / 2) < 0.01


def test_unit_scale_converts_adr_and_currency():
    r = rec()
    r["profile"][0]["price"] = 30.0
    r["ratios_ttm"] = [{"priceToEarningsRatioTTM": 20.0, "netIncomePerShareTTM": 50.0}]  # 1.5 USD/ADR vs 50 local
    assert abs(at.unit_scale(r) - 0.03) < 1e-9
    r["ratios_ttm"] = [{"priceToEarningsRatioTTM": 20.0, "netIncomePerShareTTM": 1.55}]
    assert at.unit_scale(r) == 1.0


def test_street_prefers_recent_targets():
    r = rec()
    r["pt_summary"] = [{"lastMonthAvgPriceTarget": 90, "lastMonthCount": 1,
                        "lastQuarterAvgPriceTarget": 120, "lastQuarterCount": 5}]
    assert at.street_recent(r) == (120, "last quarter, 5 targets")


def test_cyclicals_skip_growth_and_dcf():
    r = rec(sector="Basic Materials")
    r["key_metrics"] = [{"date": f"{2016 + i}-12-31", "evToEBITDA": 8.0} for i in range(10)]
    r["estimates"] += [{"date": "2027-12-31", "ebitdaAvg": 30e9, "revenueAvg": 100e9}]
    out = at.target(r, 0.045, TODAY)
    assert "B_growth" not in out["methods"] and "C_dcf" not in out["methods"]
