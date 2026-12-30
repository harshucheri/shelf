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
