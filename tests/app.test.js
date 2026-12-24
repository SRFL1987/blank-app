// node tests/app.test.js
const { chromium } = require('playwright');
const assert = require('assert'), http = require('http'), fs = require('fs'), path = require('path');
const root = path.join(__dirname, '../docs'), shots = process.env.SHOTS;
const types = { '.html': 'text/html', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png', '.webmanifest': 'application/manifest+json' };
const server = http.createServer((q, r) => {
  const f = path.join(root, q.url === '/' ? 'index.html' : path.basename(q.url));
  if (!fs.existsSync(f)) return r.writeHead(404).end();
  r.writeHead(200, { 'Content-Type': types[path.extname(f)] }); r.end(fs.readFileSync(f));
});
(async () => {
  await new Promise(r => server.listen(0, r));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 390, height: 780 }, deviceScaleFactor: 2, serviceWorkers: 'block' });
  const errors = []; page.on('pageerror', e => errors.push(e.message));
  await page.clock.install({ time: new Date(2026, 0, 4, 6, 50) }); // الأحد
  await page.goto(`http://localhost:${server.address().port}/`);
  const shot = n => shots && page.screenshot({ path: `${shots}/${n}.png` });

  // كاشف الحركة على إشارات محاكاة 60Hz
  const sim = await page.evaluate(() => {
    const run = (mode, fn, secs = 20) => {
      const feed = MotionAlarm.createDetector(mode); let n = 0;
      for (let t = 0; t < secs * 1000; t += 16.7) n += feed(fn(t / 1000), t);
      return n;
    };
    const still = () => 9.8 + (Math.random() - .5) * .3;
    const walk = t => 9.8 + 2.5 * Math.sin(2 * Math.PI * 1.8 * t) + (Math.random() - .5) * .5;
    const shake = t => 9.8 + 18 * Math.sin(2 * Math.PI * 3 * t);
    return { stillShake: run('shake', still), stillWalk: run('walk', still), walkWalk: run('walk', walk),
      walkShake: run('shake', walk), shakeShake: run('shake', shake), shakeWalk: run('walk', shake),
      bump: run('walk', t => t > 5 && t < 5.2 ? 13 : 9.8) };
  });
  console.log(sim);
  assert.equal(sim.stillShake, 0); assert.equal(sim.stillWalk, 0); assert.equal(sim.walkShake, 0);
  assert.equal(sim.shakeWalk, 0); assert.equal(sim.bump, 0);
  assert(Math.abs(sim.walkWalk - 36) <= 3); assert(sim.shakeShake >= 40);

  // حساب الميعاد
  const next = await page.evaluate(() => {
    const now = new Date(2026, 0, 4, 6, 50).getTime(), f = (t, d) => { const x = new Date(MotionAlarm.nextTime(t, d, now)); return [x.getDate(), x.getHours()]; };
    return [f('07:00', []), f('06:00', []), f('06:00', [0]), f('07:00', [5])];
  });
  assert.deepEqual(next, [[4, 7], [5, 6], [11, 6], [9, 7]]);

  // إضافة منبه متكرر
  await page.click('#add'); await page.fill('#fTime', '07:00'); await page.fill('#fGoal', '10');
  await page.fill('#fName', '<b>الشغل</b>');
  for (const d of ['0', '1']) await page.check(`#fDays input[value="${d}"]`);
  await shot('edit'); await page.click('form .main');
  assert.equal(await page.locator('#list li').count(), 1);
  assert.equal(await page.locator('#list span b').count(), 0);
  await page.reload(); assert.equal(await page.locator('#list li').count(), 1);
  await shot('home');

  // وضع النوم ثم الرنين
  await page.click('#sleep'); await page.clock.runFor(2000); await shot('night');
  assert(await page.isVisible('#night'));
  await page.clock.runFor(9 * 60e3); assert(!await page.isVisible('#ring'));
  await page.clock.runFor(61e3); assert(await page.isVisible('#ring'));
  const move = x => page.evaluate(x => dispatchEvent(new DeviceMotionEvent('devicemotion', { accelerationIncludingGravity: { x: 0, y: 0, z: x } })), x);
  const shake = async n => { for (let i = 0; i < n; i++) { await move(9.8); await page.clock.runFor(150); await move(30); await page.clock.runFor(150); } };
  await move(9.8); await page.clock.runFor(5000);
  assert.equal(await page.textContent('#count'), '10');
  await shake(3); const left = +await page.textContent('#count'); assert(left < 9 && left > 0);
  await page.waitForTimeout(500); await shot('ring');
  await page.clock.runFor(8000); assert(+await page.textContent('#count') > left, 'العداد بيرجع');
  await shake(10); assert(!await page.isVisible('#ring'));
  const a = await page.evaluate(() => JSON.parse(localStorage['motion-alarm-v1'])[0]);
  assert(a.on && new Date(a.next).getDate() === 5);

  // زرار الطوارئ
  await page.clock.runFor(1000);
  if (await page.isVisible('#night')) await page.click('#wake');
  await page.click('#list .open'); await page.click('#try');
  await page.clock.runFor(1100); await page.waitForSelector('#ring:visible');
  await page.hover('#hold'); await page.mouse.down(); await page.clock.runFor(10000); await page.mouse.up();
  await page.clock.runFor(15000); assert(await page.isVisible('#ring'));
  await page.mouse.down(); await page.clock.runFor(21000); await page.mouse.up();
  assert(!await page.isVisible('#ring'));

  // حذف
  await page.click('#list .open'); await page.click('#del');
  assert.equal(await page.locator('#list li').count(), 0);
  assert.deepEqual(errors, []);
  await browser.close(); server.close(); console.log('كل الاختبارات نجحت');
})().catch(e => { console.error(e); process.exit(1); });
