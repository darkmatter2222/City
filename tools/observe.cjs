#!/usr/bin/env node
// Safe headless screenshot / state observation for the City Destruction game.
//
//   node tools/observe.cjs --scenario street --out artifacts/street.png
//   node tools/observe.cjs --scenario street --js "window.__city.weather('rain')" --wait 1200
//
// - Uses ?observe=1 so the game never requests pointer lock or starts audio.
// - Never calls click()/keyboard/mouse APIs; only evaluates JS through window.__city.
// - One instance at a time (global lock), hard timeout, always closes Chromium.
const fs = require('fs');
const path = require('path');
const {
  ROOT, withBrowserLock, openGame, closeGame, summarizeState, timestamp,
} = require('./_browser.cjs');

const SCENARIOS = {
  title: { description: 'title / attract screen (not started)', wait: 1600, start: false },
  street: { description: 'gameplay from spawn after start', wait: 1600, start: true },
  rain: { description: 'gameplay in rain', wait: 1600, start: true, actions: ["window.__city.weather('rain')"] },
  night: { description: 'gameplay at night', wait: 1200, start: true, actions: ['__advanceToNight()'] },
  explosion: { description: 'spawn view with a large explosion', wait: 500, start: true, actions: ['window.__city.explosion(23,5,-12)'], settleBefore: 700 },
  storm: { description: 'rain + forced destructive storm strike', wait: 450, start: true, actions: ["window.__city.weather('rain'); window.__city.triggerStorm()"], settleBefore: 900 },
  cryo: { description: 'fire the selected weapon after switching to slot 10 (Cryo)', wait: 900, start: true, actions: ['window.__city.weapon(9)'], settleBefore: 650, ready: 'window.__city.state.weapon === 9 && !window.__city.state.weaponSwitch', fire: true },
  incendiary: { description: 'fire slot 11 (Incendiary Mortar)', wait: 1800, start: true, actions: ['window.__city.weapon(10)'], settleBefore: 650, ready: 'window.__city.state.weapon === 10 && !window.__city.state.weaponSwitch', fire: true },
  blank: { description: 'started gameplay with no extra actions', wait: 1600, start: true },
};

function parseArgs(argv) {
  const args = {
    scenario: 'street',
    out: null,
    js: [],
    wait: null,
    timeout: 75000,
    lockWait: 20000,
    list: false,
    help: false,
    title: null,
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const next = () => {
      if (i + 1 >= argv.length) throw new Error(`Missing value for ${a}`);
      return argv[++i];
    };
    if (a === '--scenario' || a === '-s') args.scenario = next();
    else if (a === '--out' || a === '-o') args.out = next();
    else if (a === '--js') args.js.push(next());
    else if (a === '--wait' || a === '-w') args.wait = Number(next());
    else if (a === '--timeout') args.timeout = Number(next());
    else if (a === '--lock-wait') args.lockWait = Number(next());
    else if (a === '--title') args.title = next();
    else if (a === '--list') args.list = true;
    else if (a === '--help' || a === '-h') args.help = true;
    else throw new Error(`Unknown argument: ${a}`);
  }
  return args;
}

function usage() {
  console.log(`Usage: python tools/observe.py --scenario <name> [--out artifacts/file.png] [options]

Scenarios:`);
  for (const [name, s] of Object.entries(SCENARIOS)) console.log(`  ${name.padEnd(11)} ${s.description}`);
  console.log(`
Options:
  --out PATH       screenshot path (default: artifacts/observe-<scenario>-<time>.png)
  --js "CODE"      evaluate JS in the page after scenario setup (repeatable)
  --wait MS        extra settle time before the screenshot
  --timeout MS     hard watchdog timeout (default 75000)
  --lock-wait MS   how long to wait for the single-browser lock (default 20000)
  --title TEXT     label stored in the sidecar state JSON

Safety: fully headless, muted, uses ?observe=1 (no pointer lock / no audio),
no mouse/keyboard automation. Only one observation browser runs at a time.
`);
}

async function run(args) {
  if (args.list) {
    for (const [name, s] of Object.entries(SCENARIOS)) console.log(`${name}: ${s.description}`);
    return 0;
  }
  if (args.help) { usage(); return 0; }
  const scenarioName = args.scenario;
  const scenario = SCENARIOS[scenarioName];
  if (!scenario) {
    console.error(`Unknown scenario '${scenarioName}'. Use --list to see scenarios.`);
    return 2;
  }
  const outPath = path.resolve(ROOT, args.out || path.join('artifacts', `observe-${scenarioName}-${timestamp()}.png`));
  const statePath = outPath.replace(/\.png$/i, '') + '.state.json';
  fs.mkdirSync(path.dirname(outPath), { recursive: true });

  return withBrowserLock(async (browser) => {
    const ctx = await openGame(browser);
    const { page, errors } = ctx;
    try {
      await page.evaluate(() => {
        window.__advanceToNight = () => {
          for (let i = 0; i < 6; i++) {
            if (window.__city.state.night > 0.6) break;
            window.__city.advanceTime();
          }
        };
      });
      if (scenario.start) {
        await page.evaluate(() => window.__city.start());
        await page.waitForTimeout(scenario.settleBefore || 900);
      }
      if (scenario.actions) {
        for (const action of scenario.actions) {
          await page.evaluate((code) => { return (0, eval)(code); }, action);
        }
      }
      for (const code of args.js) {
        const result = await page.evaluate((src) => {
          const value = (0, eval)(src);
          return value && typeof value.then === 'function' ? value.then((v) => v === undefined ? null : v) : (value === undefined ? null : value);
        }, code);
        if (result !== null && typeof result !== 'object') console.log(`js result: ${String(result)}`);
      }
      if (scenario.ready) {
        // Headless software WebGL can run slower than wall-clock; wait for the
        // simulated state (e.g. weapon switch) instead of a fixed delay.
        await page.waitForFunction((expr) => (0, eval)(expr), scenario.ready, { timeout: 15000 });
      }
      if (scenario.fire) {
        await page.evaluate(() => window.__city.fire());
      }
      const waitMs = args.wait !== null && Number.isFinite(args.wait) ? args.wait : scenario.wait;
      if (waitMs > 0) await page.waitForTimeout(waitMs);

      const state = await page.evaluate(() => (window.__city ? window.__city.state : null));
      await page.screenshot({ path: outPath, fullPage: false, type: 'png' });
      const summary = summarizeState(state);
      const record = {
        ok: errors.length === 0,
        scenario: scenarioName,
        title: args.title || scenario.description,
        image: path.relative(ROOT, outPath).replace(/\\/g, '/'),
        capturedAt: new Date().toISOString(),
        observeMode: state ? state.observeMode : null,
        summary,
        errors,
        state,
      };
      fs.writeFileSync(statePath, JSON.stringify(record, null, 2), 'utf8');
      console.log(`OBSERVE ${errors.length === 0 ? 'OK' : 'WITH_ERRORS'}`);
      console.log(`image: ${record.image}`);
      console.log(`state: ${path.relative(ROOT, statePath).replace(/\\/g, '/')}`);
      console.log(`scenario: ${scenarioName}${args.title ? ` (${args.title})` : ''}`);
      console.log(`summary: ${JSON.stringify(summary)}`);
      if (errors.length) {
        console.log(`errors: ${errors.length}`);
        for (const e of errors) console.log(`  - ${e}`);
        return 9;
      }
      console.log('errors: 0');
      return 0;
    } finally {
      await closeGame(ctx);
    }
  }, { timeoutMs: args.timeout, waitMs: args.lockWait });
}

(async () => {
  let args;
  try { args = parseArgs(process.argv.slice(2)); } catch (err) { console.error(err.message); process.exit(2); }
  try {
    const code = await run(args);
    process.exitCode = code;
  } catch (err) {
    if (err.code === 'OBSERVE_BUSY') { console.error(`OBSERVE_BUSY: ${err.message}`); process.exitCode = 2; }
    else if (err.code === 'OBSERVE_TIMEOUT') { console.error(`OBSERVE_TIMEOUT: ${err.message}`); process.exitCode = 3; }
    else { console.error(err && err.stack ? err.stack : String(err)); process.exitCode = 1; }
  }
})();
