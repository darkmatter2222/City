#!/usr/bin/env node
// Headless, input-free gameplay regression smoke test.
// Uses only window.__city helpers with ?observe=1 (no clicks/keys/mouse/pointer lock).
const assert = require('node:assert');
const {
  withBrowserLock, openGame, closeGame, summarizeState,
} = require('./_browser.cjs');

async function main() {
  return withBrowserLock(async (browser) => {
    let ctx = await openGame(browser);
    let { page, errors } = ctx;
    const state = () => page.evaluate(() => window.__city.state);
    const wait = (ms) => page.waitForTimeout(ms);
    const selectWeapon = async (i) => {
      await page.evaluate((n) => window.__city.weapon(n), i);
      await page.waitForFunction(
        (n) => window.__city.state.weapon === n && !window.__city.state.weaponSwitch,
        i,
        { timeout: 15000 },
      );
      await wait(150);
    };
    try {
      await wait(500);
      await page.evaluate(() => window.__city.start());
      await wait(500);
      let s = await state();
      assert.strictEqual(s.started, true, 'game starts');
      assert.strictEqual(s.paused, false, 'does not pause in observe mode');
      assert.strictEqual(s.observeMode, true, 'safe observe mode active');

      await page.evaluate(() => window.__city.weather('rain'));
      await wait(250);
      s = await state();
      assert.strictEqual(s.weather, 'rain', 'rain toggles on');
      assert.strictEqual(s.rainVisible, true, 'rain visible');
      await page.evaluate(() => window.__city.weather('clear'));
      await wait(2000);
      s = await state();
      assert.strictEqual(s.weather, 'clear', 'rain toggles off');
      assert.strictEqual(s.rainVisible, false, 'rain fades out and hides');

      // Launcher
      await page.evaluate(() => window.__city.fire());
      await wait(200);
      s = await state();
      assert.strictEqual(s.ammo[0], 5, 'launcher consumes ammo');
      assert.ok(s.projectiles >= 1, 'launcher creates projectile');

      // Sticky — aim skyward so the detonation is beyond self-damage range.
      await wait(900);
      await selectWeapon(1);
      await page.evaluate(() => window.__city.look(0, 1.15));
      await wait(150);
      await page.evaluate(() => window.__city.fire());
      await wait(200);
      s = await state();
      assert.strictEqual(s.weapon, 1, 'sticky weapon selected');
      assert.strictEqual(s.ammo[1], 4, 'sticky consumes ammo');
      assert.ok(s.sticky >= 1, 'sticky projectile created');
      await wait(700);
      await page.evaluate(() => window.__city.detonate());
      await wait(700);
      s = await state();
      assert.strictEqual(s.projectiles, 0, 'sticky detonates');
      assert.strictEqual(s.playerDead, false, 'player survives distant sticky detonation');
      await page.evaluate(() => window.__city.reload());
      await page.waitForFunction(() => window.__city.state.ammo[1] === 5, null, { timeout: 15000 });
      s = await state();
      assert.strictEqual(s.ammo[1], 5, 'reload refills magazine');

      // Rocket
      await selectWeapon(2);
      await page.evaluate(() => window.__city.look(0, 0.2));
      await wait(150);
      await page.evaluate(() => window.__city.fire());
      await wait(200);
      s = await state();
      assert.strictEqual(s.weapon, 2, 'rocket weapon selected');
      assert.strictEqual(s.ammo[2], 2, 'rocket consumes its own ammunition');
      assert.ok(s.projectiles >= 1, 'rocket projectile created');

      // Incendiary mortar (slot 10)
      await wait(1000); // let the rocket fire cooldown expire
      await selectWeapon(10);
      await page.evaluate(() => window.__city.fire());
      await wait(200);
      s = await state();
      assert.strictEqual(s.weapon, 10, 'incendiary mortar selected');
      assert.strictEqual(s.ammo[10], 1, 'incendiary consumes ammo');
      assert.ok(s.projectiles >= 1, 'incendiary projectile created');
      await page.evaluate(() => window.__city.look(0, -0.08));
      await wait(100);

      // Movement via internal key state (no OS input)
      const before = (await state()).player;
      await page.evaluate(() => window.__city.input('KeyW', true));
      await wait(500);
      await page.evaluate(() => window.__city.input('KeyW', false));
      const after = (await state()).player;
      assert.ok(Math.hypot(after[0] - before[0], after[2] - before[2]) > 0.1, 'player moves');

      // Fresh page for vehicle + destruction checks
      await closeGame(ctx);
      ctx = await openGame(browser);
      page = ctx.page;
      errors = ctx.errors;
      await wait(500);
      await page.evaluate(() => window.__city.start());
      await wait(500);
      await page.evaluate(() => window.__city.toggleDrive());
      await wait(250);
      s = await state();
      assert.ok(s.driving !== null, 'player enters a vehicle');
      await page.evaluate(() => window.__city.input('KeyW', true));
      await wait(1200);
      await page.evaluate(() => window.__city.input('KeyW', false));
      s = await state();
      assert.ok(s.driving && s.driving.speed > 3, 'vehicle accelerates');
      await page.evaluate(() => window.__city.toggleDrive());
      await wait(250);
      s = await state();
      assert.strictEqual(s.driving, null, 'player exits vehicle');

      await page.evaluate(() => window.__city.explosion(8.4, 5, 8.4));
      await wait(600);
      s = await state();
      assert.ok(s.score > 0, 'explosion destroys structure');
      assert.ok(s.debris > 0, 'destruction creates debris');
      assert.ok(s.scorches >= 2, 'explosion leaves persistent scorch and crater decals');
      assert.strictEqual(errors.length, 0, 'zero browser errors: ' + errors.join('\n'));
      console.log('PASS', JSON.stringify(summarizeState(s)));
      return 0;
    } finally {
      await closeGame(ctx);
    }
  }, { timeoutMs: 90000 });
}

main().then((code) => { process.exitCode = code; }).catch((err) => {
  console.error(err && err.stack ? err.stack : String(err));
  process.exitCode = 1;
});
