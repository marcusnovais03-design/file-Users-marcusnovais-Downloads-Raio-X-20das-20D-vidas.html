// node montar.js <pasta com tempos.json e mix.wav> <pasta dos vídeos> <saida.mp4 | --quadros>
const {chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync:ex,execFile}=require('child_process');
const [O,U,out]=process.argv.slice(2),T=JSON.parse(fs.readFileSync(O+'/tempos.json')),FPS=30,X=.4,K=4,N=Math.round(T.total*FPS);
// por fala: [vídeo, início, velocidade, altura do texto]
const C=[['IMG_5771',4.4,1,550],['IMG_3356',29.6,1,640],['IMG_5771',0,.93,610],['IMG_3356',0,1,525],['IMG_3356',36,1,650],['IMG_1561',5.6,1,1240],['IMG_7810',0,1,1260],['IMG_2196',1,1,520],['IMG_3356',9.6,1,1230],['IMG_3356',47.7,1,650],['IMG_0330',.1,.5,535],[0,0,0,535]];
const src=n=>U+'/'+fs.readdirSync(U).find(f=>f.includes(n)),HLG=['IMG_5771','IMG_7810','IMG_2196'];
const cut=k=>k==0?0:k>=11?T.total:Math.round(Math.max(T.falas[k].t-.45,T.falas[k-1].t+T.falas[k-1].d+.1)*FPS)/FPS;
const run=a=>new Promise((r,j)=>execFile('ffmpeg',['-y','-loglevel','error',...a],(e,_,s)=>e?j(s||e):r()));
(async()=>{
 const V=C.slice(0,11);let i=0;const job=async()=>{while(i<V.length){const k=i++,[n,s,v]=V[k],d=cut(k+1)-cut(k)+(k<10?X:0);
  const cor=HLG.includes(n)?'zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,':'';
  const id=JSON.stringify([V[k],d]),m=`${O}/c${k}.txt`;if(fs.existsSync(m)&&fs.readFileSync(m,'utf8')==id)continue; // já tratado
  await run(['-threads','2','-ss',s,'-i',src(n),'-t',d.toFixed(3),'-an','-vf',`setpts=(PTS-STARTPTS)/${v},fps=${FPS},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,${cor}eq=contrast=1.04:saturation=.94:brightness=-.015,colorbalance=rm=.03:bm=-.035:rh=.025:bh=-.04,tpad=stop_mode=clone:stop_duration=1,format=yuv420p`,'-c:v','libx264','-crf','14','-preset','veryfast',`${O}/c${k}.mp4`].map(String));fs.writeFileSync(m,id)}};
 await Promise.all([job(),job()]);
 let fc='',p='0:v';for(let k=1;k<11;k++){fc+=`[${p}][${k}:v]xfade=duration=${X}:offset=${cut(k).toFixed(3)}[x${k}];`;p='x'+k}
 await run([...V.flatMap((_,k)=>['-i',`${O}/c${k}.mp4`]),'-filter_complex',fc+`[${p}]fade=t=out:st=${(T.total-.7).toFixed(2)}:d=0.7[o]`,'-map','[o]','-r',FPS,'-t',T.total,'-c:v','libx264','-crf','14','-g',30,'-preset','veryfast',O+'/base.mp4'].map(String));
 const b=await chromium.launch(),pg=async()=>{const p=await b.newPage();p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/texto.html');await p.evaluate(([x,y])=>init(x,y),[T,C.map(c=>c[3])]);return p};
 const fr=async(p,t)=>Buffer.from((await p.evaluate(t=>frame(t),t)).split(',')[1],'base64');
 if(out=='--quadros'){const p=await pg();const ts=[...T.falas.map(f=>f.t+f.d+.05),T.total-1.5];for(let k=0;k<ts.length;k++){fs.writeFileSync(`${O}/t.png`,await fr(p,ts[k]));await run(['-ss',ts[k],'-i',O+'/base.mp4','-i',O+'/t.png','-filter_complex','overlay','-frames:v','1',`${O}/q${String(k).padStart(2,0)}.jpg`].map(String))}return b.close()}
 await Promise.all([...Array(K)].map(async(_,k)=>{const p=await pg(),a=Math.floor(N*k/K),z=Math.floor(N*(k+1)/K);
  const f=spawn('ffmpeg',['-y','-loglevel','error','-ss',a/FPS,'-i',O+'/base.mp4','-f','image2pipe','-c:v','png','-r',FPS,'-i','-','-filter_complex','[0][1]overlay=format=auto,format=yuv420p','-frames:v',z-a,'-c:v','libx264','-crf','19','-preset','fast','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${O}/p${k}.mp4`].map(String),{stdio:['pipe','inherit','inherit']});f.stdin.on('error',()=>{});
  for(let i=a;i<z;i++)if(!f.stdin.write(await fr(p,i/FPS)))await Promise.race([new Promise(r=>f.stdin.once('drain',r)),new Promise(r=>f.once('close',r))]);
  f.stdin.end();if(f.exitCode===null)await new Promise(r=>f.on('close',r))}));await b.close();
 fs.writeFileSync(O+'/l.txt',[...Array(K)].map((_,k)=>`file 'p${k}.mp4'`).join('\n'));
 for(const [a,nome] of [['mix','com-musica'],['mix_sem','sem-musica']])await run(['-f','concat','-i',O+'/l.txt','-i',`${O}/${a}.wav`,'-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out.replace('.mp4',`-${nome}.mp4`)]);
})().catch(e=>{console.error(e);process.exit(1)});
