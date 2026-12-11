import json
rows=json.load(open('../reels-acoes-paciencia/bbdc4-fechamentos.json'))
W,H=960,470
L,R,T,B=70,930,40,400
ymin,ymax=10,25
n=len(rows)
X=lambda i:L+(R-L)*i/(n-1)
Y=lambda v:B-(B-T)*(v-ymin)/(ymax-ymin)
pts=" ".join(f"{X(i):.1f},{Y(v):.1f}" for i,(d,v) in enumerate(rows))
ip=max(range(n),key=lambda i:rows[i][1]); im=min(range(ip,n),key=lambda i:rows[i][1])
pk,mn=rows[ip][1],rows[im][1]; pct=(mn/pk-1)*100
br=lambda v:f"{v:.2f}".replace('.',',')
mes=['','jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez']
px,py,mx,my=X(ip),Y(pk),X(im),Y(mn)
grid="".join(f'<line x1="{L}" x2="{R}" y1="{Y(v)}" y2="{Y(v)}" stroke="rgba(255,255,255,.15)" stroke-width="2"/><text x="{L-16}" y="{Y(v)+9}" class="ax" text-anchor="end">{v}</text>' for v in (10,15,20,25))
ticks="".join(f'<text x="{X(i)}" y="{B+44}" class="ax" text-anchor="middle">{mes[int(d[5:7])]}</text>' for i,(d,v) in enumerate(rows) if i>0 and rows[i-1][0][5:7]!=d[5:7])
svg=f'''<svg width="{W}" height="{H}">
<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8776b" stop-opacity=".35"/><stop offset="1" stop-color="#e8776b" stop-opacity="0"/></linearGradient></defs>
{grid}{ticks}<polygon points="{L},{B} {pts} {R},{B}" fill="url(#a)"/>
<polyline points="{pts}" fill="none" stroke="#e8776b" stroke-width="5" stroke-linejoin="round"/>
<line x1="{px}" y1="{py}" x2="{mx}" y2="{my}" stroke="#f7932b" stroke-width="5" stroke-dasharray="14 10"/>
<circle cx="{px}" cy="{py}" r="11" fill="#fff" stroke="#f7932b" stroke-width="5"/><circle cx="{mx}" cy="{my}" r="11" fill="#fff" stroke="#f7932b" stroke-width="5"/>
<text x="{px-20}" y="{py+8}" text-anchor="end" font-size="28" font-weight="800" fill="#fff">R$ {br(pk)}</text>
<text x="{mx-22}" y="{my+12}" text-anchor="end" font-size="28" font-weight="800" fill="#fff">R$ {br(mn)}</text>
<g transform="translate({(px+mx)/2+36},{(py+my)/2-10})"><rect x="0" y="-40" width="176" height="76" rx="18" fill="#f7932b"/>
<text x="88" y="15" text-anchor="middle" font-size="48" font-weight="800" fill="#16181c">{f"{pct:.0f}".replace("-","−")}%</text></g></svg>'''
html=f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:M;font-weight:800;src:url(fonts/montserrat-latin-800-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M,sans-serif;color:#fff;background:#000}}
.bg{{position:absolute;inset:0;background:url(../banco-de-imagens/03-pensativo-tablet.jpg) center top/cover}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.45) 0%,rgba(0,0,0,.30) 28%,rgba(0,0,0,.80) 48%,rgba(0,0,0,.85) 100%)}}
.ax{{fill:rgba(255,255,255,.6);font-size:26px;font-weight:700}}
.sh{{text-shadow:0 3px 14px rgba(0,0,0,.55)}}
</style>
<div class=bg></div><div class=dim></div>
<div style="position:absolute;left:60px;right:60px;top:240px;text-align:center" class=sh>
 <div style="font-size:30px;font-weight:800;color:#f7932b;letter-spacing:3px">BRADESCO · BBDC4</div></div>
<div style="position:absolute;left:50px;right:50px;top:880px;text-align:center" class=sh>
 <div style="font-size:64px;font-weight:800;line-height:1.15">Muita gente vai vender<br>pelo preço.</div>
 <div style="font-size:56px;font-weight:800;line-height:1.2;color:#f7932b;margin-top:18px">E não pelo fundamento.</div>
</div>
<div style="position:absolute;left:60px;right:60px;top:1170px;text-align:center;font-size:26px;font-weight:700;color:rgba(255,255,255,.7)">Bradesco PN · últimos 6 meses · −40% em 28 dias</div><div style="position:absolute;left:60px;top:1215px">{svg}</div>
<div style="position:absolute;left:50px;right:50px;top:1690px;text-align:center" class=sh>
 <div style="font-size:40px;font-weight:700">Me manda <span style="color:#f7932b;font-weight:800">AÇÕES</span> no direct 📩</div>
 <div style="font-size:22px;font-weight:700;color:rgba(255,255,255,.55);margin-top:22px">Fonte: B3 · Conteúdo educativo, não é recomendação</div>
</div>'''
open('story.html','w').write(html)
