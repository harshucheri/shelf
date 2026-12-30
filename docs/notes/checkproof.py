#!/usr/bin/env python3
"""Proof check: the card's own proof line has to support the card's own numbers.

Rebuilt 29 Dec 2026 after the handover (the earlier copy lived in tmp/, which git
ignores, so it died with its author). Run before every push:

    python3 docs/notes/checkproof.py

Four failures, each one a card that tells a reader something its evidence does not:

  1. price missing from the proof line - the card says Rs X and the proof never
     mentions Rs X, so a reader checking the number has nowhere to go. This is the
     Colgate Visible White case (body Rs 172, proof Rs 237) that the old checker
     existed to catch.
  2. a rating with no count, or a count with no rating - half a rating line.
  3. a rating claimed while the proof says no count is claimed - the card renders
     a number the proof disowns. Found on both SleepyCat topper cards, 29 Dec.
  4. no read date in the proof - a proof line that does not say when it was read
     cannot go stale visibly.

A card with no photograph is not a failure. Since 29 Dec 2026 a photo gap is a fact
recorded on the card - the page prints one plain line saying no clean frame exists -
and never a reason the card does not exist. Only a missing price or a missing
composition can hold a card back. Photo-less cards are listed at the end so the
number stays visible.
"""
import json, glob, os, re, sys

PRICE = re.compile(r'Rs\.?\s?([\d,]+(?:\.\d+)?)')
DATE = re.compile(r'\b(?:19|20)\d\d\b')
DISOWN = re.compile(r'no count[^.]{0,80}claimed|no count is claimed', re.I)
# A face fact states what is in the thing; it does not sell it.
VERDICT = re.compile(r'\b(best|worst|wins?|beats?|worth|avoid|superior|excellent|great|perfect|ideal)\b', re.I)

def rs(v):
    return int(round(float(str(v).replace(',', ''))))

rows = []
for f in sorted(glob.glob('data/groups/*.json')):
    d = json.load(open(f))
    for c in d.get('categories', []):
        for b in c.get('branches', []):
            for p in b.get('picks') or []:
                rows.append((f, c['slug'], b['slug'], p))

fails = []
photo_less = []
for f, cslug, bslug, p in rows:
    where = '%s %s/%s %s' % (f.split('/')[-1], cslug, bslug, (p.get('name') or '')[:40])
    proof = p.get('proof') or ''
    if not p.get('url'):
        fails.append((where, 'no url'))
    imgs = list(p.get('images') or [])
    if p.get('image') and p['image'] not in imgs:
        imgs.append(p['image'])
    if not imgs:
        photo_less.append(where)
    for one in imgs:
        if not os.path.exists(one):
            fails.append((where, 'image file missing: %s' % one))
    if not proof:
        fails.append((where, 'no proof line'))
        continue
    prices = {rs(x) for x in PRICE.findall(proof)}
    if p.get('price') is not None and rs(p['price']) not in prices:
        fails.append((where, 'price Rs %s not in proof (proof has %s)' % (p['price'], sorted(prices) or 'none')))
    if p.get('rating') is not None and p.get('ratings') is None:
        fails.append((where, 'rating without a count'))
    if p.get('ratings') is not None and p.get('rating') is None:
        fails.append((where, 'count without a rating'))
    if p.get('rating') is not None and DISOWN.search(proof):
        fails.append((where, 'rating claimed but the proof says no count is claimed'))
    if not DATE.search(proof):
        fails.append((where, 'no read date in the proof'))
    # The face carries one printed fact about the product and nothing else
    # (Harsh, 30 Dec 2026: "don't write reason just list product"). A card with no
    # such fact, a fact long enough to truncate, or a fact that argues a verdict
    # instead of stating one is a failure.
    d = (p.get('distinct') or '').strip()
    if not d:
        fails.append((where, 'no distinguishing spec on the face'))
    elif len(d) > 95:
        fails.append((where, 'face spec is %d characters and will truncate at three lines' % len(d)))
    elif VERDICT.search(d):
        fails.append((where, 'face spec argues a verdict: %s' % d[:60]))

# The branch gate is no longer printed on the shelf: it stays in the data as the
# working criterion and is not held to a rendered length any more.

# The card face holds three plain lines at phone width (Harsh, 30 Dec 2026: two or
# three sentences, what the thing is and what it does, no essay). 150 characters is
# where a line truncates; about 95 is where a fourth line starts. This is a report,
# not a failure, so the count stays visible while the pass runs.
LONG = [r for r in rows if len(r[3].get('distinct') or '') > 95]
if LONG:
    print('\nReason runs past three lines (target 95 characters): %d' % len(LONG))
    for f, cslug, bslug, p in LONG[:12]:
        print('  %-70s %d chars' % ((p.get('brand') or '') + ' ' + (p.get('name') or '')[:34], len(p['distinct'])))

for w, why in fails:
    print('FAIL %-95s %s' % (w, why))
if photo_less:
    print('\nNo photograph (allowed, the card says so on the page): %d' % len(photo_less))
    for w in photo_less:
        print('  photo-less  %s' % w)
print('\n%d cards, %d failures, %d photo-less' % (len(rows), len(fails), len(photo_less)))
sys.exit(1 if fails else 0)
