// node render.js <pasta com tempos.json e mix.wav> <saida.mp4> | node render.js <pasta> --quadros 1,5,20
const {chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync:ex}=require('child_process');
const [O,out,qs]=process.argv.slice(2),T=JSON.parse(fs.readFileSync(O+'/tempos.json')),FPS=30,N=Math.round(T.total*FPS),K=4;
(async()=>{const b=await chromium.launch();const pg=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/cena.html');await p.evaluate(x=>init(x),T);return p};
const fr=async(p,t)=>Buffer.from((await p.evaluate(t=>frame(t),t)).split(',')[1],'base64');
if(out==='--quadros'){const p=await pg();for(const t of qs.split(','))fs.writeFileSync(`${O}/q_${t}.jpg`,await fr(p,+t));return b.close()}
await Promise.all([...Array(K)].map(async(_,k)=>{const p=await pg(),a=Math.floor(N*k/K),z=Math.floor(N*(k+1)/K);
const f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',FPS,'-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,noise=alls=4:allf=t,format=yuv420p','-c:v','libx264','-crf','17','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${O}/p${k}.mp4`],{stdio:['pipe','inherit','inherit']});
for(let i=a;i<z;i++)if(!f.stdin.write(await fr(p,i/FPS)))await new Promise(r=>f.stdin.once('drain',r));
f.stdin.end();await new Promise(r=>f.on('close',r))}));await b.close();
fs.writeFileSync(O+'/l.txt',[...Array(K)].map((_,k)=>`file 'p${k}.mp4'`).join('\n'));
ex('ffmpeg',['-y','-loglevel','error','-f','concat','-i',O+'/l.txt','-i',O+'/mix.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],{stdio:'inherit'})})();
