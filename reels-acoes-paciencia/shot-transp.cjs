const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});
for (const [h,o] of [['grafico.html','grafico-bbdc4-transp.png'],['grafico-sem-nome.html','grafico-sem-nome-transp.png']]){
await p.goto('file://'+process.cwd()+'/'+h);await p.waitForTimeout(400);
await p.screenshot({path:o,omitBackground:true});}
await b.close();})();
