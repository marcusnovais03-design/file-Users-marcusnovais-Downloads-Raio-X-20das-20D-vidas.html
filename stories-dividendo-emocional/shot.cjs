const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for (const k of ['slide-1','slide-2','slide-3']){await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForTimeout(500);await p.screenshot({path:k+'.png'});}
await b.close();})();
