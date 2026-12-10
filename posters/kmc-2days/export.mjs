import { createRequire } from 'module';
import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch();
const url = v => 'file://' + path.resolve('poster.html') + '?v=' + v;
// A4: PNG @2x + print PDF
let p = await b.newPage({ viewport: { width: 794, height: 1123 }, deviceScaleFactor: 2 });
p.on('pageerror', e => console.log('ERR', e.message)); p.on('console', m => console.log('console', m.text()));
await p.goto(url('a4')); await p.evaluate(() => window.ready);
await p.screenshot({ path: 'kmc-2days-a4.png' });
await p.pdf({ path: 'kmc-2days-a4.pdf', format: 'A4', printBackground: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
// Story: exact 1080×1920
p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto(url('story')); await p.evaluate(() => window.ready);
await p.screenshot({ path: 'kmc-2days-story.png' });
await b.close(); console.log('ok');
