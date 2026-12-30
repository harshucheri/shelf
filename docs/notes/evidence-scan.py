#!/usr/bin/env python3
"""Classify every card by what its evidence rests on.

    python3 docs/notes/evidence-scan.py

Three classes, from the card's own proof and evidenceNote text:
  maker      - names the maker's own document (spec sheet, manual, IFU, lab
               report, certificate, the maker's own page or domain)
  retailer   - names only a marketplace or retailer page
  unclear    - neither, or a phrase too vague to tell

The re-read rule (30 Dec 2026): a card standing on a retailer page alone fails
test (a) until the maker's document is read or the card says the maker
publishes none.
"""
import json, glob, re, sys

MAKER = re.compile(r"(maker'?s? (own )?(page|site|document|spec|specification|manual|datasheet)|"
                   r"instruction|IFU|lab report|NABL|certificate|spec sheet|datasheet|"
                   r"\bprint(ed|s)\b.*(maker|label|pack)|maker prints|the maker'?s own)", re.I)
RETAIL = re.compile(r"(amazon\.in|flipkart|bigbasket|zepto|blinkit|instamart|nykaa|1mg|croma|"
                    r"reliance digital|vijay sales|tata cliq|myntra|ajio)", re.I)

rows = []
for f in sorted(glob.glob('data/groups/*.json')):
    d = json.load(open(f))
    for c in d['categories']:
        for b in c['branches']:
            for p in b.get('picks') or []:
                txt = ' '.join(str(p.get(k) or '') for k in ('proof', 'evidenceNote'))
                has_m, has_r = bool(MAKER.search(txt)), bool(RETAIL.search(txt))
                cls = 'maker' if has_m else ('retailer' if has_r else 'unclear')
                rows.append((cls, f.split('/')[-1][:-5], c['slug'], p['brand']))

from collections import Counter
print(Counter(r[0] for r in rows))
if '--list' in sys.argv:
    want = sys.argv[sys.argv.index('--list') + 1] if len(sys.argv) > sys.argv.index('--list') + 1 else 'retailer'
    for r in rows:
        if r[0] == want:
            print('  %-28s %-22s %s' % (r[1], r[2], r[3]))
