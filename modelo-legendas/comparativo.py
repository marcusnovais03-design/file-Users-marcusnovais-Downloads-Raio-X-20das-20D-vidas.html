"""Comparação em duas colunas com linha divisória no meio, sobre vídeo escurecido.

Uso: python3 comparativo.py config.json video_entrada saida.mp4
config.json: {"titulo": [...], "esquerda": {"cabecalho": "...", "linhas": [...]},
              "direita": {...}, "rodape": [...], "marca": "Siga @mnovais"}
Trechos entre *asteriscos* no título/rodapé ficam amarelos; cabeçalhos das colunas ficam laranja.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render import split_emoji, emoji_img  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BOLD = os.path.join(HERE, "fonts/Montserrat-Bold.ttf")
XBOLD = os.path.join(HERE, "fonts/Montserrat-ExtraBold.ttf")
YELLOW, ORANGE = "#FFD21F", "#FF9A1F"


def draw_line(dt, ds, txt, cx, y, line, f, base="white", left=None):
    line, emo = split_emoji(line)
    parts = [(p, YELLOW if j % 2 else base) for j, p in enumerate(re.split(r"\*", line)) if p]
    tw = sum(f.getlength(p) for p, _ in parts)
    em = emoji_img(emo, f.size * 0.95) if emo else None
    total = tw + (f.size * 0.25 + em.width if em else 0)
    x = cx - total / 2 if left is None else left
    for p, c in parts:
        ds.text((x + 2, y + 3), p, font=f, fill=(0, 0, 0, 200))
        dt.text((x, y), p, font=f, fill=c)
        x += f.getlength(p)
    if em:
        txt.alpha_composite(em, (round(x + f.size * 0.25), round(y + f.size * 0.6 - em.height / 2)))


def main(cfg, src, out):
    c = json.load(open(cfg, encoding="utf-8"))
    img = Image.new("RGBA", (W, H), (0, 0, 0, int(255 * c.get("escurecer", 0.5))))
    txt = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dt, ds = ImageDraw.Draw(txt), ImageDraw.Draw(sh)
    ft = ImageFont.truetype(XBOLD, c.get("tamanho_titulo", 56))
    fh = ImageFont.truetype(XBOLD, c.get("tamanho_cabecalho", 40))
    fb = ImageFont.truetype(BOLD, c.get("tamanho", 38))
    pt, pb = ft.size * 1.32, fb.size * 1.38

    ncol = max(len(c["esquerda"]["linhas"]), len(c["direita"]["linhas"]))
    h = len(c["titulo"]) * pt + ft.size * 0.9 + fh.size * 1.6 + ncol * pb + fb.size * 1.2 + len(c["rodape"]) * pt
    y = c.get("y", (H - h) / 2)
    if "titulo_y" in c:
        y = c["titulo_y"] * H
    for line in c["titulo"]:
        draw_line(dt, ds, txt, W / 2, y, line, ft)
        y += pt
    y += ft.size * 0.9
    if "colunas_y" in c:
        y = c["colunas_y"] * H
    top = y
    for side, cx in (("esquerda", W * 0.25 + 10), ("direita", W * 0.75 - 10)):
        s = c[side]
        yy = top
        hl = s.get("x") if c.get("cabecalho_esquerda") else None
        draw_line(dt, ds, txt, cx, yy, s["cabecalho"], fh, base=ORANGE, left=hl)
        yy += fh.size * 1.6
        left = s.get("x") if c.get("colunas_esquerda") else None
        for line in s["linhas"]:
            draw_line(dt, ds, txt, cx, yy, line, fb, left=left)
            yy += pb
    bottom = top + fh.size * 1.6 + ncol * pb - fb.size * 0.3
    if c.get("fundo_comparacao"):  # painel atrás das colunas
        r, g, b, a = c["fundo_comparacao"]
        panel = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(panel).rounded_rectangle([30, top - 40, W - 30, bottom + 30], 36, fill=(r, g, b, int(255 * a)))
        img.alpha_composite(panel)
    dt.line([(W / 2, top - 10), (W / 2, bottom)], fill=(255, 255, 255, 200), width=4)
    y = bottom + fb.size * 1.5
    fr = ImageFont.truetype(XBOLD, c.get("tamanho_rodape", ft.size))
    for line in c["rodape"]:
        draw_line(dt, ds, txt, W / 2, y, line, fr)
        y += fr.size * 1.32
    if c.get("marca"):
        fm = ImageFont.truetype(BOLD, c.get("marca_tamanho", 40))
        dt.text((W / 2, y + 40), c["marca"], font=fm, fill=(255, 255, 255, int(255 * 0.5)), anchor="mt")

    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    img.alpha_composite(txt)
    tmp = os.path.splitext(out)[0] + "_comp.png"
    img.save(tmp)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", src]).decode())
    vf = (f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[v];"
          f"[v][1:v]overlay=0:0,format=yuv420p")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", tmp, "-filter_complex", vf,
                           "-an", "-t", f"{dur:.3f}", "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                           "-movflags", "+faststart", out])
    os.remove(tmp)


if __name__ == "__main__":
    main(*sys.argv[1:4])
