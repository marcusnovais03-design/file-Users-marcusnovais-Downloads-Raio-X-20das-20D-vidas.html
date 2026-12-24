const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/slides.html');await p.waitForTimeout(1200);
for (let i=0;i<7;i++){await p.evaluate(i=>show(i),i);await p.waitForTimeout(150);await p.screenshot({path:`out/slide-${String(i+1).padStart(2,'0')}.png`});}
await b.close();})();
