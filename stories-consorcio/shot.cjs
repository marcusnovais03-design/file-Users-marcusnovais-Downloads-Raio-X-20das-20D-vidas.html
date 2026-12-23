const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/stories.html');await p.waitForTimeout(1200);
for (let i=0;i<2;i++){await p.evaluate(i=>show(i),i);await p.waitForTimeout(150);await p.screenshot({path:`out/slide-${i+1}.png`});}
await b.close();})();
