const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/frase.html');await p.waitForTimeout(500);
const fps=15,dur=9;
for(let f=0;f<fps*dur;f++){await p.evaluate(t=>at(t),f/fps);await p.screenshot({path:`frames/f${String(f).padStart(4,'0')}.png`});}
await b.close();})();
