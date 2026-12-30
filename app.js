/* Shelf — one pick per branch. */
(() => {
  const view = document.getElementById('view');
  const rail = document.getElementById('rail');
  const chips = document.getElementById('chips');
  const footmeta = document.getElementById('footmeta');
  const topbar = document.getElementById('topbar');
  let DATA = null;
  let DATAHASH = '';

  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  /* A price with paise prints both digits: a single trailing digit reads as a
     number that got cut off. Whole-rupee prices stay whole. */
  const inr = (n) => {
    const v = Number(n);
    const paise = Math.round(v * 100) % 100;
    return '₹' + v.toLocaleString('en-IN', paise ? { minimumFractionDigits: 2, maximumFractionDigits: 2 } : { maximumFractionDigits: 0 });
  };
  /* A title never breaks between a number and its unit: "22 kg" on two lines
     reads as a mistake, and it will happen on hundreds of cards without this.
     A non-breaking space is the fix, applied at render so the data stays plain. */
  const nb = (x) => String(x == null ? '' : x).replace(/(\d)\s+(kg|g|cm|mm|km|ml|L|l|GB|TB|MB|kW|W|V|mAh|in|inch|ft|hours?|hrs?|years?|yrs?)\b/g, '$1\u00a0$2');
  /* The build stamp is the ?v= this page loaded with, printed in the footer so a
     reader can tell a stale tab from a broken page without opening devtools. Two
     stale tabs in one night is the reason it exists. */
  const BUILD = (() => {
    const el = [...document.scripts].find((x) => /app\.js/.test(x.src || ''));
    const m = el && (el.src.match(/[?&]v=(\d{12})/) || [])[1];
    if (!m) return '';
    const d = new Date(Date.UTC(+m.slice(0, 4), +m.slice(4, 6) - 1, +m.slice(6, 8), +m.slice(8, 10), +m.slice(10, 12)));
    /* Printed in the reader's timezone, not UTC: the number in ?v= is UTC, and
       showing it unlabelled read as local time five and a half hours out. */
    return d.toLocaleString('en-GB', { day: 'numeric', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit', timeZone: 'Asia/Kolkata' }) + ' IST';
  })();
  /* The data stamp: a short hash of every byte the page loaded, printed beside
     the build so two open tabs can be compared at a glance. The ?v= build only
     moves when the app itself changes, which is why a night of data pushes left
     the footer reading the same date - a stale tab and a fresh one looked
     identical. The hash moves whenever any group file, price or reason line does. */
  const dataHash = (o) => {
    const s = JSON.stringify(o);
    let h = 0x811c9dc5;
    for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 0x01000193); }
    return (h >>> 0).toString(16).padStart(8, '0').slice(0, 6);
  };
  const count = (n) => Number(n).toLocaleString('en-IN');
  const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

  const star = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9z"/></svg>';
  // Rating line: names where the count comes from, and says so when there is no public count.
  function rateParts(p) {
    // A score with no count of its own is still evidence: show it, and say what the count really is.
    // With no count at all, say what the page does, never what the market does: an unread page is not an absent rating.
    if (!p.ratings) {
      if (p.rating) return { on: true, text: p.ratingsNote || 'count shared across variants, so none is claimed' };
      return { on: false, text: p.ratingsNote || 'sold direct from the maker, no rating published on the maker page' };
    }
    // A note that already opens with the rating and count replaces the prefix rather than following it.
    if (p.ratingsNote && /^\d(?:\.\d)?\s+from\s/.test(p.ratingsNote)) return { on: false, text: p.ratingsNote };
    const bits = [];
    if (p.ratingsNote) bits.push(p.ratingsNote);
    // The source belongs next to the number: name it unless the note already does.
    const namesStore = p.store && p.ratingsNote && p.ratingsNote.toLowerCase().includes(String(p.store).toLowerCase());
    if (p.store && !namesStore) bits.push('on ' + p.store);
    return { on: !!p.rating, text: count(p.ratings) + ' ' + (p.countLabel || 'ratings') + (bits.length ? ' ' + bits.join(' ') : '') };
  }
  const check = '<svg class="gate-mark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>';
  const arrow = '<svg class="arrow" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>';

  /* One buy action per card, in one place: directly under the price, so the price
     and the way to buy are read together and nobody has to scroll a long card to
     find the shop. Same treatment on every card in every category. */

  /* The card's argument, four lines at most: why this is the pick. A card that
     needs more than four lines to justify itself is a pick that is not clear
     enough, so this takes the written reason when a card has one and otherwise
     the first two sentences of the printed-fact paragraph. */
  /* Everything that is not the card's four things - what it is, what it costs, why
     this one, and the buy button - lives behind one small disclosure, so a reader
     who wants the working can open it and a reader who does not never sees it. */
  function checkDisclosure(p, photoNote) {
    const r = rateParts(p);
    const bits = [];
    /* A count in the tens is not a rating, it is a handful of people. Below 100 the
       line says so plainly; below 20 it never appears on the card face at all, which
       is why the rating lives here in the disclosure and nowhere else. */
    const n = p.ratings || 0;
    const thin = n && n < 100 ? (n < 20 ? ' - too few to weigh, the printed fact is the evidence' : ' - a thin sample, so the printed fact is the evidence') : '';
    if (r.on || r.text) bits.push(`<p class="d-rate">${r.on ? star : ''}<b>${r.on ? esc(p.rating.toFixed(1)) : ''}</b> ${esc(r.text)}${esc(thin)}</p>`);
    if (p.proof) bits.push(`<p class="d-proof">${esc(p.proof)}</p>`);
    if (p.checked) bits.push(`<p class="d-line">Price and ratings last checked ${esc(prettyDate(p.checked))}.</p>`);
    if (p.evidenceNote) bits.push(`<p class="d-line">${esc(p.evidenceNote)}</p>`);
    if (photoNote) bits.push(photoNote);
    if (!bits.length) return '';
    return `<details class="checked"><summary>How this was checked</summary><div class="checked-body">${bits.join('')}</div></details>`;
  }

  /* The branch page is an intro and then cards. The standard behind the branch is
     worth keeping but it belongs behind a link, not in eight lines above the first
     card. */
  function judgeLine(c, b) {
    const intro = (b.gate || b.desc || '').trim();
    const standard = (c.gate || '').trim();
    if (!standard || standard === intro) return '';
    return `<details class="judge"><summary>How we judge this<span class="more-x" aria-hidden="true"></span></summary><p>${esc(standard)}</p></details>`;
  }

  /* The rating belongs on the card face when there is a real count behind it:
     a count in the tens is a handful of people, so the line says so. Below twenty
     the number never appears on the face, and the disclosure carries the working. */
  function faceRate(p) {
    const n = p.ratings || 0;
    if (!n || n < 20) return '';
    const head = p.rating ? p.rating.toFixed(1) + ' · ' : '';
    const label = count(n) + ' ' + (p.countLabel || 'ratings');
    return `<p class="p-rate">${esc(head + label + (n < 100 ? ' - a thin sample' : ''))}</p>`;
  }

  function shortReason(p) {
    /* Every card carries its own written reason. `does` and `beat` are the audit
       trail of what the pick was made on, and they are never rendered. */
    return p.why || '';
  }


  function buyRow(p) {
    if (!p.url) return '';
    return `<div class="buy-row"><a class="buy" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer"><span>${esc(p.buyLabel || "Buy at " + p.store)}</span>${arrow}</a></div>`;
  }
  const chev = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';

  const allCats = () => DATA.groups.flatMap((g) => g.categories.map((c) => ({ ...c, group: g.name })));
  const catBySlug = (s) => allCats().find((c) => c.slug === s);
  const samePick = (a, b) => a && b && a.name === b.name && (a.url || '') === (b.url || '');
  const MONTHS = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  const shortDate = (iso) => {
    if (!iso) return '';
    const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(iso));
    if (!m) return '';
    return Number(m[3]) + ' ' + (MONTHS[Number(m[2]) - 1] || '');
  };
  const listPicks = (b) => {
    const arr = Array.isArray(b.picks) ? b.picks.slice() : [];
    if (b.pick && !arr.some((p) => samePick(p, b.pick))) arr.push(b.pick);
    return arr;
  };
  const picksOf = (c) => c.branches.filter((b) => listPicks(b).length);
  const isLive = (c) => picksOf(c).length > 0;
  const branchCount = () => DATA.groups.reduce((n, g) => n + g.categories.reduce((m, c) => m + c.branches.length, 0), 0);
  const prettyDate = (iso) => {
    const d = new Date(iso + 'T00:00:00');
    if (isNaN(d)) return iso;
    return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  };
  const pickSlug = (c, b, i) => c.slug + '--' + b.slug + (i ? '--' + (i + 1) : '');

/* The footer is two micro lines: what the shelf holds, then how much of it is
     answered and the oldest check behind any card. The one sentence about one
     pick per branch now sits under the group name, where it is read. */
  function setFoot() {
    const cats = allCats();
    const picks = cats.reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).length, 0), 0);
    const oldest = siteOldest();
    const counts = document.getElementById('footcounts');
    if (counts) counts.textContent = `${DATA.groups.length} groups · ${cats.length} categories · ${branchCount()} branches`;
    /* Cards, then how many of them have been judged against the current bar.
       The raw card count is the biggest number on the page and the one a reader
       trusts most, so it cannot stand alone while most cards predate the bar. */
    const barred = allCats().reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).filter((p) => p.bar).length, 0), 0);
    footmeta.textContent = `${picks} ${picks === 1 ? 'card' : 'cards'} · ${barred} checked to this bar · oldest check ${oldest ? prettyDate(oldest) : DATA.built}${BUILD ? ' · build ' + BUILD : ''}${DATAHASH ? ' · data ' + DATAHASH : ''}`;
  }

  /* The date a branch, a category or the whole shelf was checked is the OLDEST
     pick under it, never the newest: a branch is only as current as its stalest
     card, and taking the newest date makes one fresh card cover a stale page. */
  const oldestOf = (picks) => picks.reduce((d, p) => (p.checked && (!d || p.checked < d) ? p.checked : d), '');
  const oldestUnder = (c) => oldestOf(c.branches.flatMap((b) => listPicks(b)));
  const newestOf = (picks) => picks.reduce((d, p) => (p.checked && (!d || p.checked > d) ? p.checked : d), '');
  const newestUnder = (c) => newestOf(c.branches.flatMap((b) => listPicks(b)));
  const siteOldest = () => oldestOf(allCats().flatMap((c) => c.branches.flatMap((b) => listPicks(b))));

  /* ---------- navigation ---------- */
  function renderRail(activeCat) {
    if (!rail) return;
    const groups = DATA.groups.map((g) => {
      const open = activeCat && g.categories.some((c) => c.slug === activeCat.slug);
      const cats = g.categories.map((c) => {
        const on = activeCat && c.slug === activeCat.slug;
        const sub = on
          ? `<div class="rail-branches">${c.branches.map((b) => `<a class="rail-branch ${listPicks(b).length ? 'has' : ''}" href="#/p/${esc(pickSlug(c, b))}">${esc(b.name)}</a>`).join('')}</div>`
          : '';
        return `<a class="rail-cat ${on ? 'on' : ''} ${isLive(c) ? 'live' : ''}" href="#/c/${esc(c.slug)}">${esc(c.name)}</a>${sub}`;
      }).join('');
      return `<div class="rail-group ${open ? 'open' : ''}" style="--gc:${tint(g.name)}">
        <button class="rail-group-name" type="button" aria-expanded="${open}">${esc(g.name)}<span>${g.categories.length}</span></button>
        <div class="rail-cats">${cats}</div>
      </div>`;
    }).join('');
    rail.innerHTML = `<a class="rail-home" href="#/">Shelf</a>${groups}`;
    rail.querySelectorAll('.rail-group-name').forEach((btn) => btn.addEventListener('click', () => btn.parentElement.classList.toggle('open')));
    const on = rail.querySelector('.rail-cat.on');
    if (on) on.scrollIntoView({ block: 'center' });
  }

  /* The chips row is the only navigation on a phone, where the rail is hidden.
     On a category page it lists that group's categories. On a product page it
     lists the subcategories of the category you are in, so a reader can move
     between them without going back to the shelf first. */
  function renderChips(cat, branch) {
    if (!chips) return;
    if (!cat) { chips.innerHTML = ''; chips.hidden = true; return; }
    const g = DATA.groups.find((x) => x.categories.some((c) => c.slug === cat.slug));
    chips.hidden = false;
    const back = branch
      ? `<a class="chip chip-back" href="#/c/${esc(cat.slug)}" aria-label="Back to ${esc(cat.name)}">← ${esc(cat.name)}</a>`
      : `<a class="chip chip-back" href="#/" aria-label="All categories">← Shelf</a>`;
    const row = branch
      ? cat.branches.map((b) => `<a class="chip ${b.slug === branch.slug ? 'on' : ''}" href="#/p/${esc(pickSlug(cat, b))}">${esc(b.name)}</a>`).join('')
      : g.categories.map((c) => `<a class="chip ${c.slug === cat.slug ? 'on' : ''}" href="#/c/${esc(c.slug)}">${esc(c.name)}</a>`).join('');
    chips.innerHTML = `<div class="chips-in">${back}${row}</div>`;
    const on = chips.querySelector('.chip.on');
    if (on) on.scrollIntoView({ inline: 'center', block: 'nearest' });
  }

  /* ---------- gallery ---------- */
  function gallery(images, alt, dark) {
    if (!images || !images.length) return '<p class="no-photo">No photograph of this exact product is clean enough to publish. Nothing is put in its place.</p>';
    const slides = images.map((src, i) => `<figure class="slide"><img src="${esc(src)}" alt="${esc(alt)}${i ? ' (view ' + (i + 1) + ')' : ''}" loading="${i ? 'lazy' : 'eager'}"></figure>`).join('');
    const dots = images.length > 1 ? `<div class="dots">${images.map((_, i) => `<span class="${i === 0 ? 'on' : ''}"></span>`).join('')}</div>` : '';
    const thumbs = images.length > 1 ? `<div class="thumbs">${images.map((src, i) => `<button type="button" class="thumb ${i === 0 ? 'on' : ''}" data-i="${i}" aria-label="Photo ${i + 1}"><img src="${esc(src)}" alt="" loading="lazy"></button>`).join('')}</div>` : '';
    return `<div class="gal${dark ? ' dark' : ''}" data-n="${images.length}"><div class="gal-track">${slides}</div>${dots}${thumbs}</div>`;
  }

  function wireGallery(root) {
    root.querySelectorAll('.gal').forEach((gal) => {
      const track = gal.querySelector('.gal-track');
      const dots = [...gal.querySelectorAll('.dots span')];
      const thumbs = [...gal.querySelectorAll('.thumb')];
      const n = Number(gal.dataset.n || 1);
      const setActive = (i) => { dots.forEach((d, k) => d.classList.toggle('on', k === i)); thumbs.forEach((t, k) => t.classList.toggle('on', k === i)); };
      track.addEventListener('scroll', () => { const i = Math.round(track.scrollLeft / track.clientWidth); setActive(Math.max(0, Math.min(n - 1, i))); }, { passive: true });
      thumbs.forEach((t) => t.addEventListener('click', () => { const i = Number(t.dataset.i); track.scrollTo({ left: i * track.clientWidth, behavior: 'smooth' }); }));
    });
  }

  /* ---------- home ---------- */
  const ICONS = {
    'bedroom-and-bedding': '<path d="M3 17v-4a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v4"/><path d="M3 17h18"/><path d="M7 11V8h6v3"/><path d="M5 17v2M19 17v2"/>',
    'furniture': '<path d="M6 12V8a2 2 0 0 1 2-2h8a2 2 0 0 1 2 2v4"/><path d="M4 12h16v6H4z"/><path d="M6 18v2M18 18v2"/>',
    'large-appliances': '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M6 10h12"/><path d="M9 6v2M9 13v3"/>',
    'electronics': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    'lighting-and-decor': '<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9V15h7v-1.1A6 6 0 0 0 12 3z"/>',
    'tools-and-hardware': '<path d="M4 20l7-7"/><path d="M11 13l4-4"/><path d="M13 5l6 6 2-2-6-6z"/>',
    'baby-and-kids': '<path d="M4 6h2l3 8h9"/><circle cx="9" cy="18" r="2"/><circle cx="17" cy="18" r="2"/><path d="M9 6h5a5 5 0 0 1 5 5v3"/>',
    'pets': '<circle cx="7" cy="9" r="1.6"/><circle cx="11" cy="7" r="1.6"/><circle cx="15.5" cy="8" r="1.6"/><circle cx="18" cy="11.5" r="1.5"/><path d="M8 16c0-2.2 1.8-4 4-4s4 1.8 4 4c0 2-1.6 3.5-4 3.5S8 18 8 16z"/>',
    'health-and-wellness': '<path d="M20.5 8.5a4.5 4.5 0 0 0-8-2.8A4.5 4.5 0 0 0 3.5 8.5c0 5 8.5 10 8.5 10s8.5-5 8.5-10z"/>',
    'personal-care': '<path d="M9 3h6v3H9z"/><path d="M8 6h8l1 3v10a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V9z"/><path d="M10 12h4"/>',
    'food-and-pantry': '<path d="M8 3h8v3l1 2v11a2 2 0 0 1-2 2H9a2 2 0 0 1-2-2V8l1-2z"/><path d="M7 11h10"/>',
    'home-air-and-water': '<path d="M12 3s6 6.5 6 10.5A6 6 0 0 1 6 13.5C6 9.5 12 3 12 3z"/>',
    'kitchen': '<path d="M4 9h16v6a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M2 9h20"/><path d="M8 5v2M16 5v2"/>',
    'cleaning-and-laundry': '<rect x="5" y="3" width="14" height="18" rx="2"/><circle cx="12" cy="14" r="4"/><path d="M8 6.5h.01M11 6.5h.01"/>',
    'garden-and-plants': '<path d="M20 4C10 4 4 8 4 15c0 3 2 5 5 5 7 0 11-6 11-16z"/><path d="M9 19c1-5 4-8 8-10"/>',
    'electricals-and-power': '<path d="M9 3v5M15 3v5"/><path d="M7 8h10v3a5 5 0 0 1-10 0z"/><path d="M12 16v4"/>',
    'fitness-and-health-at-home': '<path d="M4 9v6M7 7v10M17 7v10M20 9v6M7 12h10"/>',
    'desk-and-stationery': '<path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/>',
    'travel-and-outdoor': '<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M9 8V5h6v3"/><path d="M4 13h16"/>',
  };

  const GROUP_TINT = {
    'kitchen': '#B4762B',
    'food-and-pantry': '#7C8A3A',
    'garden-and-plants': '#4E7A4A',
    'home-air-and-water': '#3F72A6',
    'bedroom-and-bedding': '#A9695A',
    'personal-care': '#A65C8A',
    'health-and-wellness': '#4F8A80',
    'baby-and-kids': '#C08343',
    'pets': '#8A6F4E',
    'fitness-and-health-at-home': '#6A6BA8',
    'desk-and-stationery': '#5B7F8C',
    'travel-and-outdoor': '#4C7F5A',
    'cleaning-and-laundry': '#6E8A9E',
    'electricals-and-power': '#B08A3E',
    'electronics': '#55688A',
    'furniture': '#8A6A4E',
    'lighting-and-decor': '#C29A3E',
    'large-appliances': '#6B7A85',
    'tools-and-hardware': '#7A6A7C',
  };
  const tint = (name) => GROUP_TINT[slug(name)] || '#6B7A85';
  const icon = (name) => `<svg class="gtile-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[slug(name)] || '<rect x="4" y="4" width="16" height="16" rx="3"/>'}</svg>`;
  const groupPicks = (g) => g.categories.reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).length, 0), 0);
  const groupBySlug = (s) => DATA.groups.find((g) => slug(g.name) === s);

  function home() {
    document.body.classList.add('is-home');
    renderRail(null); renderChips(null);
    const tiles = DATA.groups.map((g) => {
      const n = groupPicks(g);
      return `<a class="gtile" href="#/g/${esc(slug(g.name))}" style="--gc:${tint(g.name)}">
        <span class="gtile-disc">${icon(g.name)}</span>
        <span class="gtile-name">${esc(g.name)}</span>
        ${n ? `<span class="gtile-picks">${n} ${n === 1 ? 'pick' : 'picks'}</span>` : ''}
      </a>`;
    }).join('');
    view.innerHTML = `<div class="page fade"><div class="gtiles">${tiles}</div></div>`;
  }


  function categoriesIndex() {
    renderRail(null); renderChips(null);
    const blocks = DATA.groups.map((g) => {
      const n = g.categories.length;
      const rows = g.categories.map((c) => {
        const answered = picksOf(c).length;
        const meta = `${answered} of ${c.branches.length}`;
        return `<a class="catline ${isLive(c) ? 'live' : ''}" href="#/c/${esc(c.slug)}">
          <span class="catline-name">${esc(c.name)}</span>
          <span class="catline-meta">${meta}</span>${chev}
        </a>`;
      }).join('');
      return `<section class="catindex-group">
        <h2 class="catindex-head"><a href="#/g/${esc(slug(g.name))}">${esc(g.name)}</a><span>${n} ${n === 1 ? 'category' : 'categories'}</span></h2>
        <div class="treegroup">${rows}</div>
      </section>`;
    }).join('');
    view.innerHTML = `<div class="page fade">
      <header class="hero"><h1 class="hero-title">Categories</h1></header>
      <p class="hero-lede">Every category on the shelf, and how many of its branches carry a card.</p>
      <div class="catindex">${blocks}</div>
    </div>`;
  }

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
      /* A category with no pick is not the same as a category nobody opened. The
         row says how many branches were read, so a group page cannot report
         "0 of 3" over three branches that each carry a finding. */
      const read = c.branches.filter((b) => b.state && b.state !== 'unread').length;
      /* One shape, one denominator: cards first, because that is the number a
         reader needs. The read count follows in a lighter weight, so a branch
         that was read and left empty can never be misread as a card. */
      const count = `${answered} carded of ${total}` + (read > answered ? `<span class="sub">${read} read</span>` : '');
      return `<a class="row${answered ? '' : ' off'}" href="#/c/${esc(c.slug)}">
        <span class="name">${esc(c.name)}</span><span class="lead" aria-hidden="true"></span>
        <span class="count">${dot}${count}</span></a>`;
    }).join('');
    view.innerHTML = `<div class="wrap fade">
      <a class="back" href="#/">${backArrow}The shelf</a>
      <div class="rule" aria-hidden="true"></div>
      <h1 class="group">${esc(g.name)}</h1>
      <p class="stand">${esc(g.stand || "One pick per branch where one answer is right. A second goes in only when it does a different job.")}</p>
      <nav class="index" aria-label="${esc(g.name)} categories">${rows}</nav>
    </div>`;
  }

  /* ---------- category ---------- */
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

  function bsCard(p, first, more) {
    const img = (p.images && p.images[0]) || '';
    const shot = img
      ? `<div class="shot${p.imageBg === 'dark' ? ' dark' : ''}"><img src="${esc(img)}" alt="${esc(p.brand)} ${esc(nb(p.name))}" loading="${first ? 'eager' : 'lazy'}"></div>`
      : '<p class="bs-nophoto micro">No photograph of this exact product is clean enough to publish. Nothing is put in its place.</p>';
    const cap = p.pictureNote ? `<p class="bs-cap micro">${esc(p.pictureNote)}</p>` : '';
    const buy = p.url
      ? `<a class="buy" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer"><span>${esc(p.buyLabel || "Buy at " + p.store)}</span>${arrow}</a>`
      : '';
    return `<div class="pick">
      <div class="bs-plate">${shot}${cap}</div>
      <div class="body">
        <span class="cbrand">${esc(p.brand)}</span>
        <h3 class="name">${esc(nb(p.name))}</h3>
        <div class="line"><span class="price">${p.price ? esc(inr(p.price)) : ''}</span><span class="store">${esc(p.store)}</span></div>
        <p class="why">${esc(shortReason(p))}</p>
        ${buy}
        ${bsCheck(p)}
        ${more && more.length ? `<details class="bs-check"><summary class="micro">Also considered \u00b7 ${more.length}</summary><div class="bs-check-body">${more.map((m) => `<p><strong>${esc(m.name)}</strong> ${esc(m.why)}</p>`).join('')}</div></details>` : ''}
      </div>
    </div>`;
  }

  /* A category's or a group's status is derived from its branches, never carried
     on its own: the Wall clocks header said "Not checked yet" over a branch that
     had been checked and closed, and any stored flag will disagree with its
     children the moment one of them moves. */
  function statusOf(branches) {
    const all = branches.flatMap((b) => [b]);
    const read = all.filter((b) => b.state && b.state !== 'unread');
    const dates = read.map((b) => b.stateDate).filter(Boolean).sort();
    const when = dates.length ? 'Checked ' + prettyDate(dates[dates.length - 1]) : 'Checked';
    if (!read.length) return 'Not checked yet';
    if (read.length < all.length) return `${when} · ${read.length} of ${all.length} branches read`;
    if (read.every((b) => b.state === 'working')) return `${when} · still being worked`;
    return `${when} · nothing to card`;
  }

  function category(s) {
    const c = catBySlug(s);
    if (!c) return notFound();
    document.body.classList.add('bs');
    const g = DATA.groups.find((x) => x.categories.some((y) => y.slug === c.slug));
    const pickTotal = c.branches.reduce((n, b) => n + listPicks(b).length, 0);
    /* The header date is the newest check inside the category, not the oldest:
       a category rebuilt this morning read "Checked 28 December" because one
       card in it had not been re-read yet, and a stale stamp over fresh work is
       what makes a reader distrust the page. The count of older cards is kept
       beside it, so the staleness is stated rather than hidden. */
    const newest = newestUnder(c);
    const stale = c.branches.flatMap((b) => listPicks(b)).filter((p) => p.checked && p.checked < newest).length;
    const meta = pickTotal
      ? `${pickTotal} ${pickTotal === 1 ? 'pick' : 'picks'} · Checked ${prettyDate(newest)}${stale ? ` · ${stale} older` : ''}`
      : statusOf(c.branches);
    const rows = c.branches.map((b, i) => {
      const bg = (b.gate && b.gate !== c.gate) ? b.gate : (b.desc || '');
      const pl = listPicks(b);
      const head = `<div class="branch-head"><h2>${esc(b.name)}</h2><span class="micro">${String(i + 1).padStart(2, '0')}</span></div>`;
      const intro = bg ? `<p class="intro">${esc(bg)}</p>` : '';
      if (!pl.length) {
        /* A closed branch says what it is waiting for. The note was written for
           every closed branch from the start and never rendered: the page said
           "Not checked yet" and nothing else, so a branch closed on a real
           finding read the same as one nobody had opened. */
        /* Three states, because "Not checked yet" over a note that says "Checked at
           the makers on 30 Dec" is a contradiction the reader sees first. A closed
           branch is unread, read and empty, or read and still being worked. */
        const when = b.stateDate ? 'Checked ' + prettyDate(b.stateDate) : '';
        const label = b.state === 'unread'
          ? 'Not checked yet'
          : (b.state === 'working'
            ? [when || 'Checked', 'still being worked'].join(' · ')
            : [when || 'Checked', b.emptyHead || 'nothing to card'].join(' · '));
        const head2 = `<p class="bs-wait micro">${esc(label)}</p>`;
        const note = b.empty ? `<p class="bs-empty">${esc(b.empty)}</p>` : '';
        return `<article class="branch" id="b-${esc(b.slug)}">${head}${intro}${head2}${note}</article>`;
      }
      return `<article class="branch" id="b-${esc(b.slug)}">${head}${intro}${pl.map((p, k) => bsCard(p, i === 0 && k === 0, k === 0 ? b.more : null)).join('')}</article>`;
    }).join('');
    view.innerHTML = `<div class="wrap fade">
      <a class="back" href="#/g/${esc(slug(g.name))}">${backArrow}${esc(g.name)}</a>
      <h1 class="cat">${esc(c.name)}</h1>
      ${c.blurb ? `<p class="blurb">${esc(c.blurb)}</p>` : ''}
      <p class="meta micro">${esc(meta)}</p>
      ${rows}
    </div>`;
  }

  /* ---------- product ---------- */
  /* The photograph count is a fact about one product, so it belongs under that
     product's name, never above it. When a branch holds two such products the
     same fact prints once for the branch instead of twice. */
  function photoNoteText(p) {
    const n = (p.images || []).length;
    const tail = ' Nothing is padded in: no stand-in, no marketing graphic, no spec sheet.';
    if (n === 1) return 'Only one clean photograph of this exact product is published anywhere we could find, so the row shows one.' + tail;
    if (n === 2) return 'Only two clean photographs of this exact product are published anywhere we could find, so the row shows two.' + tail;
    return '';
  }

  function branchPhotoNote(pl) {
    const ns = pl.map((p) => (p.images || []).length).filter((n) => n === 1 || n === 2);
    if (ns.length < 2) return '';
    const head = ns.every((n) => n === 1)
      ? 'Only one clean photograph of each of these products is published anywhere we could find, so each row shows one.'
      : ns.every((n) => n === 2)
        ? 'Only two clean photographs of each of these products are published anywhere we could find, so each row shows two.'
        : 'Only one or two clean photographs of each of these products are published anywhere we could find, so each row shows the ones that exist.';
    return head + ' Nothing is padded in: no stand-in, no marketing graphic, no spec sheet.';
  }

  function pickHead(p, b, noteMode) {
    const photoNote = noteMode !== 'none' && photoNoteText(p)
      ? `<p class="photo-note">${esc(photoNoteText(p))}</p>`
      : '';
    const r = rateParts(p);
    return `${gallery(p.images, esc(p.brand) + ' ' + esc(p.name), p.imageBg === 'dark')}
      ${p.pictureNote ? `<p class="pick-card-cap">${esc(p.pictureNote)}</p>` : ''}
      <div class="p-head">
        <span class="pick-brand">${esc(p.brand)}</span>
        <h1 class="p-name">${esc(nb(p.name))}</h1>
        <div class="p-buyline"><span class="p-price">${p.price ? esc(inr(p.price)) : ''}</span><span class="p-store">at ${esc(p.store)}</span></div>
        ${p.priceNote ? `<p class="p-pricenote micro">${esc(p.priceNote)}</p>` : ''}
        ${buyRow(p)}
      </div>
      <p class="p-why">${esc(shortReason(p))}</p>
      ${faceRate(p)}
      ${checkDisclosure(p, photoNote)}`;
  }



  /* The field a pick was chosen from. A pick with no visible field behind it is a
     casual pick, so every carded branch states how many candidates were recorded
     here, and says plainly when that is the shelf's own record rather than an
     enumeration of the market. */
  function fieldLine(b, pl) {
    const rejects = (b.more || []).length;
    const cards = pl.length;
    const total = cards + rejects;
    /* A field of one stated as a field is worse than saying nothing. */
    if (total < 2) return '';
    const carded = cards === 1 ? 'one carded' : cards + ' carded';
    const rejected = rejects
      ? (rejects === 1 ? 'one rejected with the figure that lost it' : rejects + ' rejected with the figure that lost each')
      : 'none rejected yet';
    const note = b.fieldNote || 'That is the field recorded on this shelf; it is not yet an enumeration of everything sold in India for this product.';
    return `<p class="field-line"><strong>${total}</strong> candidate${total === 1 ? '' : 's'} considered here: ${carded}, ${rejected}. ${esc(note)}</p>`;
  }

  function branchExtras(c, b) {
    return `${b.alt ? `<div class="p-section alt-block"><h2>Level with it</h2>
        <a class="alt big" href="${esc(b.alt.url)}" target="_blank" rel="noopener noreferrer">
          <span class="alt-name">${esc(b.alt.brand)} ${esc(b.alt.name)}</span>
          <span class="alt-why">${esc(b.alt.level)}</span>
          <span class="alt-line">${b.alt.price ? esc(inr(b.alt.price)) + ' · ' : ''}${esc(b.alt.store || '')}${b.alt.rating ? ' · ' + esc(b.alt.rating.toFixed(1)) + ' with ' + esc(count(b.alt.ratings)) + ' ratings' : ''}</span>
        </a></div>` : ''}
      ${b.more && b.more.length ? `<details class="more" open><summary>Also considered · ${b.more.length}<span class="more-x" aria-hidden="true"></span></summary>${b.more.map((m) => `<div class="more-row"><span>${esc(m.name)}</span><em>${esc(m.why)}</em></div>`).join('')}</details>` : ''}`;
  }

  /* A branch with no index in its route reads as one page: the branch line once,
     then every pick in order, the recommendation first. A route with an index
     still renders that one pick on its own, so links already shared keep working. */
  function branchAll(c, b, pl) {
    const bn = branchPhotoNote(pl);
    const blocks = pl.map((p) => pickHead(p, b, bn ? 'none' : 'inline')).join('');
    const grp = DATA.groups.find((x) => x.categories.some((y) => y.slug === c.slug));
    let newest = '';
    pl.forEach((p) => { if (p.checked && p.checked > newest) newest = p.checked; });
    view.innerHTML = `<div class="page fade product-page">
      <a class="back" href="#/g/${esc(slug(grp.name))}">← ${esc(grp.name)}</a>
      <div class="cat-meta"><span>${pl.length} ${pl.length === 1 ? 'card' : 'cards'}</span>${newest ? `<span>checked ${esc(shortDate(newest))}</span>` : ''}<a href="#/c/${esc(c.slug)}">${esc(c.name)}</a></div>
      <p class="branch-intro">${esc(b.gate || b.desc || '')}</p>
      ${blocks}
      ${judgeLine(c, b)}
      ${fieldLine(b, pl)}
      ${branchExtras(c, b)}
    </div>`;
    wireGallery(view);
  }

  function product(id) {
    const [cs, bs, pi] = id.split('--');
    const c = catBySlug(cs);
    if (!c) return notFound();
    const b = c.branches.find((x) => x.slug === bs);
    const pl = b ? listPicks(b) : [];
    if (!pl.length) return notFound();
    renderRail(c); renderChips(c, b);
    if (pi === undefined) return branchAll(c, b, pl);
    const idx = Math.max(0, Math.min(pl.length - 1, (parseInt(pi, 10) || 1) - 1));
    const p = pl[idx];
    const r = rateParts(p);
    const others = pl.map((q, k) => ({ q, k })).filter((x) => x.k !== idx);
    view.innerHTML = `<div class="page fade product-page">
      <a class="back" href="#/c/${esc(c.slug)}">← ${esc(c.name)}</a>
      ${pickHead(p, b)}
      ${others.length ? `<div class="p-section alt-block"><h2>${others.length === 1 ? 'The other pick for this branch' : 'The other picks for this branch'}</h2>
        ${others.map(({ q: o, k }) => `<a class="alt big" href="#/p/${esc(pickSlug(c, b, k))}">
          <span class="alt-name">${esc(o.brand)} ${esc(o.name)}</span>
          <span class="alt-why">${esc(o.what || '')}</span>
          <span class="alt-line">${o.price ? esc(inr(o.price)) + ' · ' : ''}${esc(o.store || '')}${o.rating ? ' · ' + esc(o.rating.toFixed(1)) + ' with ' + esc(count(o.ratings)) + ' ratings' : ''}</span>
        </a>`).join('')}</div>` : ''}
      <div class="p-section">
        <p class="branch-intro">${esc(b.gate || b.desc || '')}</p>
        ${judgeLine(c, b)}
      </div>
      ${branchExtras(c, b)}
    </div>`;
    wireGallery(view);
  }

  function notFound() {
    view.innerHTML = `<div class="page fade"><h1 class="hero-title">Not here</h1><p class="hero-lede">That page does not exist. <a href="#/" style="text-decoration:underline">Back to the shelf</a>.</p></div>`;
  }

  function route() {
    document.body.classList.remove('is-home');
    document.body.classList.remove('bs');
    const h = location.hash.replace(/^#\/?/, '');
    if (!h) return home();
    if (h === 'bar') return home();
    if (h === 'categories') return categoriesIndex();
    let m = h.match(/^c\/([a-z0-9-]+)/);
    if (m) return category(m[1]);
    m = h.match(/^g\/([a-z0-9-]+)/);
    if (m) return group(m[1]);
    m = h.match(/^p\/([a-z0-9-]+)/);
    if (m) return product(m[1]);
    return notFound();
  }

  /* ---------- search ---------- */
  let INDEX = null;
  function searchIndex() {
    if (INDEX) return INDEX;
    INDEX = [];
    DATA.groups.forEach((g) => g.categories.forEach((c) => {
      INDEX.push({ t: c.name, s: g.name, h: '#/c/' + c.slug, k: 'Category', w: 1 });
      c.branches.forEach((b) => {
        const pl = listPicks(b);
        if (pl.length) pl.forEach((p, i) => INDEX.push({ t: p.brand + ' ' + p.name, s: c.name + ' · ' + b.name, h: '#/p/' + pickSlug(c, b, i), k: 'Pick', w: 0 }));
        else INDEX.push({ t: b.name, s: c.name, h: '#/c/' + c.slug, k: 'Branch', w: 2 });
      });
    }));
    return INDEX;
  }
  function wireSearch() {
    const q = document.getElementById('q');
    const box = document.getElementById('qres');
    if (!q || !box) return;
    const norm = (x) => (x || '').toLowerCase();
    function run() {
      const term = norm(q.value).trim();
      if (term.length < 2) { box.hidden = true; box.innerHTML = ''; q.setAttribute('aria-expanded', 'false'); return; }
      const words = term.split(/\s+/);
      const hits = searchIndex().filter((r) => {
        const hay = norm(r.t) + ' ' + norm(r.s);
        return words.every((w) => hay.includes(w));
      }).sort((a, b) => a.w - b.w).slice(0, 8);
      if (!hits.length) {
        box.innerHTML = '<p class="qnone">Nothing on the shelf matches that yet.</p>';
      } else {
        box.innerHTML = hits.map((r) => `<a class="qhit" href="${esc(r.h)}"><span class="qhit-t">${esc(r.t)}</span><span class="qhit-s">${esc(r.s)}</span><span class="qhit-k">${esc(r.k)}</span></a>`).join('');
      }
      box.hidden = false;
      q.setAttribute('aria-expanded', 'true');
    }
    q.addEventListener('input', run);
    q.addEventListener('focus', run);
    q.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') { q.value = ''; run(); q.blur(); }
      if (e.key === 'Enter') { const a = box.querySelector('a.qhit'); if (a) { location.hash = a.getAttribute('href'); q.blur(); box.hidden = true; } }
    });
    document.addEventListener('click', (e) => {
      if (!e.target.closest('.searchwrap')) { box.hidden = true; q.setAttribute('aria-expanded', 'false'); }
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === '/' && document.activeElement !== q) { e.preventDefault(); q.focus(); }
    });
    window.addEventListener('hashchange', () => { box.hidden = true; });
  }

  function boot() {
    const j = (u) => fetch(u, { cache: 'no-cache' }).then((r) => r.json());
    Promise.all([j('./data/meta.json'), j('./data/manifest.json')])
      .then(([meta, man]) => Promise.all(man.groups.map((g) => j('./' + g.file)))
        .then((parts) => ({ ...meta, groups: parts.map((p, i) => ({ ...p, name: man.groups[i].name, categories: p.categories })) })))
      .then((d) => {
        DATA = d; DATAHASH = dataHash(d); setFoot(); route(); wireSearch();
        window.addEventListener('hashchange', () => { route(); window.scrollTo(0, 0); });
      })
      .catch((e) => { view.innerHTML = '<div class="page"><p>The shelf could not load its data.</p></div>'; console.error(e); });
    const onScroll = () => topbar.classList.toggle('is-stuck', window.scrollY > 6);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  boot();
})();
