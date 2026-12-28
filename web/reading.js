// Reading room: full public-domain texts from /content/books/*.json.
(() => {
  const TEXT = {
    uk: {shelf:'НА ПОЛИЦІ', chapter:'Розділ', prev:'← Назад', next:'Далі →', smaller:'А−', larger:'А+',
         smallerLabel:'Зменшити шрифт', largerLabel:'Збільшити шрифт', none:'За цим запитом нічого не знайдено.',
         fail:'Не вдалося відкрити книгу.', en:'англійською', uk:'українською',
         note:'Твір перебуває в суспільному надбанні. Ілюстрації та діаграми не включено.',
         kind:{manual:'підручник', fiction:'художня проза', history:'історія', essay:'есе'}},
    en: {shelf:'ON THE SHELF', chapter:'Chapter', prev:'← Back', next:'Onward →', smaller:'A−', larger:'A+',
         smallerLabel:'Smaller text', largerLabel:'Larger text', none:'Nothing matches this search.',
         fail:'Could not open the book.', en:'in English', uk:'in Ukrainian',
         note:'This work is in the public domain. Illustrations and diagrams are not included.',
         kind:{manual:'manual', fiction:'fiction', history:'history', essay:'essay'}}
  };
  const cache = new Map();
  let bookId = null;
  const lang = () => (window.APP_I18N?.language === 'en' ? 'en' : 'uk');
  const esc = value => String(value).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
  const stored = (key, fallback) => { try { return Number(localStorage.getItem(key) ?? fallback) || fallback; } catch { return fallback; } };
  const store = (key, value) => { try { localStorage.setItem(key, value); } catch { /* private mode */ } };

  function load(name) {
    if (!cache.has(name)) cache.set(name, fetch(`/content/books/${name}.json`).then(response => {
      if (!response.ok) throw new Error(name);
      return response.json();
    }).catch(error => { cache.delete(name); throw error; }));
    return cache.get(name);
  }

  async function render() {
    const t = TEXT[lang()];
    const index = document.querySelector('#library-index');
    const main = document.querySelector('#library-main');
    try {
      const all = await load('index');
      const query = (document.querySelector('#library-search')?.value || '').trim().toLocaleLowerCase();
      const items = all.filter(b => !query || `${b.title} ${b.author} ${b.year}`.toLocaleLowerCase().includes(query));
      // Books in the interface language come first.
      items.sort((a, b) => (b.language === lang()) - (a.language === lang()));
      if (!items.some(b => b.id === bookId)) bookId = items[0]?.id || null;
      if (libraryTab !== 'shelf') return;
      index.innerHTML = `<div class="library-index-heading">${t.shelf}</div>${items.map((b, i) => `<button type="button" class="library-index-item shelf-item ${b.id === bookId ? 'active' : ''}" data-shelf="${b.id}"><span>${String(i + 1).padStart(2, '0')}</span><b lang="${b.language}">${esc(b.title)}</b><small>${esc(b.author)} · ${b.year} · ${t[b.language]}</small></button>`).join('')}`;
      index.querySelectorAll('[data-shelf]').forEach(button => button.addEventListener('click', () => { bookId = button.dataset.shelf; render(); }));
      if (!bookId) { main.innerHTML = `<p class="library-empty">${t.none}</p>`; return; }
      const book = await load(bookId);
      if (libraryTab !== 'shelf' || book.id !== bookId) return;
      show(book, main, t);
    } catch {
      main.innerHTML = `<p class="library-empty">${t.fail}</p>`;
    }
  }

  function show(book, main, t, focus = '') {
    const last = book.chapters.length - 1;
    const number = Math.min(stored(`shelf:${book.id}`, 0), last);
    const chapter = book.chapters[number];
    const size = stored('shelf:size', 17);
    const nav = `<div class="shelf-controls"><button type="button" class="secondary-button" data-turn="-1" ${number === 0 ? 'disabled' : ''}>${t.prev}</button>
      <select aria-label="${t.chapter}">${book.chapters.map((c, i) => `<option value="${i}" ${i === number ? 'selected' : ''}>${esc(c.title)}</option>`).join('')}</select>
      <button type="button" class="secondary-button" data-turn="1" ${number === last ? 'disabled' : ''}>${t.next}</button></div>`;
    const body = chapter.blocks.map(b => b.h ? `<h4>${esc(b.h)}</h4>` : b.pre ? `<pre>${esc(b.pre)}</pre>` : `<p>${esc(b.p)}</p>`).join('');
    main.innerHTML = `<div class="reading-meta"><span>${t.kind[book.kind]}</span><span>${book.year}</span><span>${t[book.language]}</span></div>
      <h2 class="reading-title">${esc(book.title)}</h2><p class="reading-byline">${esc(book.author)}</p>
      <div class="shelf-controls"><button type="button" class="secondary-button" data-size="-1" aria-label="${t.smallerLabel}">${t.smaller}</button><button type="button" class="secondary-button" data-size="1" aria-label="${t.largerLabel}">${t.larger}</button></div>
      ${nav}<div class="book-page" lang="${book.language}" style="--book-size:${size}px"><h4>${esc(chapter.title)}</h4>${body}<div class="book-end">❦</div></div>${nav}
      <p class="library-footnote">${t.note}</p>`;
    const turn = to => { store(`shelf:${book.id}`, to); show(book, main, t); main.scrollIntoView({block:'start'}); };
    main.querySelectorAll('[data-turn]').forEach(b => b.addEventListener('click', () => turn(number + Number(b.dataset.turn))));
    main.querySelectorAll('select').forEach(s => s.addEventListener('change', () => turn(Number(s.value))));
    main.querySelectorAll('[data-size]').forEach(b => b.addEventListener('click', () => {
      store('shelf:size', Math.max(14, Math.min(24, size + Number(b.dataset.size))));
      show(book, main, t, b.dataset.size);
    }));
    if (focus) main.querySelector(`[data-size="${focus}"]`)?.focus();
  }

  window.CLUB_READING = {render};
})();
