#!/usr/bin/env python3
"""List every card whose face spec runs past three lines, grouped by category.

    python3 docs/notes/face-pass.py            # counts by category
    python3 docs/notes/face-pass.py personal-care   # the cards in one group file

The card face holds two or three plain sentences (Harsh, 30 Dec 2026). About 95
characters is where a fourth line starts at phone width. This is the worklist for
the pass, not a checker; checkproof.py owns the gate.
"""
import json, glob, sys

LIM = 95
groups = sys.argv[1:] or None
tot = 0
for f in sorted(glob.glob('data/groups/*.json')):
    slug = f.split('/')[-1][:-5]
    if groups and slug not in groups:
        continue
    d = json.load(open(f))
    rows = []
    for c in d['categories']:
        for b in c['branches']:
            for p in b.get('picks') or []:
                w = p.get('distinct') or ''
                if len(w) > LIM:
                    rows.append((c['slug'], b['slug'], p, len(w)))
    if not rows:
        continue
    tot += len(rows)
    print('\n== %s  %d over %d' % (slug, len(rows), LIM))
    for cslug, bslug, p, n in rows:
        print('\n[%s/%s] %s | %s | Rs %s | %d' % (cslug, bslug, p.get('brand'), p.get('name'), p.get('price'), n))
        print('  WHY: %s' % p['why'])
        for s in (p.get('specs') or [])[:3]:
            print('  %s: %s' % (s['k'], s['v'][:110]))
print('\ntotal over %d: %d' % (LIM, tot))

# ---- one-fact worklist (rule added 30 Dec 2026) -------------------------
# A card that reads thin once the padding is gone was never standing on a
# comparison. Main's rule: when the re-read reaches a category and finds a
# one-fact card, the outcome is a comparison against something real or a
# replacement - never leaving it up because it survived the cut.
#   python3 docs/notes/face-pass.py --one-fact
if '--one-fact' in sys.argv:
    import re
    CMP = re.compile(r'\b(than|against|vs|because|so |twice|half|only|most|more|less|no |not |without|instead)\b', re.I)
    from collections import Counter
    per = Counter(); rows = []
    for f in sorted(glob.glob('data/groups/*.json')):
        d = json.load(open(f))
        for c in d['categories']:
            for b in c['branches']:
                for p in b.get('picks') or []:
                    w = p.get('distinct') or ''
                    if len(w) <= 85 and not CMP.search(w):
                        per[f.split('/')[-1][:-5]] += 1
                        rows.append((f.split('/')[-1][:-5], c['slug'], p['brand'], w))
    for k, v in per.most_common():
        print('%-32s %d' % (k, v))
    print('one-fact candidates: %d' % len(rows))
    for r in rows:
        print('  %-28s %-22s %-14s %s' % r)
