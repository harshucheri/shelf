#!/usr/bin/env python3
"""Count the re-read ledger against the shelf.

    python3 docs/notes/reread-count.py

Prints the four numbers main asked for - re-read, passed, pulled, replaced -
against the number of cards actually on the shelf today.
"""
import json, glob

rows = [l.rstrip('\n').split('\t') for l in open('docs/notes/reread.tsv') if l.strip()]
head, body = rows[0], rows[1:]
cards = sum(len(b.get('picks') or [])
            for f in glob.glob('data/groups/*.json')
            for c in json.load(open(f))['categories'] for b in c['branches'])
from collections import Counter
c = Counter(r[5] for r in body)
print('cards on the shelf now: %d' % cards)
print('ledger rows: %d' % len(body))
for k in ('passed', 'replaced', 'pulled'):
    print('  %-9s %d' % (k, c.get(k, 0)))
print('re-read (all rows): %d of %d cards, %.0f%%' % (len(body), cards, 100.0 * len(body) / cards))

# ---- prose-versus-field rating scan (30 Dec 2026) -----------------------
# A rating that lives in a sentence is still a rating. A scan that reads only
# the field misses it, so this parses the prose too and flags disagreement.
#   python3 docs/notes/reread-count.py --ratings
import re, sys
if '--ratings' in sys.argv:
    PAT = re.compile(r'([0-5]\.\d)\s*(?:from|out of 5,? from)\s*([\d,]{1,9})', re.I)
    bad, disagree, silent_text = [], [], 0
    for f in sorted(glob.glob('data/groups/*.json')):
        d = json.load(open(f))
        for c in d['categories']:
            for b in c['branches']:
                for p in b.get('picks') or []:
                    txt = ' '.join(str(p.get(k) or '') for k in ('proof', 'evidenceNote', 'beat', 'does'))
                    m = PAT.search(txt)
                    if not m:
                        continue
                    r, n = float(m.group(1)), int(m.group(2).replace(',', ''))
                    field = p.get('rating')
                    if field is not None and abs(float(field) - r) > 0.001:
                        disagree.append((p['brand'], field, r, n))
                    if r < 4.0:
                        bad.append((p['brand'], r, n, f.split('/')[-1]))
                    elif n < 1000:
                        bad.append((p['brand'], r, n, f.split('/')[-1]))
    print('prose ratings found: %d below floor or thin' % len(bad))
    for x in bad:
        print('  %-22s %.1f from %d  %s' % (x[0], x[1], x[2], x[3]))
    print('field disagrees with prose: %d' % len(disagree))
    for x in disagree:
        print('  %-22s field %s, prose %.1f from %d' % x)
