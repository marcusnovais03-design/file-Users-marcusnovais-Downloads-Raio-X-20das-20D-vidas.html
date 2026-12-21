// Gera o MP4 vertical (1080x1920, 30 fps) a partir de index.html.
// Uso: node gravar.js [saida.mp4]
const {chromium} = require('playwright');
const {spawn} = require('child_process');
const path = require('path');
(async () => {
  const out = process.argv[2] || path.join(__dirname, 'compromissada-vs-cdb.mp4');
  const FPS = 30;
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1920}});
  await p.goto('file://' + path.join(__dirname, 'index.html') + '?rec');
  await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => TOTAL);
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'medium', '-movflags', '+faststart', out],
    {stdio: ['pipe', 'ignore', 'inherit']});
  const n = Math.round(total * FPS);
  for (let i = 0; i <= n; i++) {
    await p.evaluate(t => render(t), i / FPS);
    ff.stdin.write(await p.screenshot({type: 'png'}));
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await b.close();
  console.log('ok', out);
})();
