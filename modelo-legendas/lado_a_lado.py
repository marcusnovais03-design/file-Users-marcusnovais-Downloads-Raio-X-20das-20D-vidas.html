"""Dois vídeos lado a lado (tela dividida), cada um com um título e uma lista em caixas brancas.

Uso: python3 lado_a_lado.py config.json video_esquerda video_direita saida.mp4
config.json: {"esquerda": {"titulo": [...], "itens": [...]}, "direita": {...},
              "fonte": "fonts/SourceSerif4-Regular.ttf", "tamanho": 44, "titulo_y": 0.5,
              "marca": "Siga @mnovais"}
Saída 1080x1920, sem áudio, duração do vídeo mais curto. Texto fixo desde o início.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
HALF = W // 2


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                          "-of", "csv=p=0", p]).decode())


def box(d, cx, y, lines, font, pad_x, pad_y, pitch):
    tw = max(font.getlength(l) for l in lines)
    asc, desc = font.getmetrics()
    bh = pad_y * 2 + pitch * (len(lines) - 1) + asc + desc * 0.5
    d.rectangle([cx - tw / 2 - pad_x, y, cx + tw / 2 + pad_x, y + bh], fill="white")
    for i, l in enumerate(lines):
        d.text((cx, y + pad_y + i * pitch), l, font=font, fill=(15, 15, 15), anchor="mt")
    return y + bh


def main(cfg_path, left, right, out):
    c = json.load(open(cfg_path, encoding="utf-8"))
    font = ImageFont.truetype(os.path.join(HERE, c.get("fonte", "fonts/SourceSerif4-Regular.ttf")),
                              c.get("tamanho", 44))
    pitch = font.size * 1.18
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for side, cx in (("esquerda", HALF / 2), ("direita", HALF + HALF / 2)):
        s = c[side]
        y = c.get("titulo_y", 0.5) * H
        y = box(d, cx, y, s["titulo"], font, 22, 18, pitch)
        y += c.get("espaco", 14)
        box(d, cx, y, s["itens"], font, 22, 18, pitch)
    if c.get("marca"):
        fm = ImageFont.truetype(os.path.join(HERE, "fonts/Montserrat-Bold.ttf"), c.get("marca_tamanho", 40))
        d.text((W / 2, c.get("marca_y", 0.42) * H), c["marca"], font=fm,
               fill=(255, 255, 255, int(255 * c.get("marca_opacidade", 0.55))), anchor="mt",
               stroke_width=2, stroke_fill=(0, 0, 0, 70))
    tmp = os.path.splitext(out)[0] + "_lado.png"
    ov.save(tmp)
    t = min(dur(left), dur(right), c.get("duracao", 999))
    # corte_x: posição horizontal do recorte (0 = esquerda, 0.5 = centro, 1 = direita)
    cl = c["esquerda"].get("corte_x", 0.5); cr = c["direita"].get("corte_x", 0.5)
    vf = (f"[0:v]scale={HALF}:{H}:force_original_aspect_ratio=increase,crop={HALF}:{H}:(iw-{HALF})*{cl}:0,setsar=1[a];"
          f"[1:v]scale={HALF}:{H}:force_original_aspect_ratio=increase,crop={HALF}:{H}:(iw-{HALF})*{cr}:0,setsar=1[b];"
          f"[a][b]hstack=2[v];[v][2:v]overlay=0:0,format=yuv420p")
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", left, "-i", right, "-i", tmp,
                           "-filter_complex", vf, "-an", "-t", f"{t:.3f}", "-c:v", "libx264", "-crf", "18",
                           "-preset", "medium", "-movflags", "+faststart", out])
    os.remove(tmp)


if __name__ == "__main__":
    main(*sys.argv[1:5])
