// Articles and famous games. Content lives in /content/*.json.
(() => {
  const TEXT = {
    uk: {all:'Усі розділи', order:'Порядок', bySection:'За розділами', byTitle:'За назвою', back:'← Попередній матеріал', related:'ДАЛІ ЧИТАТИ',
         takeaway:'ЩО ЗАПАМ’ЯТАТИ', sources:'Джерела', none:'За цим запитом нічого не знайдено.', load:'Завантажити на дошку', line:'Ходи',
         position:'ПОЗИЦІЯ', start:'Початок', prev:'← Хід', next:'Хід →', end:'Кінець', famous:'ПАРТІЇ З ПОЯСНЕННЯМИ',
         hint:'Перегортайте ходи. Підкреслені ходи мають пояснення.', lesson:'ЧОГО ВЧИТЬ ПАРТІЯ', fail:'Не вдалося завантажити матеріали бібліотеки.'},
    en: {all:'All sections', order:'Order', bySection:'By section', byTitle:'By title', back:'← Previous page', related:'READ NEXT',
         takeaway:'WHAT TO REMEMBER', sources:'Sources', none:'Nothing matches this search.', load:'Load on board', line:'Moves',
         position:'POSITION', start:'Start', prev:'← Move', next:'Move →', end:'End', famous:'ANNOTATED GAMES',
         hint:'Step through the moves. Underlined moves have a note.', lesson:'WHAT THE GAME TEACHES', fail:'Could not load the library content.'}
  };
  let data = null, loading = null;
  let articleId = null, gameId = null, ply = 0, category = '', order = 'section';
  const trail = [];
  const lang = () => (window.APP_I18N?.language === 'en' ? 'en' : 'uk');
  const pick = value => value?.[lang()] ?? value?.uk ?? '';
  const escapeHtml = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const query = () => (document.querySelector('#library-search')?.value || '').trim().toLocaleLowerCase();
  const fold = value => value.toLocaleLowerCase().replace(/[’']/g, '');

  async function load() {
    loading ||= Promise.all(['/content/articles.json', '/content/games.json'].map(async path => {
      const response = await fetch(path);
      if (!response.ok) throw new Error(path);
      return response.json();
    })).then(([articles, games]) => { data = {...articles, games: games.games}; })
      .catch(error => { loading = null; throw error; });
    return loading;
  }
  const searchText = item => fold([pick(item.title), pick(item.intro), pick(item.takeaway),
    ...(item.sections || []).flatMap(s => [pick(s.h), pick(s.p)])].join(' '));

  function open(id, remember = true) {
    if (remember && articleId && articleId !== id) trail.push(articleId);
    articleId = id;
    renderArticles();
    document.querySelector('#library-main').scrollIntoView({block:'nearest'});
  }

  function renderArticles() {
    const t = TEXT[lang()];
    const index = document.querySelector('#library-index');
    const main = document.querySelector('#library-main');
    const q = fold(query());
    let items = data.articles.filter(a => (!category || a.category === category) && (!q || searchText(a).includes(q)));
    // Title matches come first; otherwise keep the editorial order.
    if (order === 'title') items = [...items].sort((a, b) => pick(a.title).localeCompare(pick(b.title), lang()));
    else if (q) items = [...items].sort((a, b) => fold(pick(b.title)).includes(q) - fold(pick(a.title)).includes(q));
    if (!items.some(a => a.id === articleId)) articleId = items[0]?.id || null;
    const categoryName = id => pick(data.categories.find(c => c.id === id)?.title);
    index.innerHTML = `<div class="article-filters">
        <select id="article-category" aria-label="${t.all}"><option value="">${t.all}</option>${data.categories.map(c => `<option value="${c.id}" ${c.id === category ? 'selected' : ''}>${escapeHtml(pick(c.title))}</option>`).join('')}</select>
        <select id="article-order" aria-label="${t.order}"><option value="section" ${order === 'section' ? 'selected' : ''}>${t.bySection}</option><option value="title" ${order === 'title' ? 'selected' : ''}>${t.byTitle}</option></select>
      </div><div class="article-list">${items.map((a, i) => `<button type="button" class="library-index-item ${a.id === articleId ? 'active' : ''}" data-article="${a.id}"><span>${String(i + 1).padStart(2, '0')}</span><b>${escapeHtml(pick(a.title))}</b><small>${escapeHtml(categoryName(a.category))}</small></button>`).join('')}</div>`;
    index.querySelector('#article-category').addEventListener('change', e => { category = e.target.value; renderArticles(); });
    index.querySelector('#article-order').addEventListener('change', e => { order = e.target.value; renderArticles(); });
    index.querySelectorAll('[data-article]').forEach(b => b.addEventListener('click', () => open(b.dataset.article)));

    const a = data.articles.find(x => x.id === articleId);
    if (!a) { main.innerHTML = `<p class="library-empty">${t.none}</p>`; return; }
    const figure = a.fen ? `<div class="article-figure">${renderMiniBoard(a.fen)}<div><span class="section-label">${t.position}</span>${a.line ? `<p class="article-line">${escapeHtml(a.line.join(' '))}</p>` : ''}${a.caption ? `<p>${escapeHtml(pick(a.caption))}</p>` : ''}<button type="button" class="secondary-button" data-fen="${escapeHtml(a.fen)}">${t.load}</button></div></div>` : '';
    main.innerHTML = `<article class="article-body">
      ${trail.length ? `<button type="button" class="text-action article-back">${t.back}</button>` : ''}
      <div class="reading-meta"><span>${escapeHtml(categoryName(a.category))}</span></div>
      <h2 class="reading-title">${escapeHtml(pick(a.title))}</h2>
      <p>${escapeHtml(pick(a.intro))}</p>
      ${a.sections.map(s => `<h3>${escapeHtml(pick(s.h))}</h3>${pick(s.p).split('\n').map(p => `<p>${escapeHtml(p)}</p>`).join('')}`).join('')}
      ${figure}
      <div class="reading-takeaway"><span class="section-label">${t.takeaway}</span><p>${escapeHtml(pick(a.takeaway))}</p></div>
      <span class="section-label">${t.related}</span><div class="article-links">${a.related.map(id => data.articles.find(x => x.id === id)).filter(Boolean).map(x => `<button type="button" class="secondary-button" data-related="${x.id}">${escapeHtml(pick(x.title))}</button>`).join('')}</div>
      <div class="article-sources"><b>${t.sources}</b>${a.sources.map(id => data.sources[id]).map(s => `<a href="${escapeHtml(s.url)}" target="_blank" rel="noopener noreferrer">${escapeHtml(s.title)} ↗</a>`).join('')}</div>
    </article>`;
    main.querySelector('.article-back')?.addEventListener('click', () => open(trail.pop(), false));
    main.querySelectorAll('[data-related]').forEach(b => b.addEventListener('click', () => {
      category = ''; const search = document.querySelector('#library-search'); if (search) search.value = '';
      open(b.dataset.related);
    }));
    main.querySelectorAll('[data-fen]').forEach(b => b.addEventListener('click', () => loadStudyPosition(b.dataset.fen)));
  }

  function renderFamous() {
    const t = TEXT[lang()];
    const index = document.querySelector('#library-index');
    const main = document.querySelector('#library-main');
    const q = fold(query());
    const items = data.games.filter(g => !q || fold([pick(g.title), g.white, g.black, pick(g.event), g.year, g.opening.uk, g.opening.en].join(' ')).includes(q));
    if (!items.some(g => g.id === gameId)) { gameId = items[0]?.id || null; ply = 0; }
    index.innerHTML = `<div class="library-index-heading">${t.famous}</div><div class="article-list">${items.map((g, i) => `<button type="button" class="library-index-item ${g.id === gameId ? 'active' : ''}" data-game="${g.id}"><span>${String(i + 1).padStart(2, '0')}</span><b>${escapeHtml(pick(g.title))}</b><small>${escapeHtml(g.white)} — ${escapeHtml(g.black)} · ${g.year}</small></button>`).join('')}</div>`;
    index.querySelectorAll('[data-game]').forEach(b => b.addEventListener('click', () => { gameId = b.dataset.game; ply = 0; renderFamous(); }));
    const g = data.games.find(x => x.id === gameId);
    if (!g) { main.innerHTML = `<p class="library-empty">${t.none}</p>`; return; }
    const note = ply === 0 ? pick(g.intro) : pick(g.notes[String(ply)]);
    const moveNo = i => (i % 2 === 0 ? `${i / 2 + 1}. ` : '');
    main.innerHTML = `<div class="reading-meta"><span>${escapeHtml(pick(g.event))}</span><span>${g.year}</span><span>${escapeHtml(pick(g.opening))}</span><span>${g.result}</span></div>
      <h2 class="reading-title">${escapeHtml(pick(g.title))}</h2><p class="reading-byline">${escapeHtml(g.white)} — ${escapeHtml(g.black)} · ${t.hint}</p>
      <div class="viewer">${renderMiniBoard(g.fens[ply])}<div class="viewer-side">
        <div class="viewer-controls">${[['start', 0], ['prev', ply - 1], ['next', ply + 1], ['end', g.moves.length]].map(([key, to]) => `<button type="button" class="secondary-button" data-ply="${to}" data-key="${key}" ${to < 0 || to > g.moves.length || to === ply ? 'disabled' : ''}>${t[key]}</button>`).join('')}</div>
        <div class="viewer-moves">${g.moves.map((san, i) => `<button type="button" data-ply="${i + 1}" class="${i + 1 === ply ? 'active' : ''} ${g.notes[String(i + 1)] ? 'noted' : ''}">${moveNo(i)}${escapeHtml(san)}</button>`).join('')}</div>
        <div class="viewer-note" aria-live="polite">${escapeHtml(note)}</div>
        <button type="button" class="secondary-button" data-fen="${escapeHtml(g.fens[ply])}">${t.load}</button></div></div>
      <div class="article-body"><div class="reading-takeaway"><span class="section-label">${t.lesson}</span><p>${escapeHtml(pick(g.takeaway))}</p></div>
      <p class="article-line">${escapeHtml(g.pgn)}</p>
      <div class="article-sources"><b>${t.sources}</b><a href="${escapeHtml(g.source)}" target="_blank" rel="noopener noreferrer">Wikipedia — ${escapeHtml(g.title.en)} ↗</a></div></div>`;
    main.querySelectorAll('[data-ply]').forEach(b => b.addEventListener('click', () => {
      const key = b.dataset.key; ply = Number(b.dataset.ply); renderFamous();
      if (key) main.querySelector(`[data-key="${key}"]:not(:disabled)`)?.focus();
    }));
    main.querySelector('[data-fen]').addEventListener('click', e => loadStudyPosition(e.target.dataset.fen));
  }

  async function render(tab) {
    try { await load(); }
    catch { document.querySelector('#library-main').innerHTML = `<p class="library-empty">${TEXT[lang()].fail}</p>`; return; }
    if (libraryTab !== tab) return;
    (tab === 'famous' ? renderFamous : renderArticles)();
  }
  window.CLUB_LIBRARY = {render};
})();
