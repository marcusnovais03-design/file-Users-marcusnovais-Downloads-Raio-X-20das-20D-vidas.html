import json,sys
anon=len(sys.argv)>1
alpha=True
rows=json.load(open('bbdc4-fechamentos.json'))
W,H=1080,1080
L,R,T,B=110,1030,300,880   # plot area
ymin,ymax=10,25
n=len(rows)
X=lambda i:L+(R-L)*i/(n-1)
Y=lambda v:B-(B-T)*(v-ymin)/(ymax-ymin)
pts=" ".join(f"{X(i):.1f},{Y(v):.1f}" for i,(d,v) in enumerate(rows))
ip=max(range(n),key=lambda i:rows[i][1])
im=min(range(ip,n),key=lambda i:rows[i][1])
pk,mn=rows[ip][1],rows[im][1]
pct=(mn/pk-1)*100
br=lambda v:f"{v:.2f}".replace('.',',')
mes=['','jan','fev','mar','abr','mai','jun','jul','ago','set','out','nov','dez']
dt=lambda s:f"{int(s[8:])}/{mes[int(s[5:7])]}"
px,py,mx,my=X(ip),Y(pk),X(im),Y(mn)
grid="".join(f'<line x1="{L}" x2="{R}" y1="{Y(v)}" y2="{Y(v)}" class="g"/><text x="{L-22}" y="{Y(v)+12}" class="ax" text-anchor="end">{v}</text>' for v in (10,15,20,25))
ticks=""
for i,(d,v) in enumerate(rows):
    if d[8:]<= '03' and (i==0 or rows[i-1][0][5:7]!=d[5:7]) and d[5:7] in ('07','08','09','10','11','12'):
        ticks+=f'<text x="{X(i)}" y="{B+52}" class="ax" text-anchor="middle">{mes[int(d[5:7])]}</text>'
area=f"{L},{B} {pts} {R},{B}"
midx,midy=(px+mx)/2,(py+my)/2
html=f'''<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:M;font-weight:800;src:url(fonts/montserrat-latin-800-normal.woff2)}}
*{{margin:0;padding:0}} body{{width:{W}px;height:{H}px;background:rgba(22,24,28,.80);border-radius:40px;font-family:M,sans-serif;color:#fff;overflow:hidden}}
.g{{stroke:#2e3238;stroke-width:2}} .ax{{fill:#8a9099;font-size:30px;font-weight:700}}
</style>
<div style="position:absolute;left:70px;top:64px">
 <div style="font-size:30px;font-weight:800;color:#f7932b;letter-spacing:2px">{'AÇÃO NA BOLSA · ÚLTIMOS 6 MESES' if anon else 'BBDC4 · ÚLTIMOS 6 MESES'}</div>
 <div style="font-size:66px;font-weight:800;margin-top:14px">{'Pico ao fundo em 28 dias' if anon else 'Bradesco PN'}</div>
 <div style="font-size:30px;font-weight:700;color:#8a9099;margin-top:10px">Preço de fechamento (R$)</div>
</div>
<svg width="{W}" height="{H}" style="position:absolute;inset:0">
<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8776b" stop-opacity=".35"/><stop offset="1" stop-color="#e8776b" stop-opacity="0"/></linearGradient></defs>
{grid}{ticks}
<polygon points="{area}" fill="url(#a)"/>
<polyline points="{pts}" fill="none" stroke="#e8776b" stroke-width="5" stroke-linejoin="round"/>
<line x1="{px}" y1="{py}" x2="{mx}" y2="{my}" stroke="#f7932b" stroke-width="5" stroke-dasharray="14 10"/>
<circle cx="{px}" cy="{py}" r="12" fill="#fff" stroke="#f7932b" stroke-width="5"/>
<circle cx="{mx}" cy="{my}" r="12" fill="#fff" stroke="#f7932b" stroke-width="5"/>
<text x="{px-20}" y="{py-30}" text-anchor="end" font-size="32" font-weight="800" fill="#fff">Pico R$ {br(pk)}</text>
<text x="{px-20}" y="{py+4}" text-anchor="end" font-size="26" font-weight="700" fill="#8a9099">{dt(rows[ip][0])}</text>
<text x="{mx-24}" y="{my+56}" text-anchor="end" font-size="32" font-weight="800" fill="#fff">Mínima R$ {br(mn)}</text>
<text x="{mx-24}" y="{my+90}" text-anchor="end" font-size="26" font-weight="700" fill="#8a9099">{dt(rows[im][0])}</text>
<g transform="translate({midx+40},{midy-10})"><rect x="0" y="-48" width="210" height="90" rx="20" fill="#f7932b"/>
<text x="105" y="18" text-anchor="middle" font-size="56" font-weight="800" fill="#16181c">{f"{pct:.0f}".replace("-","−")}%</text></g>
</svg>
<div style="position:absolute;left:70px;right:70px;bottom:40px;display:flex;justify-content:space-between;font-size:22px;font-weight:700;color:#6c727b">
<span>Fonte: B3 · Não é recomendação de investimento</span><span>Marcus Novais | CFP®</span></div>
'''
open('grafico-sem-nome.html' if anon else 'grafico.html','w').write(html)
print(rows[ip],rows[im],round(pct,2))
