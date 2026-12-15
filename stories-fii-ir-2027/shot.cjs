const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/story.html');await p.waitForTimeout(400);
const r=await p.evaluate(()=>{const t=document.querySelector('.t').getBoundingClientRect();return [t.top,t.bottom]});console.log(r);
await p.screenshot({path:__dirname+'/story.png'});await b.close();})();
