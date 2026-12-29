#!/usr/bin/env python3
"""Blurb sweep: a category blurb must not carry a score.

A blurb says what the category is for and what a buyer is choosing between. A
rating, a buyer count or a threshold sitting next to a verdict word is the same
defect as a branch whose heading is a judgement: it goes stale the moment a
listing changes and nobody re-reads a blurb. Where the number is the reason a
branch is closed, it belongs in the branch note, where the check can see it.
"""
import json, glob, re, sys

RATING = re.compile(r'(?<![\d.])[1-5]\.\d(?![\d])')
COUNT = re.compile(r'\b\d{1,3}(?:,\d{3})+\b|\b\d{3,}\s*(?:ratings|reviews|buyers|owners)\b|\bthousands\b|\bhundreds\b', re.I)
THRESHOLD = re.compile(r'\b(?:or below|or above|and below|and above|under \d|over \d|below [1-5]|above [1-5]|at exactly [1-5])', re.I)
VERDICT = re.compile(r'\b(sell|sells|sold|wins|win|best|worst|clear|clears|worth|avoid|beats?|beat)\b', re.I)

hits = []
total = 0
for f in sorted(glob.glob('data/groups/*.json')):
    d = json.load(open(f))
    for c in d.get('categories', []):
        total += 1
        b = c.get('blurb') or ''
        flags = []
        if RATING.search(b): flags.append('rating')
        if COUNT.search(b): flags.append('count')
        if THRESHOLD.search(b): flags.append('threshold')
        verdict = bool(VERDICT.search(b))
        if flags and verdict:
            hits.append((f.split('/')[-1], c.get('slug'), ','.join(flags), b.strip()))

print('blurbs %d   with a number beside a verdict %d' % (total, len(hits)))
for f, slug, flags, b in hits:
    print('  %-30s %-28s [%s] %s' % (f, slug, flags, b[:220]))
sys.exit(1 if hits else 0)
