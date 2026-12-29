#!/usr/bin/env python3
"""Check that every image a card points at actually loads on the live site.

A broken frame is the one failure a reader sees instantly, and it is invisible
to a local render: the file can be committed, or not, and the working tree looks
the same either way. This asks the host.

    python3 docs/notes/image-sweep.py            # the live site
    python3 docs/notes/image-sweep.py --base URL # any host serving the repo

Exit code is 1 when any image fails, so it can gate a push.
"""
import glob, json, sys, urllib.request, concurrent.futures

BASE = 'https://harshucheri.github.io/shelf/'
if '--base' in sys.argv:
    BASE = sys.argv[sys.argv.index('--base') + 1]
if not BASE.endswith('/'):
    BASE += '/'


def paths():
    out = set()
    for f in sorted(glob.glob('data/groups/*.json')):
        d = json.load(open(f))
        for c in d['categories']:
            for b in c['branches']:
                for p in b.get('picks', []):
                    for k in ('image', 'images'):
                        v = p.get(k)
                        if isinstance(v, str) and v:
                            out.add(v)
                        elif isinstance(v, list):
                            out.update(x for x in v if isinstance(x, str) and x)
    return sorted(out)


def check(path):
    url = BASE + path
    req = urllib.request.Request(url, method='HEAD')
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return path, r.status
    except Exception as e:
        code = getattr(e, 'code', None) or 0
        return path, code


def main():
    ps = paths()
    bad = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for path, code in ex.map(check, ps):
            if code != 200:
                bad.append((path, code))
    print('images %d   failing %d' % (len(ps), len(bad)))
    for path, code in bad:
        print('  %s  %s' % (code, path))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
