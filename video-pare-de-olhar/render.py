#!/usr/bin/env python3
"""Reels: título fixo + legenda palavra a palavra."""
import subprocess, sys, re
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = sys.argv[1]
SRC = sys.argv[2]
OUT = sys.argv[3]
W, H, FPS = 1080, 1920, 30
DUR = 13.13
NUN = D + '/fonts/Nunito.ttf'
PLAY = D + '/fonts/PlayfairDisplay.ttf'
WHITE = (255, 255, 255); BLACK = (0, 0, 0); YEL = (255, 214, 0)

TITLE = ['Para de olhar seus', 'investimentos.']

# (início, fim, texto) — blocos da fala (VAD + Whisper)
SEGS = [
    (1.58, 3.94, 'Quanto mais você fica olhando os seus investimentos,'),
    (4.11, 5.54, 'mais dá vontade de'),
    (5.71, 7.04, 'fazer alguma coisa.'),
    (7.44, 8.58, 'Pare de ficar olhando'),
    (8.59, 9.44, 'todos os dias'),
    (9.45, 11.07, 'o quanto rendeu os seus investimentos.'),
    (11.28, 12.51, 'Olhe pra longo prazo.'),
]

def weight(w):
    w = re.sub(r'[^\wÀ-ú]', '', w)
    if w.isdigit(): return 4.0 if len(w) >= 4 else 2.5
    return max(1.0, len(re.findall(r'[aeiouáéíóúâêôãõà]', w.lower())) + 0.4)

WORDS = []  # (start, end, text)
for s, e, txt in SEGS:
    ws = txt.split(); tot = sum(weight(w) for w in ws); t = s
    for w in ws:
        d = (e - s) * weight(w) / tot
        WORDS.append([t, t + d, w]); t += d

# agrupa em blocos de até 3 palavras / 18 caracteres, quebrando em pontuação
CHUNKS = []; cur = []
for i, w in enumerate(WORDS):
    cur.append(i)
    txt = ' '.join(WORDS[j][2] for j in cur)
    nxt = WORDS[i + 1] if i + 1 < len(WORDS) else None
    gap = nxt is not None and nxt[0] - w[1] > 0.25
    if (len(cur) >= 3 or len(txt) >= 15 or w[2][-1] in ',.?:' or gap or nxt is None
            or (nxt and len(txt) + 1 + len(nxt[2]) > 18)):
        CHUNKS.append(cur); cur = []
# cada bloco fica até o início do próximo (máx +0.6s após a última palavra)
CH = []
for k, c in enumerate(CHUNKS):
    st = WORDS[c[0]][0]; en = WORDS[c[-1]][1] + 0.6
    if k + 1 < len(CHUNKS): en = min(en, WORDS[CHUNKS[k + 1][0]][0])
    CH.append((st, en, c))

@lru_cache(None)
def nunito(size, wght=900):
    f = ImageFont.truetype(NUN, size)
    f.set_variation_by_axes([wght]); return f

def stroke_text(draw, xy, txt, font, fill, sw):
    draw.text(xy, txt, font=font, fill=fill, stroke_width=sw, stroke_fill=BLACK)

def static_layer():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    # sombra suave + título
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ds = ImageDraw.Draw(sh)
    d = ImageDraw.Draw(im)
    f = nunito(108, 900); y = 150; lh = 132
    for line in TITLE:
        tw = d.textlength(line, font=f); x = (W - tw) / 2
        ds.text((x + 4, y + 7), line, font=f, fill=(0, 0, 0, 150), stroke_width=7, stroke_fill=(0, 0, 0, 150))
        y += lh
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)), im); d = ImageDraw.Draw(im)
    y = 150
    for line in TITLE:
        tw = d.textlength(line, font=f); stroke_text(d, ((W - tw) / 2, y), line, f, WHITE, 7); y += lh
    return im

@lru_cache(None)
def caption(k, active, scale_i):
    st, en, c = CH[k]
    f = nunito(int(84 * scale_i / 100), 900)
    words = [WORDS[j][2] for j in c]
    im = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sp = d.textlength(' ', font=f)
    tw = sum(d.textlength(w, font=f) for w in words) + sp * (len(words) - 1)
    x = (W - tw) / 2; y = 130 - f.getmetrics()[0] * 0.6
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); ds = ImageDraw.Draw(sh); xx = x
    for w in words:
        ds.text((xx + 3, y + 6), w, font=f, fill=(0, 0, 0, 140), stroke_width=6, stroke_fill=(0, 0, 0, 140))
        xx += d.textlength(w, font=f) + sp
    im = Image.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)), im); d = ImageDraw.Draw(im)
    for i, w in enumerate(words):
        stroke_text(d, (x, y), w, f, YEL if c[i] == active else WHITE, 6)
        x += d.textlength(w, font=f) + sp
    return im

def main():
    base = static_layer()
    cmd = ['ffmpeg', '-y', '-v', 'error', '-i', SRC,
           '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-filter_complex',
           f'[0:v]scale={W}:{H}:flags=lanczos,setsar=1,fps={FPS}[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]',
           '-map', '[o]', '-map', '0:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18',
           '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', OUT]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        t = n / FPS
        fr = base
        for k, (st, en, c) in enumerate(CH):
            if st <= t < en:
                act = next((j for j in c if WORDS[j][0] <= t < WORDS[j][1]), None)
                a = min(1.0, (t - st) / 0.12)  # pop-in
                sc = int(round(88 + 12 * (1 - (1 - a) ** 3)))
                cap = caption(k, act, sc)
                fr = base.copy(); fr.alpha_composite(cap, (0, 1250))
                break
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if len(sys.argv) > 4:  # preview: salva frame no tempo dado
        t = float(sys.argv[4]); base = static_layer()
        for k, (st, en, c) in enumerate(CH):
            if st <= t < en:
                act = next((j for j in c if WORDS[j][0] <= t < WORDS[j][1]), None)
                base.alpha_composite(caption(k, act, 100), (0, 1250))
        base.save(OUT)
    else:
        main()
