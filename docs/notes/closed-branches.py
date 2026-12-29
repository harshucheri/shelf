#!/usr/bin/env python3
"""Sort every closed branch on the shelf by which kind of fact closed it.

Writes docs/notes/closed-branches.md. Run from the repo root:
    python3 docs/notes/closed-branches.py

Three kinds, in the order they are worth re-checking:
  photo    a pick is chosen and only a usable photograph is missing
  listing  a fact about one listing - it went out of stock, it stopped
           naming its model, the listing changed hands
  market   a fact about the market - no sample big enough, no maker prints
           the figure the card needs, the thing is not sold here at all
The first two are re-checked on the next pass. The third holds until
something in the world moves, so it is not worth spending a check on.
"""
import json, glob, re, subprocess

PHOTO = re.compile(r'photo|frame of|clean frame|picture is missing', re.I)
UNBUILT = re.compile(r'^not built yet$', re.I)
LISTING = re.compile(r'out of stock|unbuyable|changed hands|'
                     r'listing does not name|listing disagrees', re.I)
SPEC = re.compile(r'prints? no|states no|no stated|names no|prints the word|'
                  r'does not print|none of them prints|none gives|'
                  r'no listing here gives|waits for a maker who prints|'
                  r'neither prints|no .* standard|no certification', re.I)
SAMPLE = re.compile(r'rating|owner|sample|buyer|count|rated|review', re.I)


def tail(text, n=400):
    return re.sub(r'\s+', ' ', text or '').strip()[-n:]


def classify(head, body):
    if PHOTO.search(head or ''):
        return 'photo'
    if UNBUILT.match((head or '').strip()):
        return 'market'
    if LISTING.search(head or ''):
        return 'listing'
    t = tail(body)
    if SPEC.search(t):
        return 'market'
    if SAMPLE.search(t):
        return 'market'
    return 'market'


def main():
    rows = []
    for path in sorted(glob.glob('data/groups/*.json')):
        group = path.split('/')[-1].replace('.json', '')
        data = json.load(open(path))
        for cat in data['categories']:
            for b in cat['branches']:
                if b.get('picks'):
                    continue
                head = b.get('emptyHead') or ''
                rows.append({
                    'kind': classify(head, b.get('empty')),
                    'group': group,
                    'category': cat['name'],
                    'slug': b['slug'],
                    'head': head,
                    'unbuilt': bool(UNBUILT.match(head.strip())),
                })
    total = 0
    carded = 0
    for path in glob.glob('data/groups/*.json'):
        for cat in json.load(open(path))['categories']:
            for b in cat['branches']:
                total += 1
                carded += 1 if b.get('picks') else 0
    try:
        rev = subprocess.check_output(['git', 'rev-parse', '--short', 'HEAD'],
                                      text=True).strip()
    except Exception:
        rev = 'working tree'
    order = {'photo': 0, 'listing': 1, 'market': 2}
    rows.sort(key=lambda r: (order[r['kind']], r['group'], r['category'], r['slug']))
    counts = {k: sum(1 for r in rows if r['kind'] == k) for k in order}
    out = []
    w = out.append
    w('# Which kind of fact closed each branch')
    w('')
    w('Snapshot at commit `%s`. The shelf holds %d branches, %d carded, %d closed.'
      % (rev, total, carded, len(rows)))
    w('Regenerate with `python3 docs/notes/closed-branches.py`; the labels come from'
      ' each branch\'s own heading and closing note, so they move when the notes do.')
    w('')
    w('## The kinds')
    w('')
    w('| kind | closed by | worth re-checking |')
    w('| --- | --- | --- |')
    w('| photo | a pick is chosen and only a usable photograph is missing | every pass |')
    w('| listing | one listing: out of stock, no longer naming its model, changed hands | every pass |')
    w('| market | no sample big enough, no maker prints the figure the card needs,'
      ' the thing is not sold here | when the world moves |')
    w('')
    w('%d photo, %d listing, %d market. A branch under market that says'
      ' "Not built yet" has not been judged at all - nobody has worked it - and is'
      ' marked in the reason column.' % (counts['photo'], counts['listing'], counts['market']))
    w('')
    for kind, title in (('photo', 'Closed on a photograph'),
                        ('listing', 'Closed on a listing'),
                        ('market', 'Closed on the market')):
        sel = [r for r in rows if r['kind'] == kind]
        if not sel:
            continue
        w('## %s (%d)' % (title, len(sel)))
        w('')
        w('| group | category | branch | what holds it |')
        w('| --- | --- | --- | --- |')
        for r in sel:
            head = r['head'].replace('|', '/')
            if r['unbuilt']:
                head = 'Not built yet - never worked'
            w('| %s | %s | %s | %s |' % (r['group'], r['category'], r['slug'], head))
        w('')
    open('docs/notes/closed-branches.md', 'w').write('\n'.join(out) + '\n')
    print('wrote docs/notes/closed-branches.md:', counts, 'total', len(rows))


if __name__ == '__main__':
    main()
