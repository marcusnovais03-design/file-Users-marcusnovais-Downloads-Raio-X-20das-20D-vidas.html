// Gera overlays transparentes (Playwright) e compõe sobre o vídeo: out/slide-NN.mp4 + out/slide-NN.png
// Uso: NODE_PATH=/opt/node-tools/node_modules node render.mjs <video>
import { createRequire } from 'module'; import { execFileSync } from 'child_process';
import { fileURLToPath } from 'url'; import path from 'path'; import fs from 'fs';
const require = createRequire(import.meta.url); const { chromium } = require('playwright');
const dir = path.dirname(fileURLToPath(import.meta.url)); const out = path.join(dir,'out'); fs.mkdirSync(out,{recursive:true});
const video = process.argv[2] || path.join(dir,'video.mov');
const b = await chromium.launch(); const p = await b.newPage({ viewport:{width:1080,height:1350} });
await p.goto('file://'+path.join(dir,'slides.html')); await p.evaluate(()=>document.fonts.ready);
const n = await p.evaluate(()=>document.querySelectorAll('.slide').length);
const bg = path.join(out,'bg.mp4');
execFileSync('ffmpeg',['-y','-loglevel','error','-i',video,'-an','-vf','scale=1080:-2,crop=1080:1350:0:300,fps=30','-c:v','libx264','-crf','17','-pix_fmt','yuv420p',bg]);
for (let i=0;i<n;i++){ const k=String(i+1).padStart(2,'0'); await p.evaluate(i=>show(i),i);
  const ov=path.join(out,`ov-${k}.png`); await p.locator('.slide.on').screenshot({path:ov,omitBackground:true});
  execFileSync('ffmpeg',['-y','-loglevel','error','-i',bg,'-i',ov,'-filter_complex','[0][1]overlay=0:0','-c:v','libx264','-crf','17','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',path.join(out,`slide-${k}.mp4`)]);
  execFileSync('ffmpeg',['-y','-loglevel','error','-ss','1','-i',path.join(out,`slide-${k}.mp4`),'-frames:v','1',path.join(out,`slide-${k}.png`)]);
  fs.unlinkSync(ov); console.log('ok',k); }
fs.unlinkSync(bg); await b.close();
