// Usage: node scripts/shot.mjs <url> <out.png> [js-to-run-before-shot]
import { chromium } from 'playwright-core';
const [url, out, js] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome' });
const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2 });
const errs = [];
p.on('pageerror', e => errs.push(e.message));
p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
await p.goto(url, { waitUntil: 'networkidle' });
if (js) { await p.evaluate(js); await p.waitForTimeout(600); }
await p.screenshot({ path: out });
if (errs.length) console.log('ERRORS:', errs.join('\n'));
await b.close();
