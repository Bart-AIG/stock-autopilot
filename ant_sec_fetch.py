"""Fetch Anthropic (ANT) IPO filings from SEC EDGAR for the lock-up schedule (research input).

Runs on the GitHub runner (this sandbox cannot reach sec.gov). Writes plain text of each
filing's main documents to data/ant/, plus an excerpt file of every paragraph that mentions
the lock-up, market standoff, or share counts, so a session can read the primary source.
"""
import html
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser

CIK = '2130357'
UA = 'stock-autopilot-research research@example.com'
FILINGS = {
    '424B4': '0001628280-26-074944',
    '8K_2026-11-25': '0001628280-26-075973',
    'FWP_A': '0001628280-26-073040',
    'FWP_B': '0001628280-26-073045',
    'S1A_2026-11-17': '0001628280-26-074338',
}
OUT = 'data/ant'
KEYS = re.compile(r'lock-?up|market stand-?off|eligible for (public )?sale|release[ds]? (from|of)|'
                  r'shares outstanding|outstanding after this offering|Class N|early release|'
                  r'trading day|earnings release', re.I)


def get(url):
    r = subprocess.run(['curl', '-sSL', '--compressed', '--retry', '4', '--max-time', '120',
                        '-A', UA, url], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f'{url}: {r.stderr.decode(errors="ignore")[:300]}')
    return r.stdout


class Text(HTMLParser):
    BLOCK = {'p', 'div', 'br', 'tr', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'table'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ('script', 'style'):
            self.skip += 1
        elif tag in ('td', 'th'):
            self.parts.append(' | ')
        elif tag in self.BLOCK:
            self.parts.append('\n')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        elif tag in self.BLOCK:
            self.parts.append('\n')

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def to_text(raw):
    p = Text()
    p.feed(raw.decode('utf-8', errors='ignore'))
    t = ''.join(p.parts).replace('\xa0', ' ')
    t = re.sub(r'[ \t]+', ' ', t)
    t = re.sub(r'( \| )+', ' | ', t)
    t = re.sub(r'\n\s*\n+', '\n\n', t)
    return t.strip()


def main():
    os.makedirs(OUT, exist_ok=True)
    log = {}
    for name, acc in FILINGS.items():
        base = f'https://www.sec.gov/Archives/edgar/data/{CIK}/{acc.replace("-", "")}'
        try:
            idx = json.loads(get(f'{base}/index.json'))
        except Exception as e:  # noqa: BLE001
            log[name] = f'index failed: {e}'
            print(name, log[name])
            continue
        # Main .htm documents only: the full-submission .txt bundles run to 90-130 MB (over GitHub's
        # 100 MB file limit) and the -index pages carry nothing.
        items = [i for i in idx['directory']['item'] if i['name'].lower().endswith(('.htm', '.html'))
                 and '-index' not in i['name'] and not re.fullmatch(r'R\d+\.htm', i['name'])]
        log[name] = []
        for it in items:
            try:
                raw = get(f'{base}/{it["name"]}')
            except Exception as e:  # noqa: BLE001
                log[name].append(f'{it["name"]}: {e}')
                continue
            text = to_text(raw) if not it['name'].endswith('.txt') else raw.decode(errors='ignore')
            stem = f'{name}__{re.sub(r"[^A-Za-z0-9_.-]", "_", it["name"])}'
            with open(f'{OUT}/{stem}.txt', 'w', encoding='utf-8') as f:
                f.write(text)
            paras = [p.strip() for p in text.split('\n\n') if KEYS.search(p)]
            with open(f'{OUT}/{stem}.excerpts.txt', 'w', encoding='utf-8') as f:
                f.write('\n\n---\n\n'.join(paras))
            log[name].append(f'{it["name"]}: {len(text)} chars, {len(paras)} excerpt paragraphs')
            print(name, log[name][-1])
    with open(f'{OUT}/fetch_log.json', 'w') as f:
        json.dump(log, f, indent=1)
    return 0


if __name__ == '__main__':
    sys.exit(main())
