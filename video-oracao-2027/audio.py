"""Narração + trilha sintetizada. Uso: python3 audio.py <gravação tratada.wav | pasta com modelos Kokoro> <pasta de saída>"""
import sys, json, numpy as np, soundfile as sf
M, O = sys.argv[1:3]; SR = 48000
GRAV = M.endswith('.wav')
if GRAV: G, _ = sf.read(M)
else:
    from kokoro_onnx import Kokoro
    k = Kokoro(f'{M}/kokoro-v1.0.onnx', f'{M}/voices-v1.0.bin')
# início e fim de cada fala na gravação
TR = [(3.93, 5.98), (6.5, 9.98), (10.5, 13.5), (14.05, 16.65), (17.2, 19.92), (20.38, 23.27), (24.33, 28.35), (28.36, 29.95), (30.82, 34.42), (34.44, 36.22), (36.7, 39.72), (39.98, 43.07)]
def rms(x): b = x[:len(x)//960*960].reshape(-1, 960); e = np.sqrt((b**2).mean(1)); return np.sqrt((e[e > .15*e.max()]**2).mean())
# (fala, texto na tela, pausa depois). *palavra* = destaque dourado, | = quebra de linha
L = [("O que eu espero de dois mil e vinte e sete?", "O que eu espero|de *2027*?", .9),
 ("Minha oração está em Provérbios trinta, versículos sete a nove.", "Minha oração está em|*Provérbios 30:7-9*", .9),
 ("Senhor, só te peço duas coisas nesta vida.", "Senhor, só te peço|*duas coisas*|nessa vida:", .9),
 ("Que eu viva longe da mentira e da falsidade.", "Que eu viva longe|da *mentira*|e da *falsidade*,", .7),
 ("E que eu não tenha nem de menos, nem de mais.", "e que eu não tenha|nem de *menos*,|nem de *mais*.", .7),
 ("Dá-me apenas o necessário para cada dia.", "Dá-me apenas|o *necessário*|para cada dia.", 1.3),
 ("Porque, com dinheiro sobrando, posso achar que não preciso de ti,", "Porque, com|dinheiro sobrando,|posso achar que|*não preciso de ti*", .3),
 ("e esquecer quem tu és.", "e esquecer|*quem tu és*.", .9),
 ("E na falta dele, posso acabar me desviando do caminho,", "E, na falta dele,|posso acabar|*me desviando*|do caminho,", .3),
 ("e envergonhando o teu nome.", "e envergonhando|o *teu nome*.", 1.5),
 ("Que em dois mil e vinte e sete não me falte o pão.", "Que em *2027*|não me falte|o *pão*.", .6),
 ("E que eu nunca me esqueça de Deus.", "E que eu nunca|me esqueça|de *Deus*.", 1.0)]
t = 1.0; ev = []; parts = []
if GRAV: alvo = np.median([rms(G[int(s*SR):int(e*SR)]) for s, e in TR])
for n, (fala, tela, pausa) in enumerate(L):
    if GRAV:
        s, e = TR[n]; a = G[int(s*SR):int(e*SR)].copy(); f = int(.025*SR)
        a[:f] *= np.linspace(0, 1, f); a[-f:] *= np.linspace(1, 0, f)
        a *= np.clip(alvo/rms(a), .7, 1.5)
        if n in (6, 8): pausa = .12  # frase contínua na gravação
    else:
        a, sr = k.create(fala, voice='pm_alex', speed=.88, lang='pt-br')
        i = np.where(abs(a) > .01 * abs(a).max())[0]; a = a[max(i[0]-400, 0):i[-1]+2000]
        a = np.interp(np.arange(len(a)*2)/2, np.arange(len(a)), a)
    d = len(a)/SR; parts.append((t, a)); ev.append(dict(t=round(t, 3), d=round(d, 3), pausa=pausa, txt=tela, fala=fala)); t += d + pausa
end = t; TOTAL = round(t + 5.0, 1); N = int(TOTAL*SR)
v = np.zeros(N)
for s, a in parts: i = int(s*SR); v[i:i+len(a)] += a
v *= .85/abs(v).max()
# trilha: Ré maior, D - A/C# - Bm - G; notas tipo piano suave + cordas
rng = np.random.default_rng(3); mus = np.zeros((N, 2)); bar = 4.8
CH = [(38, [62, 66, 69, 74]), (37, [61, 64, 69, 73]), (35, [59, 62, 66, 71]), (31, [59, 62, 67, 71])]
hz = lambda m: 440*2**((m-69)/12)
def add(s, x, pan):
    i = int(s*SR); x = x[:max(0, N-i)]; mus[i:i+len(x), 0] += x*(1-pan); mus[i:i+len(x), 1] += x*pan
for b in range(int(TOTAL/bar)+1):
    bass, ch = CH[b % 4]; s = b*bar; grow = .45 + .55*min(1, s/TOTAL*1.3)
    n = int((bar+2.5)*SR); x = np.arange(n)/SR
    env = np.minimum(1, x/1.8)*np.minimum(1, (x[-1]-x)/2.5)
    for m in [bass, bass+12] + ch:
        for det, pan in ((.9985, .25), (1.0015, .75)):
            f = hz(m)*det; w = sum(np.sin(2*np.pi*f*h*x+rng.random()*6)/h**2.2 for h in (1, 2, 3, 4))
            add(s, w*env*.035*grow, pan)
    for j, idx in enumerate([0, 2, 1, 3, 2, 1, 3, 2]):
        f = hz(ch[idx]+(12 if j % 4 == 3 else 0)); x = np.arange(int(3*SR))/SR
        w = sum(np.sin(2*np.pi*f*h*x)*np.exp(-x*(1.3+.9*h))/h**1.5 for h in (1, 2, 3, 4))*np.minimum(1, x/.008)
        add(s+j*bar/8+rng.random()*.015, w*.10*grow*(1 if j % 4 == 0 else .7), .35+.3*rng.random())
# reverb por convolução
n = int(2.8*SR); x = np.arange(n)/SR; F = 2**int(np.ceil(np.log2(N+n)))
wet = np.zeros_like(mus)
for c in (0, 1):
    ir = rng.normal(0, 1, n)*np.exp(-x*2.3); ir = np.convolve(ir, np.ones(12)/12, 'same'); ir /= np.sqrt((ir**2).sum())
    wet[:, c] = np.fft.irfft(np.fft.rfft(mus[:, c], F)*np.fft.rfft(ir, F), F)[:N]
mus = mus + .45*wet; mus *= .5/abs(mus).max()
def smooth(z, w): c = np.cumsum(np.pad(z, (w//2+1, w-w//2-1), 'edge')); return (c[w:]-c[:-w])[:len(z)]/w
e = np.clip(smooth(abs(v), 9600)/.03, 0, 1); duck = 1-.5*smooth(e, 14400)
tt = np.arange(N)/SR; fade = np.minimum(1, tt/1.2)*np.minimum(1, (TOTAL-tt)/2.5)
out = mus*(duck*fade)[:, None]*.75 + v[:, None]
sf.write(f'{O}/mix.wav', out*.93/abs(out).max(), SR); sf.write(f'{O}/voz.wav', v, SR)
# versão sem música: voz + som ambiente da própria gravação, para as pausas não ficarem mudas
amb = np.zeros(N)
if GRAV:
    w = int(.8*SR); c = min((G[i:i+w] for i in range(int(.2*SR), len(G)-w, SR//20)), key=lambda x: abs(x).max()); h = w//2
    win = np.sin(np.pi*np.arange(w)/w)
    for i in range(0, N-w, h): amb[i:i+w] += c*win
sem = (v*.93/abs(v).max() + amb)*np.minimum(1, (TOTAL-tt)/1.5); sf.write(f'{O}/mix_sem.wav', sem/max(1, abs(sem).max()/.95), SR)
json.dump(dict(total=TOTAL, fim=round(end, 3), falas=ev), open(f'{O}/tempos.json', 'w'), ensure_ascii=False, indent=1)
print(TOTAL, end, [(e['t'], e['d']) for e in ev])
