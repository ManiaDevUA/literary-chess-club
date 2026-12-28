const PIECES = {
  K: ['♔', 'Король'], Q: ['♕', 'Ферзь'], R: ['♖', 'Тура'], B: ['♗', 'Слон'], N: ['♘', 'Кінь'], P: ['♙', 'Пішак'],
  k: ['♚', 'Король'], q: ['♛', 'Ферзь'], r: ['♜', 'Тура'], b: ['♝', 'Слон'], n: ['♞', 'Кінь'], p: ['♟', 'Пішак']
};
const FILES = 'abcdefgh';
const MODE_HUMAN_AI = 'Гравець проти комп’ютера';
const MODE_HUMAN = 'Двоє гравців';
const MODE_AI_AI = 'Комп’ютер проти комп’ютера';
const SUPPORTED_LANGUAGES = [{code:'uk',name:'Українська',search:'ukrainian українська'},{code:'en',name:'English',search:'english англійська'}];
const LEVEL_INFO = {
  'Початківець': 'Початковий рівень', 'Легкий': 'Спокійна гра', 'Середній': 'Суперник для практики',
  'Сильний': 'Потребує плану', 'Майстер': 'Найвищий вбудований рівень'
};

let game = null;
let selectedSquare = null;
let selectedTargets = [];
let flipped = false;
let bestMove = null;
let debugEnabled = false;
let aiLoopRunning = false;
let clockValues = [600, 600];
let clockInitial = 600;
let clockIncrement = 0;
let clockRunning = false;
let clockActiveSide = null;
let clockDeadline = 0;
let clockTimeoutPending = false;
let clockInterval = null;
let promotionResolve = null;
let toastTimer = null;
let activeView = 'home';
let konamiIndex = 0;
let hintsEnabled = true;
let selectedLanguageSearch = '';
let chesscomPreview = null;
let trainerState = null;
let trainerSelectedSquare = null;
let trainerBusy = false;
let trainerLoading = false;
let trainerFeedback = null;
let trainerHintVisible = false;
let lastHumanClock = 600;
let knightTourFrame = null;
let knightTourStart = 0;
let homeRevealObserver = null;
const konami = ['ArrowUp','ArrowUp','ArrowDown','ArrowDown','ArrowLeft','ArrowRight','ArrowLeft','ArrowRight','b','a'];
const THEMES = [
  ['classic','Класична'],['dark','Темна'],['sweet','Солодке королівство'],
  ['gothic','Готична'],['newyear-morning','Новорічна · ранок'],['newyear-evening','Новорічна · вечір']
];
const COUNTRY_CODES = `AD AE AF AG AI AL AM AO AQ AR AS AT AU AW AX AZ BA BB BD BE BF BG BH BI BJ BL BM BN BO BQ BR BS BT BV BW BY BZ CA CC CD CF CG CH CI CK CL CM CN CO CR CU CV CW CX CY CZ DE DJ DK DM DO DZ EC EE EG EH ER ES ET FI FJ FK FM FO FR GA GB GD GE GF GG GH GI GL GM GN GP GQ GR GS GT GU GW GY HK HM HN HR HT HU ID IE IL IM IN IO IQ IR IS IT JE JM JO JP KE KG KH KI KM KN KP KR KW KY KZ LA LB LC LI LK LR LS LT LU LV LY MA MC MD ME MF MG MH MK ML MM MN MO MP MQ MR MS MT MU MV MW MX MY MZ NA NC NE NF NG NI NL NO NP NR NU NZ OM PA PE PF PG PH PK PL PM PN PR PS PT PW PY QA RE RO RS RW SA SB SC SD SE SG SH SI SJ SK SL SM SN SO SR SS ST SV SX SY SZ TC TD TF TG TH TJ TK TL TM TN TO TR TT TV TW TZ UA UG UM US UY UZ VA VC VE VG VI VN VU WF WS YE YT ZA ZM ZW`.split(' ');
const regionNamesUk = typeof Intl !== 'undefined' && Intl.DisplayNames ? new Intl.DisplayNames(['uk'], {type:'region'}) : null;
const COUNTRIES = COUNTRY_CODES.filter(code => code !== 'RU').map(code => [code, regionNamesUk?.of(code) || code]).concat([['ZZ','Інша країна']]).sort((a,b) => a[1].localeCompare(b[1], 'uk'));
const COUNTRY_NAMES = Object.fromEntries(COUNTRIES);

const $ = (selector) => document.querySelector(selector);
const esc = (value) => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

function countryFlag(code) {
  const value = String(code || '').toUpperCase();
  if (!/^[A-Z]{2}$/.test(value) || value === 'RU' || value === 'ZZ') return '';
  return String.fromCodePoint(...[...value].map(char => 0x1F1E6 + char.charCodeAt(0) - 65));
}
function countryName(code) {
  const value = String(code || '').toUpperCase();
  if (!value || value === 'RU') return '';
  if (value === 'ZZ') return game?.profile?.language === 'en' ? 'Other' : 'Інша країна';
  const locale = game?.profile?.language === 'en' ? 'en' : 'uk';
  try { return new Intl.DisplayNames([locale], {type:'region'}).of(value) || COUNTRY_NAMES[value] || value; }
  catch { return COUNTRY_NAMES[value] || value; }
}
function setFlaggedName(node, name, country) {
  if (!node) return;
  const flag = countryFlag(country);
  node.innerHTML = `${flag ? `<span class="country-flag" aria-label="${esc(COUNTRY_NAMES[country] || country)}">${flag}</span>` : ''}${esc(name || 'Гравець')}`;
}
function applyLanguage(code) {
  window.APP_I18N?.apply(code);
  renderLanguageSettings();
}
function renderLanguageSettings() {
  const code = game?.profile?.language || 'uk';
  const isEn = code === 'en';
  const current = $('#language-current');
  if (current) current.textContent = isEn ? 'English' : 'Українська';
  const results = $('#language-results');
  if (!results) return;
  const term = selectedLanguageSearch.toLocaleLowerCase();
  const matches = SUPPORTED_LANGUAGES.filter(item =>
    `${item.name} ${item.search} ${item.code}`.toLocaleLowerCase().includes(term)
  );
  results.innerHTML = matches.length
    ? `<div class="language-results-list" role="listbox" aria-label="${isEn ? 'Available languages' : 'Доступні мови'}">${matches.map(item =>
        `<button type="button" class="language-result ${item.code === code ? 'active' : ''}" data-language="${item.code}" role="option" aria-selected="${item.code === code}"><span>${item.name}</span><small>${item.code === code ? (isEn ? 'Selected' : 'Обрано') : (isEn ? 'Select' : 'Обрати')}</small></button>`
      ).join('')}</div>`
    : `<p class="language-empty">${isEn ? 'No matching language.' : 'Мову не знайдено.'}</p>`;
  results.querySelectorAll('[data-language]').forEach(button =>
    button.addEventListener('click', () => chooseLanguage(button.dataset.language))
  );
}
async function chooseLanguage(language) {
  try {
    game.profile = await api('/api/language', {language});
    selectedLanguageSearch = '';
    $('#language-search-input').value = '';
    renderLanguageSettings();
    applyLanguage(language);
    renderState();
    if (activeView === 'learn') renderLibrary();
    initHomeReveal();
    toast(language === 'en' ? 'Interface language changed to English.' : 'Мову інтерфейсу змінено на українську.');
  } catch (error) { toast(error.message, true); }
}

function renderMedia(target, media, fallback = '♟') {
  if (!target) return;
  target.replaceChildren();
  target.classList.toggle('has-media', !!media);
  if (media && media.startsWith('data:video/')) {
    const video = document.createElement('video');
    video.src = media; video.autoplay = true; video.muted = true; video.loop = true; video.playsInline = true;
    video.setAttribute('aria-label', 'Аватар профілю');
    target.append(video);
  } else if (media && media.startsWith('data:image/')) {
    const image = document.createElement('img');
    image.src = media; image.alt = 'Аватар профілю';
    target.append(image);
  } else target.textContent = fallback || '♟';
}
function fileToDataUrl(file) {
  return new Promise((resolve, reject) => {
    if (!file) return resolve('');
    if (file.size > 4 * 1024 * 1024) return reject(new Error('Файл має бути меншим за 4 МБ.'));
    const allowed = ['image/png','image/jpeg','image/webp','image/gif','video/mp4','video/webm'];
    if (!allowed.includes(file.type)) return reject(new Error('Підтримуються PNG, JPG, WebP, GIF, MP4 та WebM.'));
    const reader = new FileReader();
    reader.onload = () => resolve(String(reader.result || ''));
    reader.onerror = () => reject(new Error('Не вдалося прочитати файл.'));
    reader.readAsDataURL(file);
  });
}
function renderBannerPreview(target, media) {
  if (!target) return;
  target.style.backgroundImage = media
    ? `linear-gradient(0deg,rgba(15,27,22,.48),transparent 75%),url("${media}")`
    : '';
}
function applyTheme(theme) {
  const selected = THEMES.some(([id]) => id === theme) ? theme : 'classic';
  if (selected === 'classic') document.body.removeAttribute('data-theme');
  else document.body.dataset.theme = selected;
}
function renderSettings() {
  const theme = game?.profile?.theme || 'classic';
  applyTheme(theme);
  const language = game?.profile?.language || 'uk';
  if (window.APP_I18N && window.APP_I18N.language !== language) window.APP_I18N.apply(language);
  $('#settings-current').textContent = THEMES.find(([id]) => id === theme)?.[1] || 'Класична';
  document.querySelectorAll('[data-theme-choice]').forEach(button => {
    button.classList.toggle('active', button.dataset.themeChoice === theme);
  });
  renderLanguageSettings();
}
async function chooseTheme(theme) {
  try {
    game.profile = await api('/api/settings', {theme});
    applyTheme(theme); renderSettings();
    toast(`Тему «${THEMES.find(([id])=>id===theme)?.[1] || 'Класична'}» застосовано.`);
  } catch (error) { toast(error.message, true); }
}

async function api(path, body) {
  const options = body === undefined ? {} : {method: 'POST', headers: {'Content-Type':'application/json'}, body: JSON.stringify(body)};
  const response = await fetch(path, options);
  const data = path.endsWith('export-pgn') ? await response.text() : await response.json();
  if (!response.ok) throw new Error(data.error || 'Помилка локального сервера.');
  if (data && data.profile && game?.profile) {
    if (!Object.prototype.hasOwnProperty.call(data.profile, 'avatar_media')) data.profile.avatar_media = game.profile.avatar_media || '';
    if (!Object.prototype.hasOwnProperty.call(data.profile, 'banner_media')) data.profile.banner_media = game.profile.banner_media || '';
  }
  return data;
}

function toast(message, error = false) {
  const node = document.createElement('div');
  node.className = `toast${error ? ' error' : ''}`;
  node.textContent = message;
  $('#toast-region').append(node);
  setTimeout(() => node.remove(), 3200);
}

let modalReturnFocus = null;
function openModal(title, eyebrow, body, buttons = []) {
  if ($('#modal-backdrop').hidden) modalReturnFocus = document.activeElement;
  $('#modal-title').textContent = title;
  $('#modal-eyebrow').textContent = eyebrow || 'НАЛАШТУВАННЯ';
  $('#modal-body').innerHTML = body;
  const foot = $('#modal-foot');
  foot.innerHTML = '';
  buttons.forEach(button => {
    const el = document.createElement('button');
    el.className = button.primary ? 'primary-button' : 'secondary-button';
    el.textContent = button.label;
    el.addEventListener('click', button.onClick);
    foot.append(el);
  });
  $('#modal-backdrop').hidden = false;
  $('#modal-close').focus();
}
function closeModal() {
  $('#modal-backdrop').hidden = true;
  $('#modal-body').innerHTML = '';
  $('#modal-foot').innerHTML = '';
  if (modalReturnFocus?.isConnected) modalReturnFocus.focus();
  modalReturnFocus = null;
  if (promotionResolve) { promotionResolve(null); promotionResolve = null; }
}

function squareName(square) { return FILES[square % 8] + String(Math.floor(square / 8) + 1); }
function displaySquare(row, col) {
  const file = flipped ? 7 - col : col;
  const rank = flipped ? row : 7 - row;
  return rank * 8 + file;
}
function boardCoords() {
  const files = flipped ? [...FILES].reverse() : [...FILES];
  const ranks = flipped ? [...'12345678'] : [...'87654321'];
  ['files-top','files-bottom'].forEach(id => { $( '#' + id ).innerHTML = files.map(f => `<span>${f}</span>`).join(''); });
  ['ranks-left','ranks-right'].forEach(id => { $( '#' + id ).innerHTML = ranks.map(r => `<span>${r}</span>`).join(''); });
}

function renderBoard() {
  if (!game) return;
  boardCoords();
  const root = $('#chessboard');
  const squares = [];
  const checkedKing = game.check ? (game.turn === 'white' ? game.pieces.indexOf('K') : game.pieces.indexOf('k')) : -1;
  for (let row = 0; row < 8; row++) {
    for (let col = 0; col < 8; col++) {
      const sq = displaySquare(row, col);
      const piece = game.pieces[sq];
      const isLight = ((sq % 8) + Math.floor(sq / 8)) % 2 === 0;
      const classes = ['square', isLight ? 'light' : 'dark'];
      if (game.last_move && (sq === parseSquare(game.last_move.slice(0,2)) || sq === parseSquare(game.last_move.slice(2,4)))) classes.push('last-move');
      if (selectedSquare === sq) classes.push('selected');
      if (bestMove && (sq === parseSquare(bestMove.slice(0,2)) || sq === parseSquare(bestMove.slice(2,4)))) classes.push('best-move');
      if (sq === checkedKing) classes.push('check-square');
      if (selectedTargets.includes(sq) && hintsEnabled) classes.push(game.pieces[sq] !== '.' ? 'capture-marker' : '');
      let marker = selectedTargets.includes(sq) && hintsEnabled && game.pieces[sq] === '.' ? '<span class="legal-marker"></span>' : '';
      const symbol = piece !== '.' ? `<span class="piece ${piece === piece.toUpperCase() ? 'white' : 'black'}">${PIECES[piece][0]}</span>` : '';
      const coords = '';
      const label = `${squareName(sq)}${piece !== '.' ? ', ' + PIECES[piece][1] : ''}`;
      squares.push(`<button class="${classes.filter(Boolean).join(' ')}" data-square="${sq}" role="gridcell" aria-label="${esc(label)}">${coords}${marker}${symbol}</button>`);
    }
  }
  const focused = root.contains(document.activeElement) ? document.activeElement.dataset.square : null;
  root.innerHTML = squares.join('');
  if (focused !== null) root.querySelector(`[data-square="${focused}"]`)?.focus();
  root.classList.toggle('neon-board', !!game.neon);
  document.body.classList.toggle('neon-theme', !!game.neon);
  const hint = game.neon ? 'Особливий вигляд активовано' : game.finished ? 'Партію завершено' : game.thinking ? 'Комп’ютер аналізує позицію' : 'Обери фігуру, потім поле для ходу';
  $('#board-hint').textContent = hint;
  if (debugEnabled) renderDebug();
}
function parseSquare(s) { return FILES.indexOf(s[0]) + (Number(s[1])-1)*8; }

function renderHistory() {
  const list = $('#move-list');
  const history = game.history || [];
  $('#move-count').textContent = `${Math.ceil(history.length/2)} ${history.length === 1 ? 'хід' : 'ходів'}`;
  if (!history.length) {
    list.innerHTML = '<div class="empty-history"><span>—</span><p>Ходи з’являться тут<br>після першого переміщення</p></div>';
    return;
  }
  const rows = [];
  for (let i = 0; i < history.length; i += 2) {
    const white = history[i];
    const black = history[i+1];
    rows.push(`<div class="move-row"><span class="move-number">${Math.floor(i/2)+1}.</span><span class="move-san ${i === history.length-1 ? 'latest' : ''}">${esc(white.san)}</span><span class="move-san ${i+1 === history.length-1 ? 'latest' : ''}">${black ? esc(black.san) : ''}</span></div>`);
  }
  list.innerHTML = rows.join('');
  list.scrollTop = list.scrollHeight;
}

function renderState() {
  if (!game) return;
  $('#mode-select').value = game.mode;
  $('#opponent-field').style.display = game.mode === MODE_HUMAN ? 'none' : '';
  populateOpponentSelect();
  const cfg = game.opponent_config || {};
  $('#opponent-name').textContent = cfg.name || game.opponent;
  $('#opponent-caption').textContent = `${game.mode === MODE_HUMAN ? 'Локальний суперник' : 'Комп’ютер'} · ${cfg.rating || 1200} Elo`;
  $('#opponent-avatar').textContent = cfg.avatar || '♟';
  $('#opponent-card-avatar').textContent = cfg.avatar || '♟';
  $('#opponent-card-name').textContent = cfg.name || game.opponent;
  $('#opponent-card-rating').textContent = `${game.opponent === 'ZERO' ? 'Абсолютний суперник' : game.opponent === 'Кіт-майстер' ? 'Таємний суперник' : (LEVEL_INFO[game.opponent] || 'Власний профіль')} · ${cfg.rating || 1200} Elo`;
  setFlaggedName($('#white-name'), game.profile.name, game.profile.country);
  renderMedia($('#white-avatar'), game.profile.avatar_media, game.profile.avatar);
  const countryLabel = countryName(game.profile.country) || '';
  $('#white-caption').textContent = `Білі · ${game.profile.elo} Elo${countryLabel ? ' · ' + countryLabel : ''}`;
  setFlaggedName($('#mini-name'), game.profile.name, game.profile.country);
  renderMedia($('#mini-avatar'), game.profile.avatar_media, game.profile.avatar);
  $('#mini-elo').textContent = game.profile.elo;
  $('#mini-description').textContent = [countryLabel, game.profile.description || ''].filter(Boolean).join(' · ');
  const miniProfile = $('#open-profile');
  miniProfile.classList.toggle('has-banner', !!game.profile.banner_media);
  miniProfile.style.backgroundImage = game.profile.banner_media
    ? `linear-gradient(90deg,rgba(20,34,27,.88),rgba(20,34,27,.65)),url("${game.profile.banner_media}")` : '';
  renderSettings();
  $('#game-status').textContent = game.status;
  $('#status-detail').textContent = game.finished ? game.message : game.thinking ? 'Розрахунок ходу на цьому комп’ютері' : game.check ? 'Король під шахом — потрібно усунути загрозу' : !game.rated && game.mode !== MODE_AI_AI ? 'Партія без зміни рейтингу' : game.turn === 'white' ? 'Ваш хід або хід білих' : 'Хід чорних';
  $('#game-status-dot').className = 'status-dot large' + (game.thinking ? ' thinking' : game.check ? ' alert' : '');
  $('#white-turn-mark').classList.toggle('active', game.turn === 'white' && !game.finished);
  $('#black-turn-mark').classList.toggle('active', game.turn === 'black' && !game.finished);
  $('#new-game').disabled = false;
  renderBoard();
  renderHistory();
  renderClocks();
  if (activeView === 'profile') renderProfileDetails(false);
  if (debugEnabled) renderDebug();
}
function populateOpponentSelect() {
  const select = $('#opponent-select');
  const names = (game.opponents || []).map(o => o.name);
  if (!names.includes(game.opponent)) names.push(game.opponent);
  select.innerHTML = names.map(name => `<option value="${esc(name)}">${esc(name)}</option>`).join('');
  select.value = game.opponent;
}

async function refreshState() {
  game = await api('/api/state');
  renderState();
}
async function loadInitial() {
  try {
    game = await api('/api/state');
    game.profile = await api('/api/profile');
    applyLanguage(game.profile.language || 'uk');
    renderState();
    const botMode = game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI;
    if (botMode) $('#clock-select').value = '0';
    else lastHumanClock = Number($('#clock-select').value) || 600;
    const timer = botMode ? 0 : Number($('#clock-select').value);
    resetClock(timer);
    if (clockInitial > 0 && !game.finished) armClock(game.turn);
    startClockInterval();
    switchView('home');
    if (game.mode === MODE_AI_AI || (game.mode === MODE_HUMAN_AI && game.turn === 'black')) maybeAi();
  } catch (error) { toast(error.message, true); }
}

async function makeMove(uci) {
  try {
    const movingSide = game.turn;
    selectedSquare = null; selectedTargets = [];
    game = await api('/api/move', {uci});
    bestMove = null;
    afterSuccessfulMove(movingSide);
    renderState();
    if (game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI) maybeAi();
  } catch (error) { toast(error.message, true); await refreshState(); }
}
function isBotMode() {
  return !!game && (game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI);
}
function clockIndex(side) { return side === 'white' ? 0 : 1; }
function clockRemaining(side, now = Date.now()) {
  const index = clockIndex(side);
  if (clockRunning && clockActiveSide === side && clockDeadline) {
    return Math.max(0, (clockDeadline - now) / 1000);
  }
  return Math.max(0, clockValues[index]);
}
function armClock(side, now = Date.now()) {
  if (clockInitial <= 0 || !game || game.finished || isBotMode()) {
    clockRunning = false;
    clockActiveSide = null;
    clockDeadline = 0;
    return;
  }
  clockActiveSide = side;
  clockRunning = true;
  clockDeadline = now + clockValues[clockIndex(side)] * 1000;
  renderClocks();
}
function afterSuccessfulMove(movingSide) {
  const now = Date.now();
  if (clockInitial > 0 && !game.finished && !isBotMode()) {
    if (clockRunning && clockActiveSide) {
      const activeIndex = clockIndex(clockActiveSide);
      clockValues[activeIndex] = clockRemaining(clockActiveSide, now);
    }
    if (clockIncrement > 0 && movingSide) {
      const movedIndex = clockIndex(movingSide);
      clockValues[movedIndex] += clockIncrement;
    }
    armClock(game.turn, now);
  } else {
    clockRunning = false;
    clockActiveSide = null;
    clockDeadline = 0;
  }
}

async function maybeAi() {
  if (aiLoopRunning || !game || game.finished) return;
  const shouldMove = game.mode === MODE_AI_AI || (game.mode === MODE_HUMAN_AI && game.turn === 'black');
  if (!shouldMove) return;
  if (clockInitial > 0 && !isBotMode() && !clockRunning) armClock(game.turn);
  aiLoopRunning = true;
  try {
    while (game && !game.finished && (game.mode === MODE_AI_AI || (game.mode === MODE_HUMAN_AI && game.turn === 'black'))) {
      game.thinking = true;
      game.can_move = false;
      renderState();
      const depth = Number(game.opponent_config?.depth || 2);
      const thinkDelay = Math.min(4400, 1600 + depth * 560);
      await new Promise(resolve => setTimeout(resolve, thinkDelay));
      const positionBeforeAi = game.fen;
      const movingSide = game.turn;
      game = await api('/api/ai-move', {});
      if (positionBeforeAi !== game.fen) afterSuccessfulMove(movingSide);
      else renderClocks();
      renderState();
      if (game.mode !== MODE_AI_AI || game.finished) break;
      await new Promise(resolve => setTimeout(resolve, 650));
    }
  } catch (error) { toast(error.message, true); }
  finally { aiLoopRunning = false; }
}

function onBoardClick(event) {
  const button = event.target.closest('[data-square]');
  if (!button || !game || !game.can_move || game.finished) return;
  const sq = Number(button.dataset.square);
  const piece = game.pieces[sq];
  if (selectedSquare !== null) {
    const candidates = game.legal_moves.filter(uci => parseSquare(uci.slice(0,2)) === selectedSquare && parseSquare(uci.slice(2,4)) === sq);
    if (candidates.length) {
      if (candidates.length > 1) {
        choosePromotion(candidates).then(uci => { if (uci) makeMove(uci); });
      } else makeMove(candidates[0]);
      return;
    }
  }
  if (piece !== '.' && ((piece === piece.toUpperCase()) === (game.turn === 'white'))) {
    selectedSquare = sq;
    selectedTargets = game.legal_moves.filter(uci => parseSquare(uci.slice(0,2)) === sq).map(uci => parseSquare(uci.slice(2,4)));
  } else {
    selectedSquare = null; selectedTargets = [];
  }
  renderBoard();
}
function choosePromotion(candidates) {
  return new Promise(resolve => {
    promotionResolve = resolve;
    const color = game.turn === 'white' ? 'white' : 'black';
    const options = [{code:'q', name:'Ферзь', glyph: color === 'white' ? '♕' : '♛'}, {code:'r',name:'Тура',glyph:color === 'white'?'♖':'♜'}, {code:'b',name:'Слон',glyph:color === 'white'?'♗':'♝'}, {code:'n',name:'Кінь',glyph:color === 'white'?'♘':'♞'}];
    openModal('Перетворення пішака', 'ОБЕРИ ФІГУРУ', '<p style="padding:0 25px;color:#69766c;font-size:12px">На яку фігуру перетворити пішака?</p><div class="promotion-options">' + options.map(o => `<button class="promotion-choice" data-promotion="${o.code}"><span>${o.glyph}</span><small>${o.name}</small></button>`).join('') + '</div>', [{label:'Скасувати', onClick: closeModal}]);
    document.querySelectorAll('[data-promotion]').forEach(btn => btn.addEventListener('click', () => {
      const code = btn.dataset.promotion;
      const move = candidates.find(uci => uci.endsWith(code));
      const callback = promotionResolve; promotionResolve = null;
      closeModal(); callback?.(move || null);
    }));
  });
}

function resetClock(seconds) {
  clockInitial = seconds;
  clockValues = [seconds, seconds];
  clockIncrement = seconds === 900 ? 10 : 0;
  clockRunning = false;
  clockActiveSide = null;
  clockDeadline = 0;
  clockTimeoutPending = false;
  renderClocks();
}
function formatClock(value) {
  const sec = Math.max(0, Math.ceil(value));
  return `${Math.floor(sec/60)}:${String(sec%60).padStart(2,'0')}`;
}
function renderClocks() {
  const enabled = !isBotMode() && Number($('#clock-select').value) > 0;
  const control = $('#clock-control-field');
  if (control) control.hidden = isBotMode();
  $('#white-clock').hidden = !enabled;
  $('#black-clock').hidden = !enabled;
  const whiteTime = enabled ? clockRemaining('white') : 0;
  const blackTime = enabled ? clockRemaining('black') : 0;
  $('#white-clock').textContent = enabled ? formatClock(whiteTime) : '—:—';
  $('#black-clock').textContent = enabled ? formatClock(blackTime) : '—:—';
  $('#white-clock').classList.toggle('active-clock', enabled && clockRunning && clockActiveSide === 'white' && !game?.finished);
  $('#black-clock').classList.toggle('active-clock', enabled && clockRunning && clockActiveSide === 'black' && !game?.finished);
}
function startClockInterval() {
  if (clockInterval) clearInterval(clockInterval);
  clockInterval = setInterval(async () => {
    if (!clockRunning || !game || game.finished || clockInitial <= 0 || isBotMode() || !clockActiveSide) {
      renderClocks();
      return;
    }
    const now = Date.now();
    const side = clockActiveSide;
    const remaining = clockRemaining(side, now);
    const index = clockIndex(side);
    renderClocks();
    if (remaining <= 0 && !clockTimeoutPending) {
      clockValues[index] = 0;
      clockRunning = false;
      clockActiveSide = null;
      clockDeadline = 0;
      clockTimeoutPending = true;
      renderClocks();
      try {
        game = await api('/api/timeout', {});
        renderState();
        toast('Час вичерпано.');
      } catch (error) {
        toast(error.message, true);
      } finally {
        clockTimeoutPending = false;
      }
    }
  }, 100);
}

function downloadFile(filename, content, type) {
  const blob = new Blob([content], {type});
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a'); a.href = url; a.download = filename; a.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}
function saveGame() {
  const payload = {format:'local-chess-save', version:1, initial_fen:game.initial_fen || game.fen, moves:game.history.map(h=>h.uci), current_fen:game.fen, mode:game.mode, opponent:game.opponent, saved_at:new Date().toLocaleString('uk-UA')};
  // Recover the original FEN by replaying is not possible from current FEN; the server supplies the authoritative payload below.
  api('/api/state').then(() => api('/api/save-payload')).then(data => downloadFile('shakhova-partiya.json', JSON.stringify(data,null,2), 'application/json')).catch(() => {
    downloadFile('shakhova-partiya.json', JSON.stringify(payload,null,2), 'application/json');
  });
}

async function renderProfileDetails(loadStats = true) {
  if (!game?.profile) return;
  const p = game.profile;
  setFlaggedName($('#profile-view-name'), p.name, p.country);
  setFlaggedName($('#profile-view-name-copy'), p.name, p.country);
  $('#profile-view-elo').textContent = `${p.elo || 150} Elo`;
  const selectedCountryName = countryName(p.country) || 'Країну не вказано';
  $('#profile-view-country').innerHTML = `${countryFlag(p.country) ? `<span class="country-flag">${countryFlag(p.country)}</span>` : ''}${esc(selectedCountryName)}`;
  $('#profile-view-description').textContent = p.description || 'Опис профілю ще не додано.';
  renderMedia($('#profile-view-avatar'), p.avatar_media, p.avatar || '♟');
  const banner = $('#profile-view-banner');
  banner.style.backgroundImage = p.banner_media
    ? `linear-gradient(90deg,rgba(20,34,27,.72),rgba(20,34,27,.2)),url("${p.banner_media}")`
    : '';
  banner.classList.toggle('has-banner', !!p.banner_media);
  $('#profile-view-theme').textContent = THEMES.find(([id])=>id===(p.theme||'classic'))?.[1] || 'Класична';
  if (!loadStats) return;
  try {
    const stats = await api('/api/stats');
    $('#profile-view-games').textContent = stats.games ?? p.games ?? 0;
    $('#profile-view-wins').textContent = stats.wins ?? p.wins ?? 0;
    $('#profile-view-winrate').textContent = `${stats.win_rate ?? 0}%`;
    $('#profile-view-chart-current').textContent = stats.elo ?? p.elo ?? 150;
    renderEloChartInto($('#profile-view-elo-chart'), stats.elo_history || []);
  } catch (error) { toast(error.message, true); }
}
function renderEloChartInto(node, history) {
  if (!node) return;
  if (!history.length) { node.innerHTML = '<div class="no-data">Історія рейтингу з’явиться після першої завершеної партії.</div>'; return; }
  const values = history.map(x=>Number(x[1]));
  const min = Math.min(...values)-20, max = Math.max(...values)+20, range = Math.max(1,max-min);
  const width=620,height=150,pad=17;
  const points=values.map((v,i)=>`${pad+(values.length===1?0:i*(width-2*pad)/(values.length-1))},${height-pad-((v-min)/range)*(height-2*pad)}`);
  node.innerHTML=`<svg viewBox="0 0 ${width} ${height}" preserveAspectRatio="none"><polyline class="chart-line" points="${points.join(' ')}"/><circle class="chart-dot" cx="${points[points.length-1].split(',')[0]}" cy="${points[points.length-1].split(',')[1]}" r="5"/></svg>`;
}

function openProfile() {
  const p = game.profile;
  let avatarMedia = p.avatar_media || '';
  let bannerMedia = p.banner_media || '';
  const countryLocale = p.language === 'en' ? 'en' : 'uk';
  const countryDisplay = typeof Intl !== 'undefined' && Intl.DisplayNames ? new Intl.DisplayNames([countryLocale], {type:'region'}) : null;
  const countryOptions = COUNTRIES.map(([code,name]) => {
    const label = code === 'ZZ' ? (countryLocale === 'en' ? 'Other' : 'Інша країна') : (countryDisplay?.of(code) || name);
    return `<option value="${code}" ${p.country===code?'selected':''}>${esc(label)}</option>`;
  }).join('') +
    (p.country && p.country !== 'RU' && !COUNTRY_NAMES[p.country] ? `<option value="${esc(p.country)}" selected>${esc(countryName(p.country))}</option>` : '');
  openModal('Профіль гравця', 'ОСОБИСТІ ДАНІ', `
    <div class="profile-form-top">
      <div class="profile-banner-preview" id="profile-banner-preview"><span>БАНЕР ПРОФІЛЮ</span></div>
      <div class="profile-avatar-line"><span class="profile-avatar-preview" id="profile-avatar-preview">${esc(p.avatar || '♟')}</span><div><b>${esc(p.name)}</b><small>${esc([countryName(p.country), p.description || 'Аватар відображається біля імені та в профілі.'].filter(Boolean).join(' · '))}</small></div></div>
    </div>
    <div class="modal-form">
      <div class="form-row"><label for="profile-name">ІМ’Я</label><input id="profile-name" maxlength="32" value="${esc(p.name)}"></div>
      <div class="form-row"><label for="profile-avatar">СИМВОЛ АВАТАРА, ЯКЩО НЕ ЗАВАНТАЖЕНО МЕДІА</label><input id="profile-avatar" maxlength="8" value="${esc(p.avatar)}"></div>
      <div class="form-row"><label for="profile-avatar-file">АВАТАР — ЗОБРАЖЕННЯ, GIF АБО ВІДЕО</label><div class="media-field-actions"><input id="profile-avatar-file" type="file" accept="image/png,image/jpeg,image/webp,image/gif,video/mp4,video/webm"><button class="media-clear" type="button" id="clear-avatar-media">Прибрати медіа</button></div><span class="form-help">PNG, JPG, WebP, GIF, MP4 або WebM · до 4 МБ.</span></div>
      <div class="form-row"><label for="profile-banner-file">БАНЕР ПРОФІЛЮ</label><div class="media-field-actions"><input id="profile-banner-file" type="file" accept="image/png,image/jpeg,image/webp,image/gif"><button class="media-clear" type="button" id="clear-banner-media">Прибрати банер</button></div><span class="form-help">PNG, JPG, WebP або GIF · до 4 МБ.</span></div>
      <div class="form-row"><label for="profile-description">ОПИС ПРОФІЛЮ</label><textarea id="profile-description" rows="3" maxlength="280" placeholder="Кілька слів про себе, шахи або улюблений дебют…">${esc(p.description || '')}</textarea><span class="form-help">До 280 символів.</span></div>
      <div class="form-row"><label for="profile-country">КРАЇНА</label><select id="profile-country"><option value="">Не вказано</option>${countryOptions}</select></div>
      <div class="form-row"><label>ПОТОЧНИЙ РЕЙТИНГ</label><div style="font:28px Georgia,serif;color:var(--green)">${p.elo} Elo</div><span class="form-help">Новий профіль починає з 150 Elo. Після рейтингових партій зміна рахується з K = 32.</span></div>
      <div class="profile-meta">${p.games || 0} партій · ${countryName(p.country) || 'Країну не вказано'} · ${esc(THEMES.find(([id])=>id===(p.theme||'classic'))?.[1] || 'Класична тема')}</div>
      <div class="profile-transfer"><button class="secondary-button" id="profile-export">Експортувати профіль</button><button class="secondary-button" id="profile-import">Імпортувати профіль</button><input id="profile-import-file" type="file" accept=".json,application/json" hidden><small>Резервна копія містить рейтинг, історію, опис, країну, медіа, тему, статистику та власних суперників. Імпорт замінює поточні дані профілю.</small></div>
      <section class="chesscom-import">
        <div class="section-label">ПУБЛІЧНИЙ ПРОФІЛЬ CHESS.COM</div>
        <p>Встав посилання на сторінку гравця або його нік. Пароль не потрібен.</p>
        <div class="chesscom-search-row"><input id="chesscom-profile-input" type="text" placeholder="https://www.chess.com/member/username" autocomplete="off"><button class="secondary-button" id="chesscom-search">Знайти</button></div>
        <div id="chesscom-preview" class="chesscom-preview" hidden></div>
        <small class="form-help">Імпортуються нік, аватар, країна та обраний рейтинг. Опис і банер залишаються без змін. Дані беруться з відкритого PubAPI; цей проєкт не пов’язаний із Chess.com.</small>
      </section>
    </div>`, [
      {label:'Скасувати', onClick:closeModal},
      {label:'Зберегти зміни', primary:true, onClick:async()=>{
        try {
          const data=await api('/api/profile',{
            name:$('#profile-name').value, avatar:$('#profile-avatar').value,
            avatar_media:avatarMedia, banner_media:bannerMedia,
            description:$('#profile-description').value, country:$('#profile-country').value
          });
          game.profile=data; closeModal(); renderState(); if(activeView==='profile') renderProfileDetails(true); toast('Профіль збережено на цьому пристрої.');
        } catch(e) { toast(e.message,true); }
      }}
    ]);
  renderMedia($('#profile-avatar-preview'), avatarMedia, p.avatar);
  renderBannerPreview($('#profile-banner-preview'), bannerMedia);
  $('#profile-avatar-file').addEventListener('change',async event=>{
    const file=event.target.files?.[0]; if(!file)return;
    try { avatarMedia=await fileToDataUrl(file); renderMedia($('#profile-avatar-preview'),avatarMedia,p.avatar); }
    catch(error) { event.target.value=''; toast(error.message,true); }
  });
  $('#profile-banner-file').addEventListener('change',async event=>{
    const file=event.target.files?.[0]; if(!file)return;
    if(!['image/png','image/jpeg','image/webp','image/gif'].includes(file.type)) { event.target.value=''; toast('Для банера обери зображення або GIF.',true); return; }
    try { bannerMedia=await fileToDataUrl(file); renderBannerPreview($('#profile-banner-preview'),bannerMedia); }
    catch(error) { event.target.value=''; toast(error.message,true); }
  });
  $('#clear-avatar-media').addEventListener('click',()=>{
    avatarMedia=''; $('#profile-avatar-file').value=''; renderMedia($('#profile-avatar-preview'),'',$('#profile-avatar').value || p.avatar);
  });
  $('#clear-banner-media').addEventListener('click',()=>{
    bannerMedia=''; $('#profile-banner-file').value=''; renderBannerPreview($('#profile-banner-preview'),'');
  });
  $('#profile-avatar').addEventListener('input',()=>{ if(!avatarMedia) renderMedia($('#profile-avatar-preview'),'',$('#profile-avatar').value || '♟'); });
  $('#profile-export').addEventListener('click', async()=>{
    try { const payload=await api('/api/profile-export'); downloadFile('shakhovyi-profil.json',JSON.stringify(payload,null,2),'application/json'); toast('Резервну копію профілю створено.'); }
    catch(error) { toast(error.message,true); }
  });
  $('#profile-import').addEventListener('click',()=>$('#profile-import-file').click());
  $('#profile-import-file').addEventListener('change',async event=>{
    const file=event.target.files?.[0]; if(!file)return;
    try {
      const payload=JSON.parse(await file.text());
      game=await api('/api/profile-import',payload);
      game.profile=await api('/api/profile');
      closeModal(); renderState();
      if(activeView==='stats') showStats();
      if(activeView==='profile') renderProfileDetails(true);
      toast('Профіль, рейтинг та статистику відновлено.');
    } catch(error) { toast(error.message || 'Не вдалося прочитати файл профілю.',true); }
    finally { event.target.value=''; }
  });

  $('#chesscom-search').addEventListener('click', async () => {
    const button = $('#chesscom-search');
    const value = $('#chesscom-profile-input').value.trim();
    if (!value) { toast('Встав посилання або нік Chess.com.', true); return; }
    button.disabled = true; button.textContent = 'Пошук…';
    try {
      chesscomPreview = await api('/api/chesscom-preview', {profile:value});
      const ratings = Object.entries(chesscomPreview.ratings || {});
      if (!ratings.length) throw new Error('Для цього профілю Chess.com не опублікував рейтингів.');
      const choices = ratings.map(([key, rating]) => `<option value="${esc(key)}">${({rapid:'Rapid',blitz:'Blitz',bullet:'Bullet',daily:'Daily',fide:'FIDE'})[key] || esc(key)} · ${rating} Elo</option>`).join('');
      const preview = $('#chesscom-preview');
      preview.hidden = false;
      preview.innerHTML = `<div class="chesscom-preview-head">${chesscomPreview.avatar_url ? `<img src="${esc(chesscomPreview.avatar_url)}" alt="">` : '<span class="chesscom-preview-avatar">♟</span>'}<div><b>${esc(chesscomPreview.username)}</b><small>${chesscomPreview.country ? esc(countryName(chesscomPreview.country) || 'Chess.com') : 'Chess.com'}</small></div><a href="${esc(chesscomPreview.profile_url)}" target="_blank" rel="noopener">Профіль ↗</a></div><div class="chesscom-rating-row"><label for="chesscom-rating-type">Рейтинг для імпорту</label><select id="chesscom-rating-type">${choices}</select></div><button type="button" class="primary-button" id="chesscom-apply">Імпортувати в профіль</button>`;
      $('#chesscom-apply').addEventListener('click', async () => {
        const applyButton = $('#chesscom-apply');
        applyButton.disabled = true; applyButton.textContent = 'Завантаження…';
        try {
          const imported = await api('/api/chesscom-import', {username:chesscomPreview.username, rating_type:$('#chesscom-rating-type').value});
          game.profile = imported.profile;
          game = await api('/api/state');
          game.profile = await api('/api/profile');
          closeModal(); renderState(); if (activeView === 'profile') renderProfileDetails(true);
          const label = ({rapid:'Rapid',blitz:'Blitz',bullet:'Bullet',daily:'Daily',fide:'FIDE'})[imported.rating_type] || imported.rating_type;
          toast(`Імпортовано ${game.profile.name}: ${imported.rating} Elo (${label}).`);
        } catch (error) { toast(error.message, true); applyButton.disabled = false; applyButton.textContent = 'Імпортувати в профіль'; }
      });
    } catch (error) { toast(error.message, true); $('#chesscom-preview').hidden = true; }
    finally { button.disabled = false; button.textContent = 'Знайти'; }
  });
}

function openOpponentEditor() {
  const cfg = game.opponent_config || {};
  openModal('Налаштування суперника', 'НАЛАШТУВАННЯ СУПЕРНИКА', `<div class="modal-form">
    <div class="form-row"><label for="ai-name">ІМ’Я СУПЕРНИКА</label><input id="ai-name" maxlength="32" placeholder="Наприклад, Тактик" value=""></div>
    <div class="form-row"><label for="ai-avatar">АВАТАР</label><input id="ai-avatar" maxlength="8" value="♟"></div>
    <div class="form-row"><label for="ai-style">СТИЛЬ ГРИ</label><select id="ai-style"><option value="balanced">Збалансований</option><option value="aggressive">Атакувальний</option><option value="defensive">Захисний</option></select></div>
    <div class="form-row"><label for="ai-depth">ГЛИБИНА ПОШУКУ: <b id="depth-value">${cfg.depth || 2}</b></label><input id="ai-depth" type="range" min="1" max="6" value="${Math.max(1,Math.min(6,cfg.depth||2))}"></div>
    <div class="form-row"><label for="ai-random">ВИПАДКОВІСТЬ: <b id="random-value">${cfg.randomness || 0}</b></label><input id="ai-random" type="range" min="0" max="100" value="${cfg.randomness || 0}"></div>
    <div class="form-row"><label for="ai-rating">ОРІЄНТОВНИЙ РЕЙТИНГ</label><input id="ai-rating" type="number" min="100" max="3000" value="${cfg.rating || 1200}"></div>
    <div class="form-row"><label><input id="ai-sacrifice" type="checkbox"> Іноді віддавати фігуру за атаку</label></div>
    <p class="form-help">Введення імені ZERO відкриває прихованого суперника. Він використовує Stockfish на глибині 20, якщо виконуваний файл додано до папки engines.</p>
  </div>`, [
    {label:'Скасувати',onClick:closeModal},
    {label:'Зберегти суперника',primary:true,onClick:async()=>{try{
      const result=await api('/api/opponent/save',{name:$('#ai-name').value,avatar:$('#ai-avatar').value,style:$('#ai-style').value,depth:Number($('#ai-depth').value),randomness:Number($('#ai-random').value),rating:Number($('#ai-rating').value),sacrifice:$('#ai-sacrifice').checked});
      game=result.state || await api('/api/state'); closeModal(); renderState(); toast(result.message || 'Суперника збережено.');
    }catch(e){toast(e.message,true);}}}
  ]);
  $('#ai-style').value = cfg.style || 'balanced';
  $('#ai-depth').addEventListener('input',e=>$('#depth-value').textContent=e.target.value);
  $('#ai-random').addEventListener('input',e=>$('#random-value').textContent=e.target.value);
  $('#ai-sacrifice').checked = !!cfg.sacrifice;
}

function showFen() {
  openModal('Поточна позиція', 'FEN · NOTATION', `<div class="modal-form"><div class="form-row"><label for="fen-value">ПОЛЯ FEN</label><textarea id="fen-value" rows="3" spellcheck="false">${esc(game.fen)}</textarea><span class="form-help">Можна скопіювати позицію або завантажити інший коректний FEN.</span></div></div>`, [
    {label:'Копіювати',onClick:async()=>{try{await navigator.clipboard.writeText($('#fen-value').value);toast('FEN скопійовано.');}catch{ $('#fen-value').select(); document.execCommand('copy'); toast('FEN скопійовано.');}}},
    {label:'Завантажити позицію',primary:true,onClick:async()=>{try{game=await api('/api/fen',{fen:$('#fen-value').value.trim()});closeModal();afterPositionChange();toast('Позицію завантажено.');}catch(e){toast(e.message,true);}}}
  ]);
}

async function showStats() {
  try {
    const s = await api('/api/stats');
    const tiles = [
      ['Рейтинг',s.elo,'Elo'],['Партії',s.games,'зіграно'],['Перемоги',s.wins,`${s.win_rate}% від партій`],
      ['Поразки',s.losses,''],['Нічиї',s.draws,`${s.avg_plies} півходу в середньому`]
    ];
    $('#stats-summary').innerHTML = tiles.map(([label,value,detail])=>`<div class="stat-tile"><span>${label}</span><b>${value}</b><small>${detail}</small></div>`).join('');
    $('#chart-current').textContent = s.elo;
    renderEloChart(s.elo_history || []);
    $('#opening-list').innerHTML = (s.openings || []).length ? s.openings.map(([opening,count])=>`<div class="opening-row"><span>${esc(opening)}</span><b>${count}</b></div>`).join('') : '<div class="no-data">Дебюти з’являться після завершення першої рейтингової партії.</div>';
  } catch (error) { toast(error.message,true); }
}
function renderEloChart(history) {
  const node = $('#elo-chart');
  if (!history.length) { node.innerHTML='<div class="no-data">Поки немає записів рейтингу. Після першої завершеної партії тут з’явиться історія Elo.</div>'; return; }
  const values = history.map(x=>Number(x[1]));
  const min = Math.min(...values)-20, max = Math.max(...values)+20;
  const range = Math.max(1,max-min);
  const width=620,height=190,pad=17;
  const points=values.map((v,i)=>`${pad+(values.length===1?0:i*(width-2*pad)/(values.length-1))},${height-pad-((v-min)/range)*(height-2*pad)}`);
  const last=points[points.length-1].split(',');
  const yLabels=[min+(max-min)*.25,min+(max-min)*.5,min+(max-min)*.75];
  const grid=yLabels.map(v=>{const y=height-pad-((v-min)/range)*(height-2*pad);return `<line class="chart-grid" x1="${pad}" x2="${width-pad}" y1="${y}" y2="${y}"/><text class="chart-label" x="${pad}" y="${y-4}">${Math.round(v)}</text>`}).join('');
  node.innerHTML=`<svg viewBox="0 0 ${width} ${height}" preserveAspectRatio="none">${grid}<polyline class="chart-line" points="${points.join(' ')}"/><circle class="chart-dot" cx="${last[0]}" cy="${last[1]}" r="5"/></svg>`;
}

let libraryTab = 'articles';
let selectedBookId = window.CHESS_LIBRARY?.books?.[0]?.id || null;
let puzzlePage = 0;
const PUZZLES_PER_PAGE = 8;

function renderMiniBoard(fen) {
  const placement = String(fen || '').split(' ')[0];
  const ranks = placement.split('/');
  const glyphs = {K:'♔',Q:'♕',R:'♖',B:'♗',N:'♘',P:'♙',k:'♚',q:'♛',r:'♜',b:'♝',n:'♞',p:'♟'};
  const cells = [];
  ranks.forEach((rank, row) => {
    let col = 0;
    for (const token of rank) {
      if (/^[1-8]$/.test(token)) {
        const empty = Number(token);
        for (let i = 0; i < empty; i++, col++) cells.push({row, col, piece:'.'});
      } else {
        cells.push({row, col, piece:token}); col++;
      }
    }
  });
  return `<div class="study-board" aria-label="Схематична шахова позиція">${cells.map(cell => {
    const light = (cell.row + cell.col) % 2 === 0;
    const piece = cell.piece === '.' ? '' : glyphs[cell.piece] || '';
    const white = cell.piece !== '.' && cell.piece === cell.piece.toUpperCase();
    return `<span class="study-square ${light?'light':'dark'} ${white?'white-piece':''}">${piece}</span>`;
  }).join('')}</div>`;
}

function trainerIsEnglish() { return (game?.profile?.language || 'uk') === 'en'; }
function trainerText(item, key) {
  const en = trainerIsEnglish();
  return item?.[en ? `${key}_en` : key] || item?.[key] || '';
}
async function loadTrainer(level = null) {
  if (trainerLoading) return;
  trainerLoading = true;
  try {
    const path = level === null ? '/api/trainer' : `/api/trainer?level=${encodeURIComponent(level)}`;
    trainerState = await api(path);
    trainerSelectedSquare = null;
    trainerHintVisible = false;
    if (level !== null) trainerFeedback = null;
    renderTrainer();
  } catch (error) {
    toast(error.message, true);
  } finally {
    trainerLoading = false;
  }
}
function renderTrainerBoard() {
  const lesson = trainerState?.lesson;
  if (!lesson) return '';
  const legal = lesson.legal_moves || [];
  const targets = trainerSelectedSquare === null ? [] : legal
    .filter(move => parseSquare(move.slice(0,2)) === trainerSelectedSquare)
    .map(move => parseSquare(move.slice(2,4)));
  const cells = [];
  for (let row = 0; row < 8; row++) {
    for (let col = 0; col < 8; col++) {
      const sq = (7 - row) * 8 + col;
      const piece = lesson.pieces[sq];
      const light = ((sq % 8) + Math.floor(sq / 8)) % 2 === 0;
      const classes = ['trainer-square', light ? 'light' : 'dark'];
      if (sq === trainerSelectedSquare) classes.push('selected');
      if (targets.includes(sq)) classes.push(piece === '.' ? 'legal' : 'capture');
      const glyph = piece === '.' ? '' : PIECES[piece]?.[0] || '';
      const color = piece !== '.' && piece === piece.toUpperCase() ? 'white' : 'black';
      cells.push(`<button type="button" class="${classes.join(' ')}" data-trainer-square="${sq}" aria-label="${squareName(sq)}${glyph ? `, ${PIECES[piece][1]}` : ''}"><span class="trainer-piece ${color}">${glyph}</span>${targets.includes(sq) && piece === '.' ? '<i></i>' : ''}</button>`);
    }
  }
  return `<div class="trainer-board" role="grid" aria-label="${trainerIsEnglish() ? 'Training chess position' : 'Навчальна шахова позиція'}">${cells.join('')}</div>`;
}
function renderTrainer() {
  if (!trainerState) return;
  const {progress, lessons, lesson, course_complete: courseComplete} = trainerState;
  const isEn = trainerIsEnglish();
  const completed = Number(progress?.completed || 0);
  const percent = Math.round(completed / lessons.length * 100);
  const index = Number(lesson.index);
  const title = trainerText(lesson, 'title');
  const topic = trainerText(lesson, 'topic');
  const intro = trainerText(lesson, 'intro');
  const prompt = trainerText(lesson, 'prompt');
  const hint = trainerText(lesson, 'hint');
  const feedbackText = trainerFeedback
    ? (isEn ? trainerFeedback.message_en : trainerFeedback.message)
    : (Number(lesson.mistakes || 0) >= 2
      ? (isEn ? 'We will slow down and look at the squares that control the target.' : 'Трохи сповільнимось і перевіримо, які поля контролює кожна фігура.')
      : (isEn ? 'I am Beho. We will work through one position at a time. The next lesson opens after a correct move.' : 'Я Біхо. Розберімо позиції по черзі. Наступний урок відкриється після правильного ходу.'));
  const stepStatus = (i) => i < completed ? (isEn ? 'Completed' : 'Пройдено') : i === completed ? (isEn ? 'Available' : 'Доступно') : (isEn ? 'Locked' : 'Закрито');

  const indexNode = $('#library-index');
  const storedName = game?.profile?.name;
  const playerName = esc(!storedName || storedName === 'Гравець' ? (isEn ? 'Player' : 'Гравець') : storedName);
  const playerElo = Number(game?.profile?.elo || 150);
  indexNode.innerHTML = `
    <div class="trainer-index-coach"><img src="/assets/beho.png" alt="Beho"><div><b>${isEn ? 'Beho · coach' : 'Біхо · тренер'}</b><small>${isEn ? `For ${playerName} · ${playerElo} Elo` : `Для ${playerName} · ${playerElo} Elo`}</small><small>${isEn ? `${completed} of ${lessons.length} lessons passed` : `${completed} з ${lessons.length} уроків пройдено`}</small></div></div>
    <div class="trainer-index-meter"><span style="width:${percent}%"></span></div>
    <div class="library-index-heading">${isEn ? 'YOUR COURSE' : 'ТВОЯ ПРОГРАМА'}</div>
    <div class="trainer-course-list">${lessons.map((item, i) => {
      const locked = i > completed;
      const active = i === index;
      return `<button type="button" class="trainer-course-step ${active ? 'active' : ''} ${i < completed ? 'done' : ''}" data-trainer-level="${i}" ${locked ? 'disabled' : ''} ${active ? 'aria-current="step"' : ''}>
        <span class="trainer-step-number">${String(item.number).padStart(2,'0')}</span>
        <span class="trainer-step-copy"><b>${esc(isEn ? item.title_en : item.title)}</b><small>${esc(isEn ? item.topic_en : item.topic)}</small></span>
        <span class="trainer-step-status">${i < completed ? '✓' : locked ? '—' : '·'}</span>
      </button>`;
    }).join('')}</div>`;

  indexNode.querySelectorAll('[data-trainer-level]').forEach(button => {
    button.addEventListener('click', () => loadTrainer(Number(button.dataset.trainerLevel)));
  });

  const successNumber = trainerFeedback?.correct ? trainerFeedback.lessonNumber : null;
  const feedbackClass = trainerFeedback ? (trainerFeedback.correct ? 'success' : 'mistake') : '';
  const courseBanner = courseComplete
    ? `<div class="trainer-course-complete"><b>${isEn ? 'Course completed' : 'Програму завершено'}</b><span>${isEn ? `All ${lessons.length} lessons are complete. You can revisit any position from the list.` : `Усі ${lessons.length} уроків пройдено. Можеш повернутися до будь-якої позиції зі списку.`}</span></div>`
    : '';
  const progressCaption = isEn ? `LESSON ${String(lesson.number).padStart(2,'0')} / ${lessons.length}` : `УРОК ${String(lesson.number).padStart(2,'0')} / ${lessons.length}`;
  const difficultyCaption = isEn ? `Difficulty ${lesson.difficulty} of ${lessons.length}` : `Складність ${lesson.difficulty} з ${lessons.length}`;
  const coachLabel = isEn ? 'BEHO · YOUR COACH' : 'БІХО · ТВІЙ ТРЕНЕР';

  const trainerFocus = document.activeElement?.dataset?.trainerSquare ?? null;
  $('#library-main').innerHTML = `${courseBanner}
    <div class="trainer-main">
      <div class="trainer-lesson-meta"><span>${progressCaption}</span><span>${difficultyCaption}</span></div>
      <div class="trainer-progress-track"><span style="width:${percent}%"></span></div>
      <div class="trainer-title-row"><div><span class="section-label">${esc(topic)}</span><h2>${esc(title)}</h2></div><span class="trainer-level-tag">${String(lesson.difficulty).padStart(2,'0')}</span></div>
      <p class="trainer-intro">${esc(intro)}</p>
      <div class="trainer-coach-note ${feedbackClass}">
        <img src="/assets/beho.png" alt="${isEn ? 'Beho, chess coach' : 'Біхо, шаховий тренер'}">
        <div><span>${coachLabel}</span><p>${esc(feedbackText)}</p>${successNumber ? `<small>${isEn ? `Lesson ${successNumber} completed · next lesson unlocked` : `Урок ${successNumber} пройдено · наступний відкрито`}</small>` : ''}</div>
      </div>
      <section class="trainer-task">
        <div class="trainer-task-copy"><span class="section-label">${isEn ? 'YOUR MOVE' : 'ТВОЄ ЗАВДАННЯ'}</span><p>${esc(prompt)}</p></div>
        ${renderTrainerBoard()}
        <div class="trainer-board-controls"><button type="button" class="text-action" id="trainer-hint">${trainerHintVisible ? (isEn ? 'Hide hint' : 'Сховати підказку') : (isEn ? 'Show hint' : 'Показати підказку')}</button><span>${isEn ? 'Select a piece, then its destination square.' : 'Обери фігуру, потім поле для ходу.'}</span></div>
      </section>
      ${trainerHintVisible ? `<div class="trainer-hint-box"><span class="section-label">${isEn ? 'BEHO’S HINT' : 'ПІДКАЗКА БІХО'}</span><p>${esc(hint)}</p></div>` : ''}
      ${trainerFeedback ? `<div class="trainer-result ${trainerFeedback.correct ? 'correct' : 'incorrect'}" role="status">${esc(feedbackText)}</div>` : ''}
    </div>`;
  if (trainerFocus !== null) $('#library-main').querySelector(`[data-trainer-square="${trainerFocus}"]`)?.focus();
  $('#library-main').querySelectorAll('[data-trainer-square]').forEach(button => button.addEventListener('click', onTrainerSquareClick));
  $('#trainer-hint')?.addEventListener('click', () => { trainerHintVisible = !trainerHintVisible; renderTrainer(); });
}
async function onTrainerSquareClick(event) {
  if (trainerBusy || !trainerState?.lesson) return;
  const squareButton = event.target.closest('[data-trainer-square]');
  if (!squareButton) return;
  const square = Number(squareButton.dataset.trainerSquare);
  const lesson = trainerState.lesson;
  const piece = lesson.pieces[square];
  if (trainerSelectedSquare !== null) {
    const candidates = (lesson.legal_moves || []).filter(move =>
      parseSquare(move.slice(0,2)) === trainerSelectedSquare && parseSquare(move.slice(2,4)) === square
    );
    if (candidates.length) {
      const move = candidates.find(value => value.endsWith('q')) || candidates[0];
      trainerSelectedSquare = null;
      await submitTrainerMove(move);
      return;
    }
  }
  if (piece !== '.' && piece === piece.toUpperCase()) trainerSelectedSquare = square;
  else trainerSelectedSquare = null;
  renderTrainer();
}
async function submitTrainerMove(uci) {
  if (trainerBusy || !trainerState?.lesson) return;
  trainerBusy = true;
  const previousNumber = trainerState.lesson.number;
  try {
    const result = await api('/api/trainer/answer', {level:trainerState.lesson.index, uci});
    trainerState = result;
    trainerFeedback = {correct:result.correct, message:result.message, message_en:result.message_en, lessonNumber:previousNumber};
    trainerHintVisible = !result.correct;
    trainerSelectedSquare = null;
    renderTrainer();
  } catch (error) {
    toast(error.message, true);
  } finally {
    trainerBusy = false;
  }
}

function setLibraryTab(tab) {
  libraryTab = tab;
  puzzlePage = 0;
  if (tab === 'trainer') { trainerState = null; trainerFeedback = null; trainerSelectedSquare = null; }
  document.querySelectorAll('.library-tab').forEach(button => {
    button.classList.toggle('active', button.dataset.libraryTab === tab);
  });
  renderLibrary();
}

const tr = value => window.APP_I18N?.t(value) ?? value;

function renderLibrary() {
  const library = window.CHESS_LIBRARY;
  if (!library) return;
  if (libraryTab === 'articles' || libraryTab === 'famous') { window.CLUB_LIBRARY.render(libraryTab); return; }
  if (libraryTab === 'shelf') { window.CLUB_READING.render(); return; }
  const query = ($('#library-search')?.value || '').trim().toLocaleLowerCase('uk-UA');
  const index = $('#library-index');
  const main = $('#library-main');
  const searchBox = document.querySelector('.library-search');
  if (!index || !main) return;
  if (searchBox) { searchBox.hidden = libraryTab === 'trainer'; searchBox.style.display = libraryTab === 'trainer' ? 'none' : ''; }
  if (libraryTab === 'trainer') {
    if (!trainerState) loadTrainer(); else renderTrainer();
    return;
  }

  if (libraryTab === 'books') {
    const items = library.books.filter(item => !query ||
      [item.title, item.author, item.book, item.section, item.note].map(tr).join(' ').toLocaleLowerCase('uk-UA').includes(query));
    if (!items.some(item => item.id === selectedBookId)) selectedBookId = items[0]?.id || null;
    index.innerHTML = `<div class="library-index-heading">КЛАСИЧНІ ПІДРУЧНИКИ</div>${items.map((item,i)=>
      `<button class="library-index-item ${item.id===selectedBookId?'active':''}" data-book-id="${esc(item.id)}"><span>${String(i+1).padStart(2,'0')}</span><b>${esc(item.title)}</b><small>${esc(item.author)} · ${item.year}</small></button>`
    ).join('') || '<p class="library-empty">За цим запитом нічого не знайдено.</p>'}`;
    const item = items.find(x => x.id === selectedBookId);
    if (!item) { main.innerHTML = '<p class="library-empty">Оберіть книжкову нотатку в змісті.</p>'; return; }
    const linkedPosition = item.id === 'capablanca-opening' ? library.positions[0] :
      item.id === 'lasker-center' ? library.positions[1] : null;
    main.innerHTML = `
      <div class="reading-meta"><span>${esc(item.book)}</span><span>${esc(item.year)}</span><span>${esc(item.section)}</span></div>
      <h2 class="reading-title">${esc(item.title)}</h2>
      <p class="reading-byline">${esc(item.author)} · ${esc(item.book)}</p>
      <div class="reading-excerpt"><span class="section-label">СЕНС РОЗДІЛУ</span><p>${esc(item.note)}</p></div>
      <div class="reading-takeaway"><span class="section-label">ЩО ЗАПАМ’ЯТАТИ</span><p>${esc(item.takeaway)}</p></div>
      ${linkedPosition ? `<div class="reading-diagram"><div><span class="section-label">ПОВ’ЯЗАНА ПОЗИЦІЯ</span><h3>${esc(linkedPosition.title)}</h3><p>${esc(linkedPosition.line)}</p><button class="secondary-button" data-load-fen="${esc(linkedPosition.fen)}">Завантажити на дошку</button></div>${renderMiniBoard(linkedPosition.fen)}</div>` : ''}
      <div class="source-row"><div><b>${esc(item.sourceLabel)}</b><small>${esc(item.sourceNote)}</small></div><a class="source-link" href="${esc(item.source)}" target="_blank" rel="noopener">Відкрити оригінал ↗</a></div>`;
    index.querySelectorAll('[data-book-id]').forEach(button => button.addEventListener('click', () => {
      selectedBookId = button.dataset.bookId; renderLibrary();
    }));
    main.querySelectorAll('[data-load-fen]').forEach(button => button.addEventListener('click', () => loadStudyPosition(button.dataset.loadFen)));
    return;
  }

  if (libraryTab === 'positions') {
    index.innerHTML = `<div class="library-index-heading">СХЕМИ НА ДОШЦІ</div>${library.positions.map((item,i)=>
      `<button class="library-index-item" data-position-id="${esc(item.id)}"><span>${String(i+1).padStart(2,'0')}</span><b>${esc(item.title)}</b><small>${esc(item.label)}</small></button>`
    ).join('')}`;
    main.innerHTML = `<div class="library-main-heading"><span class="section-label">ПОЗИЦІЇ ДЛЯ РОЗБОРУ</span><h2>Дивись на дошку, а не на відповідь</h2><p>Це навчальні схеми. Можна перенести будь-яку позицію в основну дошку та продовжити аналіз ходами.</p></div>
      <div class="position-grid">${library.positions.filter(item => !query || [item.title, item.label, item.description, item.line].map(tr).join(' ').toLocaleLowerCase('uk-UA').includes(query)).map(item => `
        <article class="position-card" data-card="${esc(item.id)}"><div class="position-card-head"><span>${esc(item.label)}</span><b>${esc(item.title)}</b></div>${renderMiniBoard(item.fen)}<p>${esc(item.description)}</p><div class="position-line">${esc(item.line)}</div><button class="secondary-button" data-load-fen="${esc(item.fen)}">Завантажити позицію</button></article>`).join('') || '<p class="library-empty">За цим запитом позицій немає.</p>'}</div>`;
    main.querySelectorAll('[data-load-fen]').forEach(button => button.addEventListener('click', () => loadStudyPosition(button.dataset.loadFen)));
    index.querySelectorAll('[data-position-id]').forEach(button => button.addEventListener('click', () => {
      const card = main.querySelector(`[data-card="${button.dataset.positionId}"]`);
      card?.scrollIntoView({behavior:'smooth',block:'center'});
      index.querySelectorAll('.library-index-item').forEach(el=>el.classList.toggle('active',el===button));
    }));
    return;
  }

  if (libraryTab === 'puzzles') {
    const items = library.themes.filter(item => !query ||
      [item.title, item.desc].map(tr).join(' ').toLocaleLowerCase('uk-UA').includes(query));
    const pageCount = Math.max(1, Math.ceil(items.length / PUZZLES_PER_PAGE));
    puzzlePage = Math.min(puzzlePage, pageCount - 1);
    const visible = items.slice(puzzlePage * PUZZLES_PER_PAGE, (puzzlePage + 1) * PUZZLES_PER_PAGE);
    index.innerHTML = `<div class="library-index-heading">ТЕМИ ЗАДАЧ</div><div class="index-stat"><b>${library.themes.length}</b><span>добірок із різними мотивами</span></div><a class="index-source" href="https://lichess.org/training/themes" target="_blank" rel="noopener">Усі теми на Lichess ↗</a><p class="index-note">Lichess має великі відкриті набори задач із дебютів, тактики, матів та ендшпілю.</p>`;
    main.innerHTML = `<div class="library-main-heading"><span class="section-label">БАНК ТАКТИЧНИХ ПРИКЛАДІВ</span><h2>Обери мотив і переглядай позиції</h2><p>Кожна картка відкриває добірку вправ за конкретною темою. Лічильники знято 11.12.2026; на сайті вони змінюються.</p></div>
      <div class="theme-grid">${visible.map(item=>`<article class="theme-card"><div class="theme-card-top"><span class="theme-mark">${esc(tr(item.title).slice(0,1))}</span><small>${Number(item.count).toLocaleString('uk-UA')} задач</small></div><h3>${esc(item.title)}</h3><p>${esc(item.desc)}</p><a href="https://lichess.org/training/${encodeURIComponent(item.slug)}" target="_blank" rel="noopener">Переглянути приклади ↗</a></article>`).join('') || '<p class="library-empty">За цим запитом тем не знайдено.</p>'}</div>
      <div class="library-pagination"><span>Сторінка ${puzzlePage+1} з ${pageCount} · ${items.length} тем</span><div><button class="secondary-button" id="puzzles-prev" ${puzzlePage===0?'disabled':''}>← Назад</button><button class="secondary-button" id="puzzles-next" ${puzzlePage>=pageCount-1?'disabled':''}>Далі →</button></div></div>`;
    $('#puzzles-prev')?.addEventListener('click',()=>{puzzlePage=Math.max(0,puzzlePage-1);renderLibrary();});
    $('#puzzles-next')?.addEventListener('click',()=>{puzzlePage=Math.min(pageCount-1,puzzlePage+1);renderLibrary();});
    return;
  }

  const games = library.games.filter(row => !query || row.map(tr).concat(tr(`${row[0]} · ${row[2]}`)).join(' ').toLocaleLowerCase('uk-UA').includes(query));
  index.innerHTML = `<div class="library-index-heading">ПАРТІЇ КАПАБЛАНКИ</div><div class="index-stat"><b>14</b><span>анотованих партій у книжці</span></div><p class="index-note">Список відтворює зміст другої частини Chess Fundamentals.</p><a class="index-source" href="https://www.gutenberg.org/ebooks/33870" target="_blank" rel="noopener">Відкрити книжку ↗</a>`;
  main.innerHTML = `<div class="library-main-heading"><span class="section-label">ПОКАЗОВІ ПАРТІЇ · 1921</span><h2>Партії з Chess Fundamentals</h2><p>Капабланка додав до підручника 14 партій з власної практики. Тут — назви з його змісту та перехід до повного оригінального тексту.</p></div>
    <div class="game-examples">${games.map((row,i)=>`<article class="game-example"><span class="game-example-number">${String(library.games.indexOf(row)+1).padStart(2,'0')}</span><div><small>${esc(row[0])} · ${esc(row[2])}</small><h3>${esc(row[1])}</h3></div><a href="https://www.gutenberg.org/cache/epub/33870/pg33870-images.html" target="_blank" rel="noopener" aria-label="Відкрити книжку">↗</a></article>`).join('') || '<p class="library-empty">За цим запитом партій немає.</p>'}</div>`;
}

function afterPositionChange() {
  selectedSquare = null; selectedTargets = []; bestMove = null;
  resetClock(isBotMode() ? 0 : Number($('#clock-select').value));
  if (clockInitial > 0 && !game.finished) armClock(game.turn);
  renderState();
  maybeAi();
}

async function loadStudyPosition(fen) {
  try {
    game = await api('/api/fen', {fen});
    switchView('game'); afterPositionChange();
    toast('Навчальну позицію завантажено на дошку.');
  } catch (error) { toast(error.message, true); }
}

function renderDebug() {
  let panel=$('#debug-panel');
  if (!debugEnabled) { panel?.remove(); return; }
  if (!panel) {
    panel=document.createElement('section'); panel.id='debug-panel'; panel.className='debug-panel';
    panel.style.cssText='margin-top:14px;padding:13px;border:1px dashed #b7c1b6;background:#f8f7f1;font-size:10px;color:#55635a;line-height:1.6';
    $('#view-game').append(panel);
  }
  const t=game.telemetry||{};
  const score = t.score == null ? 0 : Number(t.score);
  const ratio = Math.max(5, Math.min(95, 50 + score / 20));
  panel.innerHTML=`<div style="display:flex;justify-content:space-between;gap:10px"><b>Налагодження</b><button id="debug-best" class="secondary-button">Показати найкращий хід</button></div><div style="overflow-wrap:anywhere;margin-top:6px">FEN: ${esc(game.fen)}</div><div>Глибина: ${t.depth ?? '—'} · Вузли: ${t.nodes ?? '—'} · Оцінка: ${t.score == null ? '—' : (score/100).toFixed(2)}</div><div style="height:9px;background:#29332e;margin:9px 0;overflow:hidden"><div style="height:100%;width:${ratio}%;background:#e7e4d8"></div></div><div id="debug-best-label">${bestMove ? 'Найкращий хід: '+bestMove : ''}</div>`;
  $('#debug-best').addEventListener('click',async()=>{
    try {const result=await api('/api/best-move',{});bestMove=result.move;game=result.state;renderState();toast(bestMove?'Найкращий хід: '+bestMove:'Немає легальних ходів.');}
    catch(e){toast(e.message,true);}
  });
}

function switchView(view) {
  activeView=view;
  document.querySelectorAll('.view').forEach(el=>el.classList.toggle('active',el.id===`view-${view}`));
  document.querySelectorAll('.nav-item').forEach(el=>el.classList.toggle('active',el.dataset.view===view));
  const labels = {home:'Головна',game:'Партія',learn:'Навчання',stats:'Статистика',settings:'Налаштування',profile:'Профіль'};
  $('#topbar-section').textContent = labels[view] || 'Головна';
  if (view==='stats') showStats();
  if (view==='home') initHomeReveal();
  if (view==='learn') renderLibrary();
  if (view==='settings') renderSettings();
  if (view==='profile') renderProfileDetails(true);
}

async function handleNewGame() {
  try {
    game=await api('/api/new',{mode:$('#mode-select').value,opponent:$('#opponent-select').value});
    selectedSquare=null;selectedTargets=[];bestMove=null;
    const botMode = game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI;
    if (botMode) $('#clock-select').value = '0';
    resetClock(botMode ? 0 : Number($('#clock-select').value));
    if (clockInitial > 0 && !game.finished) armClock(game.turn);
    renderState();
    toast('Нову партію розпочато.');
    if (game.mode===MODE_AI_AI) maybeAi();
  } catch(e) {toast(e.message,true);}
}
async function setMode() {
  try {
    const requested = $('#mode-select').value;
    const wasBotMode = game && (game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI);
    if (!wasBotMode && Number($('#clock-select').value) > 0) lastHumanClock = Number($('#clock-select').value);
    game = await api('/api/mode', {mode: requested});
    const botMode = game.mode === MODE_HUMAN_AI || game.mode === MODE_AI_AI;
    if (botMode) {
      $('#clock-select').value = '0';
      resetClock(0);
    } else {
      $('#clock-select').value = String(lastHumanClock || 600);
      resetClock(Number($('#clock-select').value));
      if (!game.finished) armClock(game.turn);
    }
    renderState();
    maybeAi();
  } catch(e) { toast(e.message, true); }
}
async function setOpponent() {
  try {game=await api('/api/opponent',{name:$('#opponent-select').value});renderState();} catch(e){toast(e.message,true);}
}

function handleModalKeys(event) {
  if ($('#modal-backdrop').hidden) return;
  if (event.key === 'Escape') { closeModal(); return; }
  if (event.key !== 'Tab') return;
  const items = [...$('.modal').querySelectorAll('button, input, select, textarea, a[href]')].filter(el => !el.disabled && el.offsetParent);
  if (!items.length) return;
  const first = items[0], last = items[items.length - 1];
  if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
  else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
}

function handleKonami(event) {
  if (event.ctrlKey && event.shiftKey && event.key.toLowerCase()==='d') {
    event.preventDefault(); debugEnabled=!debugEnabled; renderDebug(); return;
  }
  const key=event.code==='KeyB'?'b':event.code==='KeyA'?'a':event.key;
  if (key===konami[konamiIndex]) {
    konamiIndex++;
    if(konamiIndex===konami.length){konamiIndex=0;api('/api/unlock-cat',{}).then(s=>{game=s;renderState();toast('Секрет відкрито: неонова дошка та Кіт-майстер.');}).catch(e=>toast(e.message,true));}
  } else konamiIndex=key===konami[0]?1:0;
}

const KNIGHT_TOUR = `a1 b3 d2 c4 a5 b7 d8 c6 e5 f7 h8 g6 h4 g2 e3 f1 g3 h1 f2 e4 g5 h7 f8 e6 c5 d7 b8 a6 b4 a2 c1 d3 e1 f3 h2 g4 h6 g8 e7 f5 d6 c8 a7 b5 d4 e2 g1 h3 f4 h5 g7 e8 f6 d5 c7 a8 b6 a4 b2 d1 c3 b1 a3 c2 a1`.split(' ');
function tourSquarePoint(square) {
  return {x: FILES.indexOf(square[0]) + 0.5, y: 7 - (Number(square[1]) - 1) + 0.5};
}
function tourMoveTiming(moveNumber) {
  if (moveNumber <= 48) {
    const duration = 11600 / 48;
    return {start: 1000 + (moveNumber - 1) * duration, duration};
  }
  if (moveNumber <= 56) {
    const duration = 1500 / 8;
    return {start: 12600 + (moveNumber - 49) * duration, duration};
  }
  const duration = 2400 / 8;
  return {start: 14100 + (moveNumber - 57) * duration, duration};
}
function tourColor(index, total = 64) {
  const a = [145, 166, 151], b = [190, 151, 91];
  const t = Math.max(0, Math.min(1, index / total));
  return `rgb(${a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(',')})`;
}
function buildKnightTour() {
  const grid = $('#knight-tour-grid');
  const svg = $('#knight-tour-lines');
  if (!grid || !svg) return;
  grid.innerHTML = '';
  for (let row = 0; row < 8; row++) {
    for (let col = 0; col < 8; col++) {
      const rank = 7 - row;
      const light = (col + rank) % 2 === 0;
      const cell = document.createElement('span');
      cell.className = `tour-cell ${light ? 'light' : 'dark'}`;
      cell.dataset.square = `${FILES[col]}${rank + 1}`;
      grid.append(cell);
    }
  }
  svg.innerHTML = KNIGHT_TOUR.slice(1).map((to, index) => {
    const fromPoint = tourSquarePoint(KNIGHT_TOUR[index]);
    const toPoint = tourSquarePoint(to);
    return `<line data-tour-line="${index + 1}" x1="${fromPoint.x}" y1="${fromPoint.y}" x2="${toPoint.x}" y2="${toPoint.y}"/>`;
  }).join('');
}
function setTourPiecePosition(point, lift = 0, scale = 1, opacity = 1) {
  const piece = $('#knight-tour-piece');
  const shadow = $('#knight-tour-shadow');
  if (!piece || !shadow) return;
  piece.style.left = `${point.x / 8 * 100}%`;
  piece.style.top = `${point.y / 8 * 100}%`;
  piece.style.opacity = String(opacity);
  piece.style.transform = `translate(-50%, calc(-50% - ${lift}px)) scale(${scale})`;
  shadow.style.left = `${point.x / 8 * 100}%`;
  shadow.style.top = `${point.y / 8 * 100}%`;
  shadow.style.transform = `translate(-50%, 5px) scale(${1 - Math.min(.28, lift / 55)})`;
  shadow.style.opacity = String(opacity * (1 - Math.min(.48, lift / 35)));
}
function updateKnightTour(elapsed) {
  const board = $('#knight-tour-board');
  const svg = $('#knight-tour-lines');
  const count = $('#knight-tour-count');
  const note = $('#knight-tour-note');
  if (!board || !svg || !count || !note) return;
  const cells = [...board.querySelectorAll('.tour-cell')];
  const lines = [...svg.querySelectorAll('[data-tour-line]')];
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
  const staticView = reduced;
  const time = staticView ? 20000 : elapsed;
  let completed = 0;
  let activeMove = 0;
  let fraction = 0;
  if (time >= 16500) completed = 64;
  else if (time >= 1000) {
    for (let move = 1; move <= 64; move++) {
      const timing = tourMoveTiming(move);
      if (time >= timing.start + timing.duration - .001) {
        completed = move;
        continue;
      }
      if (time >= timing.start) {
        activeMove = move;
        fraction = Math.max(0, Math.min(1, (time - timing.start) / timing.duration));
      }
      break;
    }
  }
  let visibleSegments = completed;
  let fade = 0;
  if (!staticView && time >= 18750) {
    fade = Math.max(0, Math.min(1, (time - 18750) / 1250));
    visibleSegments = Math.max(0, Math.ceil(64 * (1 - fade)));
  }
  const currentPoint = (() => {
    if (!activeMove) return tourSquarePoint(KNIGHT_TOUR[completed]);
    const from = tourSquarePoint(KNIGHT_TOUR[activeMove - 1]);
    const to = tourSquarePoint(KNIGHT_TOUR[activeMove]);
    const eased = .5 - Math.cos(Math.PI * fraction) / 2;
    return {x: from.x + (to.x - from.x) * eased, y: from.y + (to.y - from.y) * eased};
  })();
  const hop = activeMove ? Math.sin(Math.PI * fraction) : 0;
  const appear = staticView ? 1 : Math.max(0, Math.min(1, time / 420));
  setTourPiecePosition(currentPoint, 13 * hop, 1 + .075 * hop, appear);

  const lineVisibility = new Map();
  lines.forEach((line, index) => {
    const moveNumber = index + 1;
    let opacity = moveNumber <= visibleSegments ? 1 : 0;
    if (activeMove === moveNumber && moveNumber > completed) opacity = fraction;
    if (time >= 16500 && time < 18750) opacity = 1;
    line.style.stroke = time >= 16500 && time < 18750 ? '#c49a5e' : tourColor(moveNumber - 1);
    line.style.opacity = String(opacity);
    line.style.strokeWidth = time >= 16500 && time < 18750 ? '.95' : '.65';
    lineVisibility.set(moveNumber, opacity);
  });

  const visitNumber = new Map();
  KNIGHT_TOUR.slice(0, 64).forEach((square, index) => {
    if (!visitNumber.has(square)) visitNumber.set(square, index);
  });
  const pulseMove = [10,20,30,40].find(move => {
    const landingTime = tourMoveTiming(move + 1).start;
    return !staticView && time >= landingTime && time < landingTime + 550;
  });
  cells.forEach(cell => {
    const visitIndex = visitNumber.get(cell.dataset.square);
    const visited = visitIndex !== undefined && (staticView || (visitIndex <= visibleSegments && fade < .999));
    cell.classList.toggle('visited', !!visited);
    cell.classList.toggle('tour-pulse', !!pulseMove && KNIGHT_TOUR[pulseMove] === cell.dataset.square);
    cell.style.setProperty('--tour-shade', visited ? String(.08 + .16 * (visitIndex / 63)) : '0');
  });
  const complete = staticView || (time >= 16500 && time < 18750);
  board.classList.toggle('tour-complete', complete);
  const countValue = staticView ? 64 : completed;
  const isEn = trainerIsEnglish();
  count.textContent = isEn ? `Knight’s tour · move ${countValue} / 64` : `Обхід коня · хід ${countValue} / 64`;
  const showNote = staticView || (time >= 16500 && time < 18750);
  note.hidden = !showNote;
  note.classList.toggle('visible', showNote);
  if (!staticView && time >= 18500 && time < 18750) {
    note.style.opacity = String(1 - (time - 18500) / 250);
  } else note.style.opacity = showNote ? '1' : '0';
}
function knightTourTick(now) {
  if (!knightTourStart) knightTourStart = now;
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;
  if (reduced) {
    updateKnightTour(20000);
    knightTourFrame = null;
    return;
  }
  if (activeView === 'home') updateKnightTour((now - knightTourStart) % 20000);
  knightTourFrame = requestAnimationFrame(knightTourTick);
}
function initKnightTour() {
  if (!$('#knight-tour-board')) return;
  buildKnightTour();
  if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches) {
    updateKnightTour(20000);
    return;
  }
  if (knightTourFrame) cancelAnimationFrame(knightTourFrame);
  knightTourStart = 0;
  knightTourFrame = requestAnimationFrame(knightTourTick);
}
function initHomeReveal() {
  const items = [...document.querySelectorAll('[data-home-reveal]')];
  if (!items.length) return;
  if (homeRevealObserver) homeRevealObserver.disconnect();
  if (window.matchMedia?.('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) {
    items.forEach(item => item.classList.add('is-visible'));
    return;
  }
  homeRevealObserver = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('is-visible');
      homeRevealObserver.unobserve(entry.target);
    });
  }, {threshold:.13, rootMargin:'0px 0px -20px 0px'});
  items.forEach(item => {
    if (!item.classList.contains('is-visible')) homeRevealObserver.observe(item);
  });
}

function enableDragAndDrop(root, attribute) {
  let drag = null;
  let swallowClick = false;
  const squareAt = (x, y) => document.elementFromPoint(x, y)?.closest(`[${attribute}]`);
  root.addEventListener('pointerdown', event => {
    const square = event.target.closest(`[${attribute}]`);
    const piece = square?.querySelector('.piece, .trainer-piece');
    if (event.button !== 0 || !piece || !piece.textContent) return;
    drag = {from: square.getAttribute(attribute), x: event.clientX, y: event.clientY, glyph: piece, ghost: null};
  });
  window.addEventListener('pointermove', event => {
    if (!drag) return;
    if (!drag.ghost) {
      if (Math.hypot(event.clientX - drag.x, event.clientY - drag.y) < 6) return;
      const style = getComputedStyle(drag.glyph);
      drag.ghost = document.createElement('span');
      drag.ghost.className = 'drag-ghost';
      drag.ghost.textContent = drag.glyph.textContent;
      Object.assign(drag.ghost.style, {color: style.color, fontSize: style.fontSize, fontFamily: style.fontFamily, textShadow: style.textShadow});
      document.body.append(drag.ghost);
      // Select the origin through the board's own click logic.
      const origin = root.querySelector(`[${attribute}="${drag.from}"]`);
      if (origin && !/(^| )selected( |$)/.test(origin.className)) origin.click();
    }
    drag.ghost.style.left = `${event.clientX}px`;
    drag.ghost.style.top = `${event.clientY}px`;
  });
  const finish = event => {
    if (!drag) return;
    const {ghost, from} = drag;
    drag = null;
    if (!ghost) return;
    ghost.remove();
    const target = event.type === 'pointerup' ? squareAt(event.clientX, event.clientY) : null;
    if (target && root.contains(target) && target.getAttribute(attribute) !== from) target.click();
    swallowClick = true;
    setTimeout(() => { swallowClick = false; }, 0);
  };
  window.addEventListener('pointerup', finish);
  window.addEventListener('pointercancel', finish);
  root.addEventListener('click', event => {
    if (swallowClick && event.isTrusted) { event.stopPropagation(); event.preventDefault(); }
  }, true);
}

function bindEvents() {
  enableDragAndDrop($('#chessboard'), 'data-square');
  enableDragAndDrop($('#library-main'), 'data-trainer-square');
  $('.brand').addEventListener('click', event => { event.preventDefault(); switchView('home'); });
  window.addEventListener('keydown', handleModalKeys);
  $('#chessboard').addEventListener('click',onBoardClick);
  $('#new-game').addEventListener('click',handleNewGame);
  $('#home-start-game').addEventListener('click',async()=>{switchView('game');await handleNewGame();});
  $('#home-open-library').addEventListener('click',()=>switchView('learn'));
  $('#mode-select').addEventListener('change',setMode);
  $('#opponent-select').addEventListener('change',setOpponent);
  $('#hints-toggle').addEventListener('change',()=>{hintsEnabled=$('#hints-toggle').checked;renderBoard();});
  $('#flip-board').addEventListener('click',()=>{flipped=!flipped;renderBoard();});
  $('#show-fen').addEventListener('click',showFen);
  $('#save-game').addEventListener('click',saveGame);
  $('#load-game').addEventListener('click',()=>$('#load-file').click());
  $('#load-file').addEventListener('change',async e=>{
    const file=e.target.files[0];if(!file)return;
    try {
      const text=await file.text();
      if(file.name.toLowerCase().endsWith('.fen')||file.name.toLowerCase().endsWith('.txt')) game=await api('/api/fen',{fen:text.trim()});
      else game=await api('/api/load',JSON.parse(text));
      afterPositionChange();toast('Партію завантажено.');
    }catch(error){toast(error.message,true);}finally{e.target.value='';}
  });
  $('#export-pgn').addEventListener('click',async()=>{try{const pgn=await api('/api/export-pgn');downloadFile('partiya.pgn',pgn,'application/x-chess-pgn');}catch(e){toast(e.message,true);}});
  $('#open-profile').addEventListener('click',()=>switchView('profile'));
  $('#top-profile').addEventListener('click',()=>switchView('profile'));
  $('#profile-edit').addEventListener('click',openProfile);
  $('#edit-opponent').addEventListener('click',openOpponentEditor);
  $('#stats-refresh').addEventListener('click',showStats);
  $('#theme-picker-grid').addEventListener('click',event=>{
    const choice=event.target.closest('[data-theme-choice]');
    if(choice) chooseTheme(choice.dataset.themeChoice);
  });
  $('#language-search-button').addEventListener('click', () => {
    selectedLanguageSearch = $('#language-search-input').value.trim();
    renderLanguageSettings();
  });
  $('#language-search-input').addEventListener('keydown', event => {
    if (event.key === 'Enter') { event.preventDefault(); $('#language-search-button').click(); }
  });
  $('#clock-select').addEventListener('change',()=>{
    lastHumanClock = Number($('#clock-select').value) || lastHumanClock;
    resetClock(isBotMode() ? 0 : Number($('#clock-select').value));
    if (clockInitial > 0 && game && !game.finished) armClock(game.turn);
    renderClocks();
  });
  $('#modal-close').addEventListener('click',closeModal);
  $('#modal-backdrop').addEventListener('click',e=>{if(e.target===$('#modal-backdrop'))closeModal();});
  document.querySelectorAll('.nav-item').forEach(btn=>btn.addEventListener('click',()=>switchView(btn.dataset.view)));
  document.querySelectorAll('.library-tab').forEach(btn=>btn.addEventListener('click',()=>setLibraryTab(btn.dataset.libraryTab)));
  $('#library-search').addEventListener('input',()=>{puzzlePage=0;renderLibrary();});
  window.addEventListener('keydown',handleKonami);
}

bindEvents();
initKnightTour();
initHomeReveal();
loadInitial();
