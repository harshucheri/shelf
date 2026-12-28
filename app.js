/* Shelf — one pick per branch. */
(() => {
  const view = document.getElementById('view');
  const rail = document.getElementById('rail');
  const chips = document.getElementById('chips');
  const footmeta = document.getElementById('footmeta');
  const topbar = document.getElementById('topbar');
  let DATA = null;

  const esc = (s) => String(s == null ? '' : s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const inr = (n) => '₹' + Number(n).toLocaleString('en-IN');
  const count = (n) => Number(n).toLocaleString('en-IN');
  const slug = (s) => String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

  const star = '<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M12 2.6l2.9 6.1 6.7.9-4.9 4.6 1.2 6.6L12 17.7 6.1 20.8l1.2-6.6L2.4 9.6l6.7-.9z"/></svg>';
  const check = '<svg class="gate-mark" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg>';
  const arrow = '<svg class="arrow" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M13 6l6 6-6 6"/></svg>';
  const chev = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';

  const allCats = () => DATA.groups.flatMap((g) => g.categories.map((c) => ({ ...c, group: g.name })));
  const catBySlug = (s) => allCats().find((c) => c.slug === s);
  const listPicks = (b) => (b.picks && b.picks.length ? b.picks : (b.pick ? [b.pick] : []));
  const picksOf = (c) => c.branches.filter((b) => listPicks(b).length);
  const isLive = (c) => picksOf(c).length > 0;
  const branchCount = () => DATA.groups.reduce((n, g) => n + g.categories.reduce((m, c) => m + c.branches.length, 0), 0);
  const prettyDate = (iso) => {
    const d = new Date(iso + 'T00:00:00');
    if (isNaN(d)) return iso;
    return d.toLocaleDateString('en-GB', { day: 'numeric', month: 'short', year: 'numeric' });
  };
  const pickSlug = (c, b, i) => c.slug + '--' + b.slug + (i ? '--' + (i + 1) : '');
  const floors = () => DATA.bar.floor;
  const barLine = () => `Clears the floor first: above <b>${floors().rating.toFixed(1)}</b> with <b>${count(floors().count)}+</b> ratings on the listing that is priced. Among those, the best product wins on what it is made of, how it performs and how long it lasts.`;

  function setFoot() {
    const live = allCats().filter(isLive);
    const picks = allCats().reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).length, 0), 0);
    footmeta.textContent = `${DATA.groups.length} groups · ${allCats().length} categories · ${branchCount()} branches · ${picks} picks · checked ${DATA.built}`;
  }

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
      return `<div class="rail-group ${open ? 'open' : ''}">
        <button class="rail-group-name" type="button" aria-expanded="${open}">${esc(g.name)}<span>${g.categories.length}</span></button>
        <div class="rail-cats">${cats}</div>
      </div>`;
    }).join('');
    rail.innerHTML = `<a class="rail-home" href="#/">Shelf</a>${groups}<a class="rail-cat rail-extra" href="#/bar">How the bar works</a>`;
    rail.querySelectorAll('.rail-group-name').forEach((btn) => btn.addEventListener('click', () => btn.parentElement.classList.toggle('open')));
    const on = rail.querySelector('.rail-cat.on');
    if (on) on.scrollIntoView({ block: 'center' });
  }

  function renderChips(cat) {
    if (!chips) return;
    if (!cat) { chips.innerHTML = ''; chips.hidden = true; return; }
    const g = DATA.groups.find((x) => x.categories.some((c) => c.slug === cat.slug));
    chips.hidden = false;
    chips.innerHTML = `<div class="chips-in"><a class="chip chip-back" href="#/" aria-label="All categories">← Shelf</a>${g.categories.map((c) => `<a class="chip ${c.slug === cat.slug ? 'on' : ''}" href="#/c/${esc(c.slug)}">${esc(c.name)}${isLive(c) ? '<i></i>' : ''}</a>`).join('')}</div>`;
    const on = chips.querySelector('.chip.on');
    if (on) on.scrollIntoView({ inline: 'center', block: 'nearest' });
  }

  /* ---------- gallery ---------- */
  function gallery(images, alt) {
    if (!images || !images.length) return '<div class="gal-empty"></div>';
    const slides = images.map((src, i) => `<figure class="slide"><img src="${esc(src)}" alt="${esc(alt)}${i ? ' (view ' + (i + 1) + ')' : ''}" loading="${i ? 'lazy' : 'eager'}"></figure>`).join('');
    const dots = images.length > 1 ? `<div class="dots">${images.map((_, i) => `<span class="${i === 0 ? 'on' : ''}"></span>`).join('')}</div>` : '';
    const thumbs = images.length > 1 ? `<div class="thumbs">${images.map((src, i) => `<button type="button" class="thumb ${i === 0 ? 'on' : ''}" data-i="${i}" aria-label="Photo ${i + 1}"><img src="${esc(src)}" alt="" loading="lazy"></button>`).join('')}</div>` : '';
    return `<div class="gal" data-n="${images.length}"><div class="gal-track">${slides}</div>${dots}${thumbs}</div>`;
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
  function home() {
    renderRail(null); renderChips(null);
    const live = allCats().filter(isLive);
    const feature = live.slice(0, 6);
    const cards = feature.map((c) => {
      const b = picksOf(c)[0];
      const p0 = listPicks(b)[0];
      const img = (p0.images && p0.images[0]) || '';
      return `<a class="tile" href="#/c/${esc(c.slug)}">
        <div class="tile-shot">${img ? `<img src="${esc(img)}" alt="" loading="lazy">` : ''}</div>
        <div class="tile-body"><span class="tile-name">${esc(c.name)}</span>
        <span class="tile-sub">${esc(p0.brand)} · ${picksOf(c).length} of ${c.branches.length} branches</span></div>
      </a>`;
    }).join('');
    const tree = DATA.groups.map((g) => `<section class="treegroup">
        <h3 class="treegroup-name">${esc(g.name)}<span>${g.categories.length}</span></h3>
        ${g.categories.map((c) => `<a class="catline ${isLive(c) ? 'live' : ''}" href="#/c/${esc(c.slug)}">
            <span class="catline-name">${esc(c.name)}</span>
            <span class="catline-meta">${isLive(c) ? picksOf(c).length + ' of ' + c.branches.length : c.branches.length + ' branches'}</span>${chev}
          </a>`).join('')}
      </section>`).join('');
    view.innerHTML = `<div class="page fade">
      <header class="hero">
        <span class="eyebrow">A buying guide</span>
        <h1 class="hero-title">One good answer for everything you buy.</h1>
        <p class="hero-lede">Not a list of ten. Each branch of each category gets the pick, the reason it won, and the store that has it, plus a second only when a second product does a different job.</p>
        <div class="hero-stats">
          <div><b>${allCats().length}</b><span>Categories</span></div>
          <div><b>${branchCount()}</b><span>Branches</span></div>
          <div><b>${allCats().reduce((n, c) => n + c.branches.reduce((m, b) => m + listPicks(b).length, 0), 0)}</b><span>Picks</span></div>
        </div>
      </header>
      ${feature.length ? `<section class="block"><div class="block-head"><h2>Ready to buy from</h2><span>The picks</span></div><div class="tiles">${cards}</div></section>` : ''}
      <section class="block"><div class="block-head"><h2>Everything on the shelf</h2><span>${DATA.groups.length} groups</span></div>${tree}</section>
    </div>`;
  }

  /* ---------- category ---------- */
  function category(s) {
    const c = catBySlug(s);
    if (!c) return notFound();
    renderRail(c); renderChips(c);
    const f = floors();
    const answered = picksOf(c).length;
    const rows = c.branches.map((b, i) => {
      const bg = (b.gate && b.gate !== c.gate) ? b.gate : '';
      if (!listPicks(b).length) {
        return `<article class="branch empty-branch" id="b-${esc(b.slug)}">
          <div class="branch-head"><h3>${esc(b.name)}</h3><span class="branch-idx">${String(i + 1).padStart(2, '0')}</span></div>
          ${bg ? `<p class="gate-line">${check}<span><b>Enters only if</b> ${esc(bg)}</span></p>` : ''}
          ${b.empty ? `<div class="empty-card"><h4>${esc(b.emptyHead || 'Nothing clears the bar yet')}</h4><p>${esc(b.empty)}</p></div>` : ''}
        </article>`;
      }
      const cards = listPicks(b).map((p, k) => {
        const img = (p.images && p.images[0]) || '';
        return `<a class="pick-card" href="#/p/${esc(pickSlug(c, b, k))}">
          <div class="pick-card-shot">${img ? `<img src="${esc(img)}" alt="${esc(p.brand)} ${esc(p.name)}" loading="${i === 0 && k === 0 ? 'eager' : 'lazy'}">` : ''}
            ${p.images && p.images.length > 1 ? `<span class="count-badge">${p.images.length} photos</span>` : ''}
          </div>
          <div class="pick-card-body">
            <span class="pick-brand">${esc(p.brand)}</span>
            <h4 class="pick-card-name">${esc(p.name)}</h4>
            <div class="pick-card-line"><span class="price">${p.price ? esc(inr(p.price)) : ''}</span><span class="store">${esc(p.store)}</span></div>
            <div class="pick-card-rate">${star}<b>${esc(p.rating.toFixed(1))}</b><span>${esc(count(p.ratings))} ratings</span></div>
            <p class="pick-card-why">${esc(p.what || p.why || '')}</p>
            ${(p.beat || p.why) ? `<p class="pick-card-why2">${esc(p.beat || p.why)}</p>` : ''}
          </div>
        </a>`;
      }).join('');
      return `<article class="branch" id="b-${esc(b.slug)}">
        <div class="branch-head"><h3>${esc(b.name)}</h3><span class="branch-idx">${String(i + 1).padStart(2, '0')}</span></div>
        ${bg ? `<p class="gate-line">${check}<span><b>Enters only if</b> ${esc(bg)}</span></p>` : ''}
        ${cards}
        ${b.alt ? `<a class="alt" href="#/p/${esc(pickSlug(c, b))}"><span class="alt-label">Level with it</span><span class="alt-name">${esc(b.alt.brand)} ${esc(b.alt.name)}</span><span class="alt-why">${esc(b.alt.level)}</span></a>` : ''}
      </article>`;
    }).join('');

    view.innerHTML = `<div class="page fade">
      <header class="cathero">
        <a class="back" href="#/">← The shelf</a>
        <h1>${esc(c.name)}</h1>
        <p class="cat-lede">${esc(c.gate)}</p>
        <div class="cat-meta"><span>${c.branches.length} branches</span><span>${answered} answered</span><span>${esc(c.group)}</span></div>
        <div class="floor-note">${barLine(c)}</div>
      </header>
      <div class="branches">${rows}</div>
    </div>`;
  }

  /* ---------- product ---------- */
  function product(id) {
    const [cs, bs, pi] = id.split('--');
    const c = catBySlug(cs);
    if (!c) return notFound();
    const b = c.branches.find((x) => x.slug === bs);
    const pl = b ? listPicks(b) : [];
    if (!pl.length) return notFound();
    const idx = Math.max(0, Math.min(pl.length - 1, (parseInt(pi, 10) || 1) - 1));
    renderRail(c); renderChips(c);
    const p = pl[idx];
    const other = pl.length > 1 ? pl[idx === 0 ? 1 : 0] : null;
    const otherIdx = idx === 0 ? 1 : 0;
    const f = floors();
    const specs = (p.specs || []).map((s) => `<div class="spec"><span>${esc(s.k)}</span><b>${esc(s.v)}</b></div>`).join('');
    const photoNote = (p.images || []).length < 3
      ? `<p class="photo-note">${(p.images || []).length === 1 ? 'Only one clean photograph of this exact product is published anywhere we could find, so the row shows one.' : 'Only two clean photographs of this exact product are published anywhere we could find, so the row shows two.'} Nothing is padded in: no stand-in, no marketing graphic, no spec sheet.</p>` : '';
    view.innerHTML = `<div class="page fade product-page">
      <a class="back" href="#/c/${esc(c.slug)}">← ${esc(c.name)}</a>
      ${gallery(p.images, esc(p.brand) + ' ' + esc(p.name))}
      ${photoNote}
      <div class="p-head">
        <span class="pick-brand">${esc(p.brand)}</span>
        <h1 class="p-name">${esc(p.name)}</h1>
        <div class="p-buyline"><span class="p-price">${p.price ? esc(inr(p.price)) : ''}</span><span class="p-store">at ${esc(p.store)}</span></div>
        <div class="p-rate">${star}<b>${esc(p.rating.toFixed(1))}</b><span>${esc(count(p.ratings))} ratings</span><em>${esc(b.name)}</em></div>
      </div>
      ${specs ? `<div class="specs">${specs}</div>` : ''}
      <div class="tri">
        <p class="tri-row"><span class="tri-n">01</span><span class="tri-t">${esc(p.what || '')}</span></p>
        <p class="tri-row"><span class="tri-n">02</span><span class="tri-t">${esc(p.does || '')}</span></p>
        <p class="tri-row"><span class="tri-n">03</span><span class="tri-t">${esc(p.beat || p.why || '')}</span></p>
      </div>
      ${other ? `<div class="p-section alt-block"><h2>The other pick for this branch</h2>
        <a class="alt big" href="#/p/${esc(pickSlug(c, b, otherIdx))}">
          <span class="alt-name">${esc(other.brand)} ${esc(other.name)}</span>
          <span class="alt-why">${esc(other.what || '')}</span>
          <span class="alt-line">${other.price ? esc(inr(other.price)) + ' · ' : ''}${esc(other.store || '')}${other.rating ? ' · ' + esc(other.rating.toFixed(1)) + ' with ' + esc(count(other.ratings)) + ' ratings' : ''}</span>
        </a></div>` : ''}
      <div class="p-section"><h2>What it had to prove</h2>
        <p class="prove-label">Had to clear</p>
        <p class="gate-line">${check}<span>${esc(b.gate || c.gate)}</span></p>
        ${p.proof ? `<p class="prove-label">Had to beat</p><p class="proof">${esc(p.proof)}</p>` : ''}
      </div>
      <div class="p-section bar-block">
        <p class="floor-note">Bar for this category: ${barLine()}</p>
        ${p.checked ? `<p class="checked-line">Price and ratings last checked ${esc(prettyDate(p.checked))}.</p>` : ''}
        ${p.evidenceNote ? `<p class="checked-line">${esc(p.evidenceNote)}</p>` : ''}
      </div>
      ${b.alt ? `<div class="p-section alt-block"><h2>Level with it</h2>
        <a class="alt big" href="${esc(b.alt.url)}" target="_blank" rel="noopener noreferrer">
          <span class="alt-name">${esc(b.alt.brand)} ${esc(b.alt.name)}</span>
          <span class="alt-why">${esc(b.alt.level)}</span>
          <span class="alt-line">${b.alt.price ? esc(inr(b.alt.price)) + ' · ' : ''}${esc(b.alt.store || '')}${b.alt.rating ? ' · ' + esc(b.alt.rating.toFixed(1)) + ' with ' + esc(count(b.alt.ratings)) + ' ratings' : ''}</span>
        </a></div>` : ''}
      ${b.more && b.more.length ? `<details class="more"><summary>Also considered · ${b.more.length}</summary>${b.more.map((m) => `<div class="more-row"><span>${esc(m.name)}</span><em>${esc(m.why)}</em></div>`).join('')}</details>` : ''}
      <div class="buybar"><div class="buybar-price">${p.price ? esc(inr(p.price)) : ''}<span>${esc(p.store)}</span></div>
        <a class="buy" href="${esc(p.url)}" target="_blank" rel="noopener noreferrer">Buy at ${esc(p.store)} ${arrow}</a></div>
    </div>`;
    wireGallery(view);
  }

  /* ---------- the bar ---------- */
  function barPage() {
    renderRail(null); renderChips(null);
    const b = DATA.bar;
    const floorCard = `<div class="bar-card"><span class="label">The reviews filter, first</span><div class="bar-figure">above ${b.floor.rating.toFixed(1)}<small>with ${count(b.floor.count)}+ ratings on the listing that carries the price</small></div><p>This gate is absolute and it comes first. A product under it does not go in however good it looks on paper, and a count borrowed from another size, colour or pack never counts. A product at exactly 4.2, or at 980 ratings, is out.</p></div>`;
    const checkCard = `<div class="bar-card"><span class="label">Then quality</span><div class="bar-figure">the best of those<small>materials, performance, how long it lasts, what it costs to run</small></div><p>Among the products that clear the filter, the pick is the best one, whether that is a Rs 300 jar or a Rs 40,000 machine. Price never decides, and nothing wins on reviews alone. Where the evidence rests on a published test rather than buyers, the row says so.</p></div>`;
    view.innerHTML = `<div class="page fade narrow">
      <header class="cathero"><a class="back" href="#/">← The shelf</a><h1>How a pick is made</h1><p class="cat-lede">${esc(b.intro)}</p></header>
      <div class="bar-cards">${floorCard}${checkCard}</div>
      ${b.popular ? `<div class="p-section"><h2>The pick, after the numbers</h2><p>${esc(b.popular)}</p></div>` : ''}
      <div class="p-section"><h2>What disqualifies a listing</h2><ul class="bar-list">${b.disqualify.map((d) => `<li>${esc(d)}</li>`).join('')}</ul></div>
      ${b.photos ? `<div class="p-section"><h2>The photographs</h2><p>${esc(b.photos)}</p></div>` : ''}
      <p class="floor-note">${esc(b.note)}</p>
    </div>`;
  }

  function notFound() {
    view.innerHTML = `<div class="page fade"><h1 class="hero-title">Not here</h1><p class="hero-lede">That page does not exist. <a href="#/" style="text-decoration:underline">Back to the shelf</a>.</p></div>`;
  }

  function route() {
    const h = location.hash.replace(/^#\/?/, '');
    if (!h) return home();
    if (h === 'bar') return barPage();
    let m = h.match(/^c\/([a-z0-9-]+)/);
    if (m) return category(m[1]);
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
        .then((parts) => ({ ...meta, groups: parts.map((p, i) => ({ name: man.groups[i].name, categories: p.categories })) })))
      .then((d) => {
        DATA = d; setFoot(); route(); wireSearch();
        window.addEventListener('hashchange', () => { route(); window.scrollTo(0, 0); });
      })
      .catch((e) => { view.innerHTML = '<div class="page"><p>The shelf could not load its data.</p></div>'; console.error(e); });
    const onScroll = () => topbar.classList.toggle('is-stuck', window.scrollY > 6);
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
  boot();
})();
