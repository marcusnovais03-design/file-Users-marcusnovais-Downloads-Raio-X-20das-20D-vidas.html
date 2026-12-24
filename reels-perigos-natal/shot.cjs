const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/overlay.html');await p.waitForTimeout(1200);
await p.screenshot({path:'out/overlay.png',omitBackground:true});await b.close();})();
