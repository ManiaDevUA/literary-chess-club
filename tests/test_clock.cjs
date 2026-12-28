const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

const source = fs.readFileSync(new URL('../web/app.js', `file://${__filename}`), 'utf8');
const html = fs.readFileSync(new URL('../web/index.html', `file://${__filename}`), 'utf8');
const css = fs.readFileSync(new URL('../web/styles.css', `file://${__filename}`), 'utf8');
const codeList = source.match(/const COUNTRY_CODES = `([^`]+)`\.split\(' '\);/);
assert(codeList, 'Country list was not found.');
const countries = codeList[1].trim().split(/\s+/);
assert(!countries.includes('RU'), 'Russia must not be selectable.');
assert.equal(countries.length, new Set(countries).size, 'Country codes must be unique.');
assert(html.includes('<option value="0">Без обмеження часу</option>'), 'No-clock mode must be available.');
assert(html.includes('id="language-search-button"'), 'Language search button must be available.');
assert(!html.includes('◈') && !html.includes('◉'), 'Placeholder glyphs must not remain in the interface.');
assert(source.includes('Math.min(4400, 1600 + depth * 560)'), 'Bot thinking delay must be visible.');

const timingStart = source.indexOf('function tourMoveTiming(moveNumber)');
const timingEnd = source.indexOf('\nfunction tourColor', timingStart);
assert(timingStart >= 0 && timingEnd > timingStart, 'Knight tour timing was not found.');
const timingContext = {};
vm.createContext(timingContext);
vm.runInContext(source.slice(timingStart, timingEnd), timingContext);
assert.equal(timingContext.tourMoveTiming(1).start, 1000);
assert.equal(Math.round(timingContext.tourMoveTiming(48).start + timingContext.tourMoveTiming(48).duration), 12600);
assert.equal(timingContext.tourMoveTiming(49).start, 12600);
assert.equal(timingContext.tourMoveTiming(57).start, 14100);
assert.equal(Math.round(timingContext.tourMoveTiming(64).start + timingContext.tourMoveTiming(64).duration), 16500);
assert(html.includes('АНІМАЦІЯ · 20 С'), 'The home-page animation label must show 20 seconds.');
assert(html.includes('Обхід коня · 64 стрибки'), 'The knight-tour caption must describe the full tour.');
assert(html.includes('data-library-tab="trainer"'), 'The Beho training tab must be available.');
assert(css.includes('overflow-y:auto'), 'The language list must remain scrollable.');
assert(source.includes('control.hidden = isBotMode();'), 'Clock controls must be hidden for bot games.');
assert(source.includes("$('#white-clock').hidden = !enabled;"), 'Clock display must be hidden when clocks are disabled.');

const clockCoreStart = source.indexOf('function isBotMode()');
const clockCoreEnd = source.indexOf('\nasync function maybeAi()', clockCoreStart);
const resetStart = source.indexOf('function resetClock(seconds)');
const resetEnd = source.indexOf('\nfunction formatClock(value)', resetStart);
assert(clockCoreStart >= 0 && clockCoreEnd > clockCoreStart, 'Clock core functions were not found.');
assert(resetStart >= 0 && resetEnd > resetStart, 'Clock reset function was not found.');

let fakeNow = 1_000_000;
class FakeDate { static now() { return fakeNow; } }
const context = {
  Date: FakeDate,
  clockValues: [600, 600],
  clockInitial: 600,
  clockIncrement: 0,
  clockRunning: false,
  clockActiveSide: null,
  clockDeadline: 0,
  game: {turn: 'white', finished: false, mode: 'Двоє гравців'},
  MODE_HUMAN_AI: 'Гравець проти комп’ютера',
  MODE_AI_AI: 'Комп’ютер проти комп’ютера',
  renderClocks() {},
  assert,
};
Object.defineProperty(context, 'now', {get: () => fakeNow, set: value => { fakeNow = value; }});
vm.createContext(context);
vm.runInContext(source.slice(clockCoreStart, clockCoreEnd), context);
vm.runInContext(source.slice(resetStart, resetEnd), context);

vm.runInContext(`
  resetClock(600);
  armClock('white');
  assert.equal(clockActiveSide, 'white', 'White clock must start when a timed game begins.');
  now += 2_500;
  assert(Math.abs(clockRemaining('white') - 597.5) < 0.01, 'White time must run from the start of the game.');
  game.turn = 'black';
  afterSuccessfulMove('white');
  assert(Math.abs(clockValues[0] - 597.5) < 0.01, 'White time must be committed after the first move.');
  assert.equal(clockActiveSide, 'black', 'Black clock must start after White moves.');
  now += 2_500;
  assert(Math.abs(clockRemaining('black') - 597.5) < 0.01, 'Black time must decrease while the second player is taking a turn.');
  game.turn = 'white';
  afterSuccessfulMove('black');
  assert.equal(clockActiveSide, 'white', 'White clock must resume after Black moves.');
  assert(Math.abs(clockValues[1] - 597.5) < 0.01, 'Black time must be committed when the move is accepted.');

  game.mode = MODE_HUMAN_AI;
  resetClock(600);
  armClock('white');
  assert.equal(clockRunning, false, 'Clock must remain stopped when playing a bot.');
  assert.equal(clockActiveSide, null, 'No side has a clock in bot games.');
  game.mode = 'Двоє гравців';

  now += 5_000;
  resetClock(900);
  game.turn = 'black';
  afterSuccessfulMove('white');
  assert.equal(clockValues[0], 910, 'White must receive the 10-second increment.');
  now += 5_000;
  game.turn = 'white';
  afterSuccessfulMove('black');
  assert.equal(clockValues[1], 905, 'Black must lose 5 seconds and then receive the 10-second increment.');
  assert.equal(clockActiveSide, 'white');
`, context);

process.stdout.write('Clock and UI checks passed: bot no-clock mode, local clock, +10-second increment, language browsing, and 20-second knight-tour timing.\n');
