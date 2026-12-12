css='''@font-face{font-family:M;font-weight:700;src:url(fonts/montserrat-latin-700-normal.woff2)}
@font-face{font-family:M;font-weight:800;src:url(fonts/montserrat-latin-800-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box} body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:M,sans-serif;color:#fff;background:#000}
.bg{position:absolute;inset:0;background-size:cover}
.dim{position:absolute;inset:0}
.t{position:absolute;left:60px;right:60px;text-align:center;text-shadow:0 3px 14px rgba(0,0,0,.55)}
.w{font-weight:800;font-size:68px;line-height:1.15}
.o{color:#f7932b;font-weight:800;font-size:64px;line-height:1.15;margin-top:22px}
.s{font-weight:700;font-size:42px;line-height:1.3;color:rgba(255,255,255,.92)}
.li{font-weight:800;font-size:50px;line-height:1.25;margin-top:22px}
.li span{color:#f7932b}'''
slides={
'slide-1':('foto1-casal-deserto.jpg','center top','linear-gradient(180deg,rgba(0,0,0,.05) 0%,rgba(0,0,0,.10) 40%,rgba(0,0,0,.60) 58%,rgba(0,0,0,.65) 85%,rgba(0,0,0,.4) 100%)',
 '<div class=t style="top:1160px"><div class=w>Todo mundo fala de<br>dividendo financeiro.</div><div class=o>Quase ninguém recebe<br>o emocional.</div></div>'),
'slide-2':('foto2-tenda-cafe.jpg','30% center','linear-gradient(180deg,rgba(0,0,0,.10) 0%,rgba(0,0,0,.15) 40%,rgba(0,0,0,.68) 52%,rgba(0,0,0,.72) 100%)',
 '<div class=t style="top:1030px"><div class=s>Dividendo emocional é o que o seu<br>dinheiro vira fora do extrato:</div>'
 '<div style="margin:36px 0 40px"><div class=li><span>•</span> Viagem em casal</div><div class=li><span>•</span> Ida a um restaurante diferente</div><div class=li><span>•</span> Viagem com filhos</div></div>'
 '<div class=o>E ele também faz<br>parte do patrimônio.</div></div>'),
'slide-3':('foto3-pulo-deserto.jpg','center top','linear-gradient(180deg,rgba(0,0,0,.05) 0%,rgba(0,0,0,.10) 38%,rgba(0,0,0,.60) 55%,rgba(0,0,0,.65) 100%)',
 '<div class=t style="top:1070px"><div class=w>Empresa boa paga<br>dividendo do lucro,<br>não do capital.</div><div class=o>Com você é igual.</div>'
 '<div class=s style="margin-top:26px;font-size:36px">Construa a base primeiro.<br>Depois, separe uma parte para viver.</div></div>'),
}
for k,(img,pos,dim,body) in slides.items():
    open(k+'.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style><div class=bg style="background-image:url({img});background-position:{pos}"></div><div class=dim style="background:{dim}"></div>{body}')
