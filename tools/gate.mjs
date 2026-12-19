#!/usr/bin/env node
// Deterministic repository + game integrity gate.
// Used by every agent before publishing and by mastergoal's deterministic check.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const errors = [];
const fail = (msg) => errors.push(msg);
const rel = (p) => path.relative(root, p).replace(/\\/g, '/');

const REQUIRED = [
  'index.html',
  'README.md',
  'goals/developer.md',
  'goals/quality.md',
  'goals/innovator.md',
  'logs/developer.md',
  'logs/quality.md',
  'logs/innovator.md',
  'logs/archive-progress.md',
  'docs/ROADMAP.md',
  'team/board.seed.json',
  'team/README.md',
  'tools/board.py',
  'tools/publish.py',
  'tools/observe.py',
  'tools/observe.cjs',
  'tools/_browser.cjs',
  'tools/regression.cjs',
  'tools/gate.mjs',
  'tools/README.md',
];
for (const f of REQUIRED) {
  if (!fs.existsSync(path.join(root, f))) fail(`missing required file: ${f}`);
}

// 1. Root cleanliness: only known project entries may live at the repo root.
const allowedRoot = new Set([
  '.git', '.gitignore', '.team', '.opencode', '.mastergoal-runtime',
  'artifacts', 'designs', 'docs', 'goals', 'index.html', 'logs', 'README.md',
  'team', 'tools', 'opencode.json', 'opencode.jsonc', 'tui.json', 'tui.jsonc',
]);
if (fs.existsSync(root)) {
  for (const entry of fs.readdirSync(root)) {
    if (!allowedRoot.has(entry)) {
      fail(`stray root entry '${entry}'. Move it into the correct folder (or delete it).`);
    }
  }
}

// 2. index.html: single-file game structure + syntax of every inline script.
const indexPath = path.join(root, 'index.html');
if (fs.existsSync(indexPath)) {
  const html = fs.readFileSync(indexPath, 'utf8');
  if (!/<canvas[^>]*id=["']game["']/i.test(html)) fail('index.html: missing #game canvas');
  if (!/<script\b/i.test(html)) fail('index.html: no inline scripts');
  if (/<script[^>]+\bsrc\s*=/i.test(html)) fail('index.html: external <script src> is not allowed (single-file rule)');
  if (/<link[^>]+\brel=["']stylesheet["'][^>]*\bhref\s*=\s*["']https?:/i.test(html)) {
    fail('index.html: external stylesheet link is not allowed (single-file rule)');
  }
  const markers = [
    ['renderer init', /WebGLRenderer/],
    ['animation loop', /requestAnimationFrame\s*\(/],
    ['keyboard input', /addEventListener\(\s*['"]keydown['"]/],
    ['inspection API', /window\.__city\s*=/],
    ['safe observe mode', /OBSERVE_MODE/],
  ];
  for (const [name, rx] of markers) {
    if (!rx.test(html)) fail(`index.html: missing ${name}`);
  }
  const scripts = [...html.matchAll(/<script\b[^>]*>([\s\S]*?)<\/script>/gi)].map((m) => m[1]);
  if (!scripts.length) fail('index.html: no inline script blocks found');
  scripts.forEach((code, i) => {
    const tmp = path.join(os.tmpdir(), `city-gate-${process.pid}-${i}.js`);
    fs.writeFileSync(tmp, code, 'utf8');
    const res = spawnSync(process.execPath, ['--check', tmp], { encoding: 'utf8' });
    try { fs.unlinkSync(tmp); } catch {}
    if (res.status !== 0) {
      fail(`index.html: inline script #${i + 1} syntax error:\n${(res.stderr || res.stdout || '').trim().slice(0, 1200)}`);
    }
  });
}

// 3. Goal files must contain a valid forever-mode mastergoal contract pointing at this gate.
for (const goalName of ['developer.md', 'quality.md', 'innovator.md']) {
  const goalPath = path.join(root, 'goals', goalName);
  if (!fs.existsSync(goalPath)) continue;
  const text = fs.readFileSync(goalPath, 'utf8');
  const match = text.match(/```mastergoal\s*\n([\s\S]*?)```/i);
  if (!match) { fail(`${rel(goalPath)}: missing \`\`\`mastergoal JSON block`); continue; }
  try {
    const contract = JSON.parse(match[1]);
    if (contract.version !== 1) fail(`${rel(goalPath)}: mastergoal version must be 1`);
    if (contract.mode !== 'forever') fail(`${rel(goalPath)}: mastergoal mode must be "forever"`);
    if (!Array.isArray(contract.checks)) fail(`${rel(goalPath)}: mastergoal checks must be an array`);
    const gate = (contract.checks || []).find((c) => c.type === 'script' && c.path === 'tools/gate.mjs');
    if (!gate) fail(`${rel(goalPath)}: mastergoal checks must include tools/gate.mjs`);
  } catch (err) {
    fail(`${rel(goalPath)}: invalid mastergoal JSON: ${err.message}`);
  }
}

// 4. Board seed + live board (if created) must be valid JSON with a sane schema.
const seedPath = path.join(root, 'team', 'board.seed.json');
if (fs.existsSync(seedPath)) {
  try {
    const seed = JSON.parse(fs.readFileSync(seedPath, 'utf8'));
    if (!Array.isArray(seed.messages)) fail('team/board.seed.json: messages must be an array');
    for (const m of seed.messages || []) {
      for (const key of ['id', 'from', 'to', 'type', 'priority', 'subject', 'body', 'status']) {
        if (!(key in m)) fail(`team/board.seed.json: message #${m.id ?? '?'} missing '${key}'`);
      }
    }
  } catch (err) {
    fail(`team/board.seed.json: invalid JSON: ${err.message}`);
  }
}
const liveBoard = path.join(root, '.team', 'board.json');
if (fs.existsSync(liveBoard)) {
  try {
    const board = JSON.parse(fs.readFileSync(liveBoard, 'utf8'));
    if (!Array.isArray(board.messages)) fail('.team/board.json: messages must be an array');
    if (!Number.isInteger(board.next_id)) fail('.team/board.json: next_id must be an integer');
  } catch (err) {
    fail(`.team/board.json: invalid JSON: ${err.message}`);
  }
}

// 5. Required structure files should not contain unresolved conflict markers.
for (const f of ['index.html', 'README.md', 'docs/ROADMAP.md', ...REQUIRED.filter((x) => x.startsWith('goals/') || x.startsWith('logs/'))]) {
  const p = path.join(root, f);
  if (fs.existsSync(p)) {
    const text = fs.readFileSync(p, 'utf8');
    if (/^(<{7}|={7}|>{7})( |$)/m.test(text)) fail(`${f}: unresolved merge conflict markers`);
  }
}

if (errors.length) {
  console.error(`GATE FAIL (${errors.length} issue${errors.length === 1 ? '' : 's'}):`);
  for (const e of errors) console.error(` - ${e}`);
  process.exit(1);
}
console.log('GATE PASS: repo structure, goal contracts and inline scripts are valid.');
