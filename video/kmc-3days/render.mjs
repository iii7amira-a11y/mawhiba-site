// Renders index.html → kmc-3days.mp4 (1080×1920, 30fps, H.264 + AAC)
import { createRequire } from 'module';
import { spawn } from 'child_process';
import path from 'path';
const { chromium } = createRequire(import.meta.url)('playwright');
const FPS = 30, OUT = process.argv[2] || 'kmc-3days.mp4';
const ff = spawn('ffmpeg', ['-y', '-hide_banner', '-loglevel', 'error',
  '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
  '-i', 'music.wav', '-map', '0:v', '-map', '1:a',
  '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', '-profile:v', 'high',
  '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', OUT], { stdio: ['pipe', 'inherit', 'inherit'] });
const b = await chromium.launch();
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
p.on('pageerror', e => console.log('ERR', e.message));
await p.goto('file://' + path.resolve('index.html'));
await p.evaluate(() => window.ready);
const DUR = await p.evaluate(() => window.DURATION);
const total = Math.round(FPS * DUR);
for (let f = 0; f < total; f++) {
  await p.evaluate(t => window.renderAt(t), f / FPS);
  const buf = await p.screenshot({ type: 'jpeg', quality: 95 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  if (f % 150 === 0) console.log(`frame ${f}/${total}`);
}
ff.stdin.end(); await b.close();
await new Promise(r => ff.on('close', r));
console.log('done', OUT);
