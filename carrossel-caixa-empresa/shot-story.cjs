const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/story.html');await p.waitForTimeout(600);
await p.screenshot({path:'out/story.png'});await b.close();})();
