# Gera relatorio.html com os dados reais dos fundos (CVM Dados Abertos + BCB).
CDI=14.072
WA="https://wa.me/5511974800077?text=Ol%C3%A1%2C%20Marcus%21%20Recebi%20o%20relat%C3%B3rio%20dos%20fundos%20e%20quero%20uma%20an%C3%A1lise%20da%20minha%20carteira."
FONTE="Fontes: CVM – Dados Abertos (cadastro de fundos, informe diário e lâminas), cotas de 04/12/2025 a 03/12/2026; Banco Central do Brasil (CDI, série 12). Taxa de administração conforme lâmina/regulamento."
# banco, cor fundo, cor texto, nome, CNPJ, PL (bi), taxa, retorno 12m (%)
F=[("Banco do Brasil","#f8d117","#1b3a8c","BB Renda Fixa Curto Prazo Automático FIC FIF","42.592.315/0001-15",187.909,"até 4%",10.698),
("Banco do Brasil","#f8d117","#1b3a8c","BB Renda Fixa Referenciado DI Plus Ágil FIC FIF","05.943.661/0001-74",40.994,"1%",12.957),
("Itaú","#ec7000","#0b1f4b","Itaú PP Renda Fixa Simples FIF CIC","03.187.084/0001-02",3.328,"1,75%",11.997),
("Itaú","#ec7000","#0b1f4b","Master FIF CIC RF Referenciado DI","03.515.596/0001-50",2.852,"1%",13.115),
("Bradesco","#c8104e","#fff","Bradesco FIF CIC RF Referenciada DI Safira","04.237.569/0001-26",12.608,"1,20%",12.665),
("Bradesco","#c8104e","#fff","Bradesco FIF CIC Renda Fixa Simples Automático","07.667.259/0001-30",3.278,"1,50%",11.292),
("Santander","#e30613","#fff","Santander Master Renda Fixa Referenciado DI CIC FIF","02.367.527/0001-84",3.144,"1%",13.172),
("Santander","#e30613","#fff","Santander Centrum Renda Fixa Referenciado DI CIC FIF","02.543.811/0001-64",0.623,"1,75%",12.291)]
br=lambda x,d=2:f"{x:,.{d}f}".replace(",","X").replace(".",",").replace("X",".")
pl=lambda v: f"R$ {br(v,1)} bi" if v>=1 else f"R$ {round(v*1000)} mi"
pc=lambda r: r/CDI*100
tot=sum(f[5] for f in F); perda=sum(f[5]*(CDI-f[7])/100 for f in F)
rows=""
for b,bg,fg,n,c,p,t,r in sorted(F,key=lambda f:f[7]):
    rows+=f'<tr><td><span class="dot" style="background:{bg}"></span><b>{b}</b></td><td><b>{n}</b><br><small>CNPJ {c}</small></td><td>{pl(p)}</td><td>{t}</td><td>{br(r)}%</td><td><div class="mini"><i style="width:{pc(r):.0f}%"></i></div><b>{pc(r):.0f}%</b></td><td class="neg">R$ {br(100000*(CDI-r)/100,0)}</td></tr>'
cards=""
for b,bg,fg,n,c,p,t,r in F:
    cards+=f'<div class="card" style="background:{bg};color:{fg}"><small>{b}</small><h4>{n}</h4><div class="kv"><div><span>Patrimônio</span><b>{pl(p)}</b></div><div><span>Taxa adm.</span><b>{t}</b></div><div><span>% do CDI</span><b>{pc(r):.0f}%</b></div></div><div class="bar" style="border-color:{fg}"><i style="width:{pc(r):.0f}%;background:{fg}"></i></div></div>'
foot=lambda n,dark=False: f'<div class="foot"{" style=\"opacity:.85\"" if dark else ""}><div class="src">{FONTE}</div><div class="fl"><span>Marcus Novais | Planejador Financeiro, CFP®</span><span>{n}</span></div></div>'
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Relatório fundos de banco</title><style>
@page {{ size:A4; margin:0; }}
*{{box-sizing:border-box;margin:0;padding:0}} body{{font-family:Inter,sans-serif;color:#141414}}
.pg{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;padding:22mm 18mm 20mm;background:#fff}}
.dark{{background:#0e0e0e;color:#fff}} .ph>img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}} .ph .dim{{position:absolute;inset:0;background:rgba(0,0,0,.68)}}
.tag{{font-weight:900;font-size:10pt;letter-spacing:.16em;text-transform:uppercase;color:#b8901a}} .dark .tag{{color:#f3d46e}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-.04em;line-height:1.02;font-size:34pt;margin-top:6px}}
h2{{font-family:"Inter Display",Inter,sans-serif;font-weight:900;text-transform:uppercase;letter-spacing:-.03em;font-size:22pt;line-height:1.05;margin-top:4px}}
p{{font-size:12.5pt;line-height:1.55;margin-top:14px}} .y{{color:#f3d46e;background:#000;padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
.hl{{background:#f3d46e;padding:0 .15em}}
.btm{{position:absolute;left:18mm;right:18mm;bottom:34mm}}
.foot{{position:absolute;left:18mm;right:18mm;bottom:8mm;font-size:8pt}} .foot .src{{font-size:6.8pt;line-height:1.4;opacity:.6;margin-bottom:2.5mm;font-weight:500}} .foot .fl{{display:flex;justify-content:space-between;font-weight:700;opacity:.7}}
.kpis{{display:flex;gap:6mm;margin-top:10mm}} .kpi{{flex:1;border-top:3px solid #141414;padding-top:4mm}} .kpi b{{display:block;font-family:"Inter Display",Inter;font-weight:900;font-size:24pt;letter-spacing:-.03em}} .kpi span{{font-size:9pt;font-weight:700;text-transform:uppercase;letter-spacing:.08em;opacity:.7}}
table{{width:100%;border-collapse:collapse;margin-top:8mm;font-size:9.5pt}} th{{text-align:left;font-size:7.5pt;text-transform:uppercase;letter-spacing:.08em;border-bottom:2px solid #141414;padding:6px 4px}} td{{padding:11px 4px;border-bottom:1px solid #ddd;vertical-align:middle;line-height:1.3}} td small{{font-size:7pt;opacity:.6}}
.dot{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px}} .neg{{color:#c0261b;font-weight:800}}
.mini{{display:inline-block;width:34px;height:8px;border:1px solid #141414;margin-right:5px;vertical-align:middle;position:relative}} .mini i{{position:absolute;left:0;top:0;bottom:0;background:#141414}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:8mm}} .card{{padding:6mm 5mm;}} .card small{{font-size:7.5pt;font-weight:900;letter-spacing:.12em;text-transform:uppercase;opacity:.85}} .card h4{{font-family:"Inter Display",Inter;font-weight:900;text-transform:uppercase;font-size:10.5pt;line-height:1.15;margin-top:2px;min-height:2.3em}}
.kv{{display:flex;gap:3mm;margin-top:3mm}} .kv div{{flex:1}} .kv span{{display:block;font-size:6.5pt;font-weight:800;text-transform:uppercase;letter-spacing:.08em;opacity:.8}} .kv b{{font-family:"Inter Display",Inter;font-weight:900;font-size:13pt;white-space:nowrap}}
.bar{{height:9px;border:2px solid;margin-top:3mm;position:relative}} .bar i{{position:absolute;left:0;top:0;bottom:0}}
.chk div{{display:flex;gap:4mm;font-size:14pt;font-weight:600;margin-top:6mm;line-height:1.35}} .chk div::before{{content:"";flex:0 0 7mm;height:7mm;border:2.5px solid #141414}}
.alt{{margin-top:6mm}} .alt div{{border-left:4px solid #f3d46e;padding:3mm 0 3mm 4mm;margin-top:6mm;font-size:12.5pt;line-height:1.45}} .alt b{{font-weight:900}}
.wa{{display:inline-block;margin-top:9mm;background:#25d366;color:#0b1f12;font-family:"Inter Display",Inter;font-weight:900;font-size:17pt;text-transform:uppercase;letter-spacing:-.01em;padding:5mm 9mm;text-decoration:none}} .wa-sub{{font-size:10pt;margin-top:3mm;opacity:.8}}
.note{{font-size:7.5pt;line-height:1.45;opacity:.65;margin-top:6mm}}
</style></head><body>
<section class="pg dark ph"><img src="img/capa.jpg" style="object-position:50% 30%"><div class="dim"></div>
<div class="btm"><div class="tag">Relatório exclusivo · Dezembro de 2026</div><h1 style="font-size:40pt">Fundos de banco que <span class="y">rendem menos que o CDI</span></h1><p style="font-size:13pt">Taxa de administração, patrimônio e retorno em 12 meses de 8 fundos de Banco do Brasil, Itaú, Bradesco e Santander, que somam <b>R$ {br(tot,1)} bilhões.</b></p></div>
{foot(1,True)}</section>

<section class="pg"><div class="tag">Antes de começar</div><h2>A régua: o CDI</h2>
<p>O CDI é a referência mínima de qualquer aplicação conservadora. Um fundo DI ou de renda fixa simples que rende abaixo dele está entregando menos do que você conseguiria em opções simples, com a mesma segurança e liquidez.</p>
<div class="kpis"><div class="kpi"><span>CDI em 12 meses</span><b>{br(CDI)}%</b></div><div class="kpi"><span>Patrimônio nos 8 fundos</span><b>R$ {br(tot,1)} bi</b></div><div class="kpi"><span>Deixaram de render</span><b>≈ R$ {br(perda,1)} bi</b></div></div>
<h2 style="margin-top:14mm;font-size:16pt">Por que um fundo rende abaixo do CDI?</h2>
<p><b>1. Taxa de administração.</b> Ela é cobrada todo dia, sobre todo o seu dinheiro, e sai direto da cota. Em um fundo DI, uma taxa de 1% ao ano já leva embora perto de 7% do que o CDI pagaria.</p>
<p><b>2. Despesas e gestão.</b> Custos do fundo e a forma de investir o caixa também reduzem o resultado.</p>
<p><b>3. Inércia.</b> Muitos desses fundos recebem dinheiro de forma automática, como aplicação do saldo da conta ou cofrinhos de app. Quem está lá dentro raramente compara.</p>
<p class="note">CDI acumulado de 05/12/2025 a 03/12/2026. "Deixaram de render" = patrimônio × diferença entre o CDI e o retorno de cada fundo em 12 meses.</p>
{foot(2)}</section>

<section class="pg"><div class="tag">Os números</div><h2>Os 8 fundos, do pior para o melhor</h2>
<p>Retorno das cotas de 04/12/2025 a 03/12/2026, comparado ao CDI do mesmo período. A última coluna mostra quanto cada R$ 100 mil aplicados deixou de render em relação ao CDI.</p>
<table><tr><th>Banco</th><th>Fundo</th><th>Patrimônio</th><th>Taxa adm.</th><th>Retorno 12m</th><th>% do CDI</th><th>Perda / R$ 100 mil</th></tr>{rows}</table>
<p class="note">Patrimônio em 03/12/2026. Retorno calculado pela variação da cota informada à CVM, já líquido de taxas e antes do imposto de renda.</p>
{foot(3)}</section>

<section class="pg"><div class="tag">Banco a banco</div><h2>Taxa, tamanho e quanto falta para o CDI</h2>
<div class="grid">{cards}</div><p class="note">A barra cheia representa 100% do CDI.</p>
{foot(4)}</section>

<section class="pg"><div class="tag">Confira no app do seu banco</div><h2>O seu fundo passa neste teste?</h2>
<div class="chk"><div>A taxa de administração é maior que 0,5% ao ano?</div><div>Rendeu menos de 95% do CDI nos últimos 12 meses?</div><div>Você nem lembra quando aplicou nele?</div><div>O dinheiro entrou por aplicação automática ou cofrinho do app?</div></div>
<p style="margin-top:8mm;font-size:12pt"><span class="hl"><b>Marcou um ou mais? Você pode estar pagando para perder.</b></span></p>
<h2 style="margin-top:14mm;font-size:16pt">Onde olhar</h2>
<div class="alt"><div><b>Lâmina do fundo:</b> no app ou site do banco, procure "lâmina" ou "informações do fundo". Lá estão a taxa de administração e a rentabilidade comparada ao CDI.</div>
<div><b>Extrato trimestral da CVM 179:</b> mostra quanto o banco recebeu pelos seus investimentos.</div>
<div><b>Consulta pelo CNPJ:</b> com o CNPJ do fundo, dá para conferir tudo no site da CVM.</div></div>
{foot(5)}</section>

<section class="pg dark ph"><img src="img/fim.jpg" style="object-position:50% 25%"><div class="dim"></div>
<div class="btm"><div class="tag">Próximo passo</div><h1>Quer uma <span class="y">análise da sua carteira?</span></h1>
<p style="font-size:13pt">Eu olho os seus investimentos, mostro quanto você paga de taxa, quanto está deixando de ganhar e o que dá para fazer diferente.</p>
<a class="wa" href="{WA}">Fale comigo no WhatsApp &rarr;</a><div class="wa-sub">Clique no botão e a conversa abre direto no meu WhatsApp Business: (11) 97480-0077.</div>
<p class="note" style="opacity:.6">Material informativo, sem recomendação de investimento. Rentabilidade passada não garante resultado futuro.</p></div>
{foot(6,True)}</section>
</body></html>'''
open('relatorio.html','w').write(html)
print(round(tot,2),round(perda,2))
