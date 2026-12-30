#!/usr/bin/env python3
"""Build broadsheet.css from the design agent's shelf-a.css.

The design agent's file is the source of truth for every value; this script only
maps it onto the app's existing shell class names and scopes every selector to
body.bs, so the home, index and product pages are untouched. Run it whenever a
new shelf-a.css arrives:

    python3 docs/notes/build-broadsheet-css.py /downloads/shelf-a.css
"""
import re
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else '/downloads/shelf-a-c748a4e7.css'
OUT = 'broadsheet.css'
src = open(SRC).read()

light = re.search(r':root \{(.*?)\n\}', src, re.S).group(1)
dark = re.search(r'@media \(prefers-color-scheme: dark\) \{\n  :root \{(.*?)\n  \}\n\}', src, re.S).group(1)
body = re.sub(r'@media \(prefers-color-scheme: dark\) \{\n  :root \{.*?\n  \}\n\}', '', src, flags=re.S)
# the desktop block carries a one-line :root of its own; drop every :root rule, single or multi-line
body = re.sub(r':root \{[^}]*\}', '', body)
body = re.sub(r':root \{.*?\n\}', '', body, flags=re.S)

TOKENS = ['paper', 'ink2', 'ink3', 'ink', 'line2', 'line', 'card', 'brass',
          'leader', 'buy-hover', 'serif', 'sans', 'gutter', 'head', 'radius']


def rename(block):
    for t in TOKENS:
        block = block.replace('--' + t + ':', '--bs-' + t + ':')
    return block


light, dark = rename(light), rename(dark)
body = re.sub(r'var\(--(' + '|'.join(TOKENS) + r')\)',
              lambda m: 'var(--bs-' + m.group(1) + ')', body)

# the app's own class names for the shell and the card's brand line
body = body.replace('.top {', '.topbar {').replace('  .top {', '  .topbar {')
body = re.sub(r'^\.word \{', '.brand-word {', body, flags=re.M)
body = re.sub(r'^\.search \{', '.q {', body, flags=re.M)
body = re.sub(r'^\.search::placeholder', '.q::placeholder', body, flags=re.M)
body = re.sub(r'^\.search:focus', '.q:focus', body, flags=re.M)
body = re.sub(r'^\.brand \{', '.cbrand {', body, flags=re.M)
# the site footer is the shell's, styled at the end of this file
body = '\n'.join(l for l in body.split('\n') if not l.strip().startswith('.foot '))

out = []
for line in body.split('\n'):
    s = line.strip()
    if '{' in s and not s.startswith('@') and not s.startswith('/*') and not s.startswith('*'):
        i = line.index('{')
        head, tail = line[:i], line[i:]
        h = head.strip()
        if h and not h.startswith('from') and not h.startswith('to'):
            parts = [x.strip() for x in h.split(',')]
            indent = line[:len(line) - len(line.lstrip())]
            line = indent + 'body.bs ' + ', body.bs '.join(parts) + ' ' + tail
    out.append(line)
body = '\n'.join(out)

HEADER = '''/* Shelf - direction A, "Broadsheet", for the group page and the branch page only.
   Every value here is the design agent's shelf-a.css, which is the source of truth;
   every selector is scoped to body.bs so no other page in the app is touched.
   Built by docs/notes/build-broadsheet-css.py - edit that, not this file. */

@font-face{font-family:"Newsreader";src:url("./fonts/newsreader-400.woff2") format("woff2");
  font-weight:400;font-style:normal;font-display:swap;}
@font-face{font-family:"Inter";src:url("./fonts/inter-400.woff2") format("woff2");
  font-weight:400 600;font-style:normal;font-display:swap;}

body.bs {
'''

FOOTER = '''
/* ---------- the shell on these two pages: no rail, no chips, a two-line foot ---------- */
/* The rail is hidden on these pages, so the shell must stop being the two-column
   grid that holds it. Left as a grid, .main lands in the 296px rail track and the
   whole page renders in a 296px column with the real content column left empty -
   which is what broke the chimneys page at 1280 on 29 Dec. */
body.bs .shell { display: block; grid-template-columns: none; grid-template-rows: none; }
body.bs .main { width: 100%; }
body.bs .rail, body.bs .chips { display: none; }
/* styles.css hides the wordmark at 1080 because the rail carries it there; on
   these pages the top bar carries it, so it comes back. */
body.bs .brand { display: inline-flex; }
body.bs .topbar { justify-content: flex-start; border-bottom: 1px solid var(--bs-line); }

/* A maker's hero shot on black: the frame has to be black too, and the picture
   has to fill it. Left on white the shot reads as a grey box with a black
   stripe in it - a rendering fault, not a dark product photograph - which is
   what the Ultra 4 card looked like at 390 on 30 Dec. Only cards whose source
   photograph is a dark hero get the class; every other card keeps the white
   plate it was designed on. */
body.bs .shot.dark { background: #000; }
body.bs .shot.dark img { height: 100%; max-height: none; object-fit: cover; object-position: center; }
body.bs .searchwrap { flex: 1 1 auto; max-width: none; margin: 0 0 0 16px; }
body.bs .foot { padding: 0; }
body.bs .foot-in { max-width: none; margin: 0; padding: 0 var(--bs-gutter) 48px; border-top: 0; }
body.bs .foot .footlines { display: flex; flex-direction: column; gap: 7px; }
body.bs .foot .micro { color: var(--bs-ink3); }
body.bs .view { padding: 0; }

/* The plate takes the photograph's own shape instead of a fixed 24/25.
   The design's assets were cropped to that ratio; this shelf's are not - a
   studio stroller shot is 0.73 wide, and forcing 24/25 on it with cover cut the
   canopy off. The intent in the brief is a plate that bleeds to both edges with
   a hairline top and bottom and never crops the product, so the ratio follows
   the file and nothing is cut, contained or padded. */
body.bs .shot { aspect-ratio: auto; border-left: 1px solid var(--bs-line); border-right: 1px solid var(--bs-line); }
/* A tall studio shot - the 201 litre fridge is 2.3:1 - would otherwise run past
   a phone screen before the reader reaches the name. Capped at 62% of the
   viewport, and where the cap bites the crop comes off the top and bottom with
   the top anchored, because the top of a product is what identifies it. */
body.bs .shot img { width: 100%; height: auto; max-height: 62vh; object-fit: cover; object-position: center top; }
@media (min-width: 720px) {
  body.bs .shot { aspect-ratio: auto; max-height: none; }
  body.bs .shot img { max-height: 70vh; object-position: center top; }
}

/* ---------- the working behind a card, one quiet disclosure ---------- */
body.bs .bs-plate { min-width: 0; }
body.bs .bs-cap { margin-top: 10px; color: var(--bs-ink3); letter-spacing: .1em; line-height: 1.5; }
body.bs .bs-nophoto { margin-top: 26px; color: var(--bs-ink3); letter-spacing: .1em; line-height: 1.5; }
body.bs .bs-wait { margin-top: 14px; color: var(--bs-ink3); }
body.bs .bs-check { margin-top: 22px; border-top: 1px solid var(--bs-line); padding-top: 12px; }
body.bs .bs-check summary { cursor: pointer; list-style: none; color: var(--bs-ink3); }
body.bs .bs-check summary::-webkit-details-marker { display: none; }
body.bs .bs-check summary::after { content: " +"; }
body.bs .bs-check[open] summary::after { content: " \2212"; }
body.bs .bs-check-body { padding-top: 12px; }
body.bs .bs-check-body p { font: 400 13.5px/1.65 var(--bs-sans); color: var(--bs-ink2); max-width: 46ch; margin-top: 10px; }
body.bs .bs-specs { display: grid; grid-template-columns: minmax(0,11ch) minmax(0,1fr); gap: 6px 12px;
  font: 400 13.5px/1.5 var(--bs-sans); color: var(--bs-ink2); }
body.bs .bs-specs dt { font: 500 9.5px/1.7 var(--bs-sans); letter-spacing: .14em; text-transform: uppercase; color: var(--bs-ink3); }
body.bs .bs-specs dd { margin: 0; }

/* the footer's micro lines, on every page: the shell keeps one footer */
.foot .micro { font: 500 9.5px/1.4 var(--sans); letter-spacing: .18em; text-transform: uppercase;
  color: var(--ink-3); font-variant-numeric: tabular-nums; }

@media (min-width: 720px) {
  body.bs .foot-in { max-width: 940px; margin: 0 auto; padding: 0 var(--bs-gutter) 72px; }
}
'''

with open(OUT, 'w') as f:
    f.write(HEADER)
    f.write('\n'.join('  ' + l.strip() for l in light.strip().split('\n') if l.strip()))
    f.write('\n}\n@media (prefers-color-scheme: dark) {\nbody.bs {\n')
    f.write('\n'.join('  ' + l.strip() for l in dark.strip().split('\n') if l.strip()))
    f.write('\n}\n}\n\n')
    f.write(body.strip())
    f.write('\n' + FOOTER)
print('wrote', OUT, len(open(OUT).read().split('\n')), 'lines')
