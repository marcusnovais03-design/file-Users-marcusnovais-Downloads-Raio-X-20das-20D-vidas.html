const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
await p.goto('file://'+process.cwd()+'/grafico-sem-nome.html');await p.waitForTimeout(400);
await p.screenshot({path:'grafico-sem-nome.png'});await b.close();})();
