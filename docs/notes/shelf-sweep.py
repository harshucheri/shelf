#!/usr/bin/env python3
"""Shape sweep: every branch must look like what a reader sees.

A branch is one of:
  - carded: has at least one pick
  - closed: no picks, and an emptyHead naming the product type plus an empty note
States a closed branch's note may be in: market (no product clears the bar),
listing (the listing changed, went unbuyable, or disagrees with itself),
photograph (waiting on a clean frame), category (nothing of the right kind exists).

The sweep asserts shape, not vocabulary: it never searches for a placeholder
string, because a branch with real prose and no heading passes that search and
fails the reader.
"""
import json, glob, os, sys

GROUPS = sorted(glob.glob('data/groups/*.json'))
PLACEHOLDER = 'nothing worth a card yet'

def heading_names_type(h):
    """Hard test: a heading exists and is not a placeholder. Short headings are a
    soft flag, not a failure - 'Waiting on a joule rating' names its product in
    three words and is fine."""
    if not h: return False
    if h.strip().lower() == PLACEHOLDER: return False
    return True

def heading_soft(h):
    """Soft flag only: fewer than three words may mean the heading names a state
    rather than a product type."""
    return bool(h) and len(h.split()) < 3

def state(note):
    n = (note or '').lower()
    if not n: return 'none'
    if 'photograph' in n or 'photo' in n: return 'photograph'
    if 'out of stock' in n or 'unbuyable' in n or 'no longer' in n or 'disagree' in n or 'stopped being' in n: return 'listing'
    if 'pharmacy' in n or 'not a shelf pick' in n or 'belongs in' in n or 'not here' in n: return 'category'
    return 'market'

rows, bad = [], []
for f in GROUPS:
    try: d = json.load(open(f))
    except Exception as e:
        bad.append((f, '-', 'file does not parse: %s' % e)); continue
    for c in d.get('categories', []):
        for b in c.get('branches', []):
            picks = b.get('picks') or []
            h, e = b.get('emptyHead') or '', b.get('empty') or ''
            if picks:
                rows.append((f, b['slug'], 'carded', len(picks), ''))
                continue
            # Since 30 Dec 2026 a branch with nothing in it is simply empty on the
            # shelf: no note, no standard, no "nothing to card" head (Harsh: "don't
            # write reason just list product"). The sweep now only asserts that the
            # branch has a name to print, and that no leftover note argues at the
            # reader from the data.
            probs = []
            soft = []
            if not (b.get('name') or '').strip(): probs.append('no name')
            if h or e: probs.append('note still in the data')
            rows.append((f, b['slug'], 'closed', 0, '; '.join(probs + soft)))
            if probs: bad.append((f, b['slug'], '; '.join(probs)))

total = len(rows)
carded = sum(1 for r in rows if r[2] == 'carded')
print('branches %d   carded %d   closed %d   shape failures %d' % (total, carded, total - carded, len(bad)))
per = {}
for f, slug, kind, n, probs in rows:
    per.setdefault(os.path.basename(f), [0, 0, 0])
    per[os.path.basename(f)][0] += 1
    per[os.path.basename(f)][1] += 1 if kind == 'carded' else 0
    per[os.path.basename(f)][2] += 1 if probs else 0
for k in sorted(per):
    t, c, b = per[k]
    print('  %-34s %3d branches  %3d carded  %2d shape failures' % (k, t, c, b))
print('\nSHAPE FAILURES')
for f, slug, probs in bad:
    print('  %-30s %-38s %s' % (os.path.basename(f), slug, probs))
sys.exit(1 if bad else 0)
