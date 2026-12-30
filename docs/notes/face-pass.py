#!/usr/bin/env python3
"""List every card whose reason runs past three lines, grouped by category.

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
                w = p.get('why') or ''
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
