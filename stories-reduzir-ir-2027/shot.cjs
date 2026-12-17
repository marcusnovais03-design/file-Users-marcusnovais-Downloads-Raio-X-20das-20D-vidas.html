const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/stories.html');await p.waitForTimeout(400);
for(let i=0;i<3;i++){await p.evaluate(i=>show(i),i);await p.waitForTimeout(200);
console.log(await p.evaluate(()=>{const t=document.querySelector('.s.on .t').getBoundingClientRect();return [t.top,t.bottom]}));
await p.screenshot({path:__dirname+`/slide-${i+1}.png`});}
await b.close();})();
