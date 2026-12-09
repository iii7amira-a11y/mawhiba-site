import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
import path from 'path';
const times = process.argv.slice(2).map(Number);
const out = process.env.OUT || '/tmp/claude-0/s/053640406938/scratchpad/stills';
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('console', m => console.log('console:', m.text())); p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + path.resolve('index.html'));
await p.evaluate(() => window.ready);
for (const t of times) { await p.evaluate(t => window.renderAt(t), t); await p.screenshot({ path: `${out}/s_${t}.jpg`, quality: 80, type: 'jpeg' }); }
await b.close();
