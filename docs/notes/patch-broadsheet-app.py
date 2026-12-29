#!/usr/bin/env python3
"""Patch app.js: the Broadsheet group page and branch page.

Replaces group() and category() with the two-column Broadsheet markup, adds the
oldest-checked helpers, and makes the site footer two micro lines. Idempotent
enough for a single run; re-running replaces the same functions again.
"""
import re

src = open('app.js').read()


def replace_fn(src, name, new):
    i = src.index('function ' + name + '(')
    # walk back to the start of the line
    i = src.rindex('\n', 0, i) + 1
    j = src.index('{', i)
    depth = 0
    k = j
    while True:
        ch = src[k]
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0:
                break
        k += 1
    return src[:i] + new.strip() + src[k + 1:]


HELPERS = '''
  /* The date a branch, a category or the whole shelf was checked is the OLDEST
     pick under it, never the newest: a branch is only as current as its stalest
     card, and taking the newest date makes one fresh card cover a stale page. */
  const oldestOf = (picks) => picks.reduce((d, p) => (p.checked && (!d || p.checked < d) ? p.checked : d), '');
  const oldestUnder = (c) => oldestOf(c.branches.flatMap((b) => listPicks(b)));
  const siteOldest = () => oldestOf(allCats().flatMap((c) => c.branches.flatMap((b) => listPicks(b))));
'''

GROUP = '''
  /* ---------- group page, Broadsheet ---------- */
  /* Rules and type do the work that borders and shadows do elsewhere: a brass
     rule, the group name, the app's one sentence, then the index. The count is
     always "answered of total" in numerals, so the word "branch" never reaches
     the line and the singular fault cannot come back. */
  function group(s) {
    const g = groupBySlug(s);
    if (!g) return notFound();
    document.body.classList.add('bs');
    const rows = g.categories.map((c) => {
      const answered = picksOf(c).length;
      const total = c.branches.length;
      const dot = answered ? '<span class="dot" aria-hidden="true"></span>' : '';
      return `<a class="row${answered ? '' : ' off'}" href="#/c/${esc(c.slug)}">
        <span class="name">${esc(c.name)}</span><span class="lead" aria-hidden="true"></span>
        <span class="count">${dot}${answered} of ${total}</span></a>`;
    }).join('');
    view.innerHTML = `<div class="wrap fade">
      <div class="rule" aria-hidden="true"></div>
      <h1 class="group">${esc(g.name)}</h1>
      <p class="stand">One pick per branch where one answer is right. A second goes in only when it does a different job.</p>
      <nav class="index" aria-label="${esc(g.name)} categories">${rows}</nav>
    </div>`;
  }
'''

CATEGORY = '''
  /* ---------- branch page, Broadsheet ---------- */
  const backArrow = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M19 12H6M11 6l-6 6 6 6"/></svg>';

  /* The working behind a card - specs, proof, ratings, evidence note - stays on
     the page as one quiet disclosure under the buy bar. The face is four things;
     this is what a reader opens when they want to see how it was checked. */
  function bsCheck(p) {
    const bits = [];
    if (p.specs && p.specs.length) {
      bits.push(`<dl class="bs-specs">${p.specs.map((s) => `<dt>${esc(s.k)}</dt><dd>${esc(s.v)}</dd>`).join('')}</dl>`);
    }
    if (p.proof) bits.push(`<p>${esc(p.proof)}</p>`);
    const r = rateParts(p);
    if (r.text) bits.push(`<p>${r.on && p.rating ? esc(p.rating.toFixed(1)) + ' ' : ''}${esc(r.text)}</p>`);
    if (p.checked) bits.push(`<p>Price and ratings last checked ${esc(prettyDate(p.checked))}.</p>`);
    if (p.evidenceNote) bits.push(`<p>${esc(p.evidenceNote)}</p>`);
    if (!bits.length) return '';
    return `<details class="bs-check"><summary class="micro">How this was checked</summary><div class="bs-check-body">${bits.join('')}</div></details>`;
  }

  function bsCard(p, first) {
    const img = (p.images && p.images[0]) || '';
    const shot = img
      ? `<div class="shot"><img src="${esc(img)}" alt="${esc(p.brand)} ${esc(p.name)}" loading="${first ? 'eager' : 'lazy'}"></div>`
      : '<p class="bs-nophoto micro">No photograph of this exact product is clean enough to publish. Nothing is put in its place.</p>';
    const cap = p.pictureNote ? `<p class="bs-cap micro">${esc(p.pictureNote)}</p>` : '';
    const buy = p.url
      ? `<a class="buy" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer"><span>Buy at ${esc(p.store)}</span>${arrow}</a>`
      : '';
    return `<div class="pick">
      <div class="bs-plate">${shot}${cap}</div>
      <div class="body">
        <span class="cbrand">${esc(p.brand)}</span>
        <h3 class="name">${esc(p.name)}</h3>
        <div class="line"><span class="price">${p.price ? esc(inr(p.price)) : ''}</span><span class="store">${esc(p.store)}</span></div>
        <p class="why">${esc(shortReason(p))}</p>
        ${buy}
        ${bsCheck(p)}
      </div>
    </div>`;
  }

  function category(s) {
    const c = catBySlug(s);
    if (!c) return notFound();
    document.body.classList.add('bs');
    const g = DATA.groups.find((x) => x.categories.some((y) => y.slug === c.slug));
    const pickTotal = c.branches.reduce((n, b) => n + listPicks(b).length, 0);
    const oldest = oldestUnder(c);
    const meta = pickTotal
      ? `${pickTotal} ${pickTotal === 1 ? 'pick' : 'picks'} · Checked ${prettyDate(oldest)}`
      : 'Not checked yet';
    const rows = c.branches.map((b, i) => {
      const bg = (b.gate && b.gate !== c.gate) ? b.gate : (b.desc || '');
      const pl = listPicks(b);
      const head = `<div class="branch-head"><h2>${esc(b.name)}</h2><span class="micro">${String(i + 1).padStart(2, '0')}</span></div>`;
      const intro = bg ? `<p class="intro">${esc(bg)}</p>` : '';
      if (!pl.length) {
        return `<article class="branch" id="b-${esc(b.slug)}">${head}${intro}<p class="bs-wait micro">Not checked yet</p></article>`;
      }
      return `<article class="branch" id="b-${esc(b.slug)}">${head}${intro}${pl.map((p, k) => bsCard(p, i === 0 && k === 0)).join('')}</article>`;
    }).join('');
    view.innerHTML = `<div class="wrap fade">
      <a class="back" href="#/g/${esc(slug(g.name))}">${backArrow}${esc(g.name)}</a>
      <h1 class="cat">${esc(c.name)}</h1>
      ${c.blurb ? `<p class="blurb">${esc(c.blurb)}</p>` : ''}
      <p class="meta micro">${esc(meta)}</p>
      ${rows}
    </div>`;
  }
'''

src = replace_fn(src, 'group', GROUP)
src = replace_fn(src, 'category', CATEGORY)

# helpers, just before navigation
anchor = '  /* ---------- navigation ---------- */'
src = src.replace(anchor, HELPERS.strip('\n') + '\n\n' + anchor, 1)

# the footer: two micro lines, counts then picks and the oldest date
FOOT = '''
  /* The footer is two micro lines: what the shelf holds, then how much of it is
     answered and the oldest check behind any card. The one sentence about one
     pick per branch now sits under the group name, where it is read. */
  function setFoot() {
    const cats = allCats();
    const picks = cats.reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).length, 0), 0);
    const oldest = siteOldest();
    const counts = document.getElementById('footcounts');
    if (counts) counts.textContent = `${DATA.groups.length} groups · ${cats.length} categories · ${branchCount()} branches`;
    footmeta.textContent = `${picks} ${picks === 1 ? 'pick' : 'picks'} · checked ${oldest ? prettyDate(oldest) : DATA.built}`;
  }
'''
src = replace_fn(src, 'setFoot', FOOT)

# route(): the Broadsheet class is set by the two pages that use it
src = src.replace(
    "    document.body.classList.remove('is-home');",
    "    document.body.classList.remove('is-home');\n    document.body.classList.remove('bs');", 1)

open('app.js', 'w').write(src)
print('patched app.js', len(src.split('\n')), 'lines')
