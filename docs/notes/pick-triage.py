#!/usr/bin/env python3
"""Sort every carded branch into three piles: clearly right, clearly wrong, cannot tell.

This is a triage, not a verdict. It reads the data the shelf already holds and
answers one question per branch: does this card look like the best product of its
kind, or like the one that cleared the gate? The signals are price against the
category's own median, entry-level words in the name, a thin rating sample, and a
reason line whose decisive claim is cheapness. Anything the signals cannot settle
goes to "cannot tell", which is the honest pile and the one a person should work
through first.

    python3 docs/notes/pick-triage.py            # counts and the wrong pile
    python3 docs/notes/pick-triage.py --all      # every branch, with its signals
"""
import glob
import json
import statistics
import sys

BUDGET_WORDS = ('basic', 'economy', 'entry', 'budget', 'cheap', 'value pack', 'combo pack',
                'student', 'mini', 'small', 'starter', 'everyday')
PRICE_CLAIMS = ('cheapest', 'cheaper than', 'the cheapest', 'costs less', 'lowest price',
                'for the price', 'at this price', 'value for money')

rows = []
for f in sorted(glob.glob('data/groups/*.json')):
    d = json.load(open(f))
    for c in d['categories']:
        prices = [p['price'] for b in c['branches'] for p in (b.get('picks') or []) if p.get('price')]
        med = statistics.median(prices) if prices else None
        for b in c['branches']:
            for p in (b.get('picks') or []):
                name = (p.get('name') or '').lower()
                why = (p.get('why') or '').lower()
                beat = (p.get('beat') or '').lower()
                ratio = (p['price'] / med) if (med and p.get('price')) else None
                flags = []
                if any(w in name for w in BUDGET_WORDS):
                    flags.append('entry-level word in the name')
                if any(w in why or w in beat for w in PRICE_CLAIMS):
                    flags.append('the reason leans on price')
                n = p.get('ratings') or 0
                if n and n < 100:
                    flags.append('thin rating sample (%d)' % n)
                if ratio is not None and ratio < 0.4:
                    flags.append('under 40%% of the category median (%.2f)' % ratio)
                if len(flags) >= 2:
                    pile = 'clearly wrong'
                elif not flags and ratio is not None and ratio >= 0.6 and len(prices) >= 3:
                    # a category with one or two cards has no field to be right against
                    pile = 'clearly right'
                else:
                    pile = 'cannot tell'
                rows.append({
                    'group': f.split('/')[-1].replace('.json', ''),
                    'category': c['slug'],
                    'branch': b['slug'],
                    'pick': (p.get('brand', '') + ' ' + p.get('name', ''))[:70],
                    'price': p.get('price'),
                    'median': med,
                    'ratio': round(ratio, 2) if ratio else None,
                    'flags': flags,
                    'pile': pile,
                })

piles = {}
for r in rows:
    piles.setdefault(r['pile'], []).append(r)
print('carded branches: %d' % len(rows))
for k in ('clearly right', 'clearly wrong', 'cannot tell'):
    print('  %-14s %d' % (k, len(piles.get(k, []))))
print()
print('CLEARLY WRONG (%d):' % len(piles.get('clearly wrong', [])))
for r in sorted(piles.get('clearly wrong', []), key=lambda x: (x['ratio'] if x['ratio'] is not None else 9)):
    print('  %-28s %-26s %-34s %8s  %s' % (
        r['category'], r['branch'], r['pick'][:34], r['price'], '; '.join(r['flags'])))

if '--all' in sys.argv:
    print()
    for k in ('cannot tell', 'clearly right'):
        print(k.upper())
        for r in piles.get(k, []):
            print('  %-28s %-26s %-34s %8s  %s' % (
                r['category'], r['branch'], r['pick'][:34], r['price'], '; '.join(r['flags'])))
