const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/post.html');await p.waitForTimeout(1200);
await p.screenshot({path:'out/post.png'});await b.close();})();
