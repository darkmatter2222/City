// Shared safety helpers for headless, offscreen, input-free browser tooling.
//
// Rules enforced here:
//  * Chromium runs fully headless with software WebGL and muted audio.
//  * No mouse/keyboard/pointer-lock/browser-UI input is ever synthesized.
//  * At most one browser instance runs at a time across all agents via a lock.
//  * Every run has a hard timeout and always closes the browser.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const TEAM_DIR = path.join(ROOT, '.team');
const LOCK_FILE = path.join(TEAM_DIR, 'observe.lock');
const DEFAULT_TIMEOUT_MS = 75000;

const SAFE_ARGS = [
  '--no-sandbox',
  '--use-angle=swiftshader',
  '--enable-webgl',
  '--ignore-gpu-blocklist',
  '--mute-audio',
  '--disable-extensions',
  '--no-first-run',
  '--disable-background-networking',
  '--disable-component-update',
  '--disable-sync',
  '--disable-default-apps',
  '--metrics-recording-only',
  '--js-flags=--max-old-space-size=512',
];

function sleepSync(ms) {
  const shared = new Int32Array(new SharedArrayBuffer(4));
  Atomics.wait(shared, 0, 0, ms);
}

function acquireLock(waitMs = 20000, staleMs = 150000) {
  fs.mkdirSync(TEAM_DIR, { recursive: true });
  const deadline = Date.now() + waitMs;
  for (;;) {
    try {
      const fd = fs.openSync(LOCK_FILE, 'wx');
      try {
        fs.writeSync(fd, JSON.stringify({ pid: process.pid, at: new Date().toISOString(), tool: process.argv[1] }));
      } finally {
        fs.closeSync(fd);
      }
      return () => {
        try { fs.unlinkSync(LOCK_FILE); } catch {}
      };
    } catch (err) {
      if (err.code !== 'EEXIST') throw err;
      try {
        const age = Date.now() - fs.statSync(LOCK_FILE).mtimeMs;
        if (age > staleMs) {
          try { fs.unlinkSync(LOCK_FILE); } catch {}
          continue;
        }
      } catch (statErr) {
        if (statErr.code === 'ENOENT') continue;
        throw statErr;
      }
      if (Date.now() >= deadline) {
        const holder = (() => { try { return fs.readFileSync(LOCK_FILE, 'utf8'); } catch { return ''; } })();
        const error = new Error(`Another headless browser run holds ${path.relative(ROOT, LOCK_FILE)} (${holder}). Retry shortly.`);
        error.code = 'OBSERVE_BUSY';
        throw error;
      }
      sleepSync(150);
    }
  }
}

function withBrowserLock(fn, opts = {}) {
  const release = acquireLock(opts.waitMs);
  let browser = null;
  let watchdog = null;
  const timeoutMs = opts.timeoutMs || DEFAULT_TIMEOUT_MS;
  const timeoutError = new Error(`Headless browser run exceeded ${timeoutMs}ms and was aborted.`);
  timeoutError.code = 'OBSERVE_TIMEOUT';
  const timedOut = new Promise((_, reject) => {
    watchdog = setTimeout(() => {
      reject(timeoutError);
      if (browser) { try { browser.close(); } catch {} }
    }, timeoutMs);
    if (watchdog.unref) watchdog.unref();
  });
  // Keep the watchdog referenced: we want the process alive until cleanup.
  if (watchdog && watchdog.ref) watchdog.ref();
  const work = (async () => {
    browser = await chromium.launch({
      headless: true,
      args: SAFE_ARGS,
      timeout: 30000,
      handleSIGINT: false,
      handleSIGTERM: false,
      handleSIGHUP: false,
    });
    return fn(browser);
  })();
  const cleanup = async () => {
    if (watchdog) clearTimeout(watchdog);
    if (browser) { try { await browser.close(); } catch {} }
    release();
  };
  return Promise.race([work, timedOut]).then(
    async (value) => { await cleanup(); return value; },
    async (err) => { await cleanup(); throw err; },
  );
}

async function openGame(browser, opts = {}) {
  const viewport = opts.viewport || { width: 960, height: 540 };
  const context = await browser.newContext({
    viewport,
    deviceScaleFactor: 1,
    serviceWorkers: 'block',
    reducedMotion: 'reduce',
  });
  const page = await context.newPage();
  const errors = [];
  page.on('pageerror', (e) => errors.push(`pageerror: ${e.message}`));
  page.on('console', (m) => { if (m.type() === 'error') errors.push(`console: ${m.text()}`); });
  const url = 'file://' + path.join(ROOT, 'index.html').replace(/\\/g, '/') + '?observe=1';
  await page.goto(url, { waitUntil: 'load', timeout: 30000 });
  await page.waitForFunction(() => !!window.__city, null, { timeout: 30000 });
  return { context, page, errors, url };
}

async function closeGame(ctx) {
  if (!ctx) return;
  try { await ctx.context.close(); } catch {}
}

function summarizeState(state) {
  if (!state || typeof state !== 'object') return null;
  const keys = [
    'observeMode', 'started', 'paused', 'weapon', 'weather', 'rainVisible', 'timeOfDay',
    'night', 'health', 'score', 'ammo', 'driving', 'projectiles', 'sticky', 'debris',
    'debrisPooled', 'scorches', 'craters', 'peds', 'panic', 'ragdolls', 'cars',
    'renderQuality', 'renderScale', 'performanceAverage', 'bloomSupported', 'bloomPasses',
    'bloomPerformanceFallback', 'practicalLights', 'dynamicLightActive', 'mapDraws',
    'structuralCollapses', 'destructionSounds', 'wreckFires', 'particles', 'flashes',
    'incendiaryActive', 'incendiaryZones', 'cryoFields', 'gravityWells', 'teslaBeams',
  ];
  const out = {};
  for (const k of keys) if (k in state) out[k] = state[k];
  return out;
}

function timestamp() {
  return new Date().toISOString().replace(/[-:]/g, '').replace(/\.\d+Z$/, 'Z');
}

module.exports = {
  ROOT,
  SAFE_ARGS,
  withBrowserLock,
  openGame,
  closeGame,
  summarizeState,
  timestamp,
};
