"""Coloca o texto do estático "Qual é o número de vocês?" sobre o vídeo de fundo.

Uso: python3 render.py <video_entrada> <video_saida>
Edite LINHAS para trocar a frase.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
DOURADO = (244, 196, 48)
BRANCO = (255, 255, 255)

# (texto, fonte, tamanho, cor)
LINHAS = [
    ("Qual é o número de vocês?", FONT_BOLD, 54, BRANCO),
    ("Gasto mensal × 12 × 25", FONT_BLACK, 82, DOURADO),
    ("R$ 15 mil/mês  →  R$ 4,5 milhões", FONT_BOLD, 56, BRANCO),
    ("o patrimônio pra viver de renda", FONT_SEMI, 44, BRANCO),
]
RODAPE = "Regra dos 4%. Referência educativa, não é promessa de rentabilidade."

TOPO = 230          # fica acima do rosto e longe da interface do Reels
PAD_X, PAD_Y, GAP = 56, 48, 26
MAX_W = W - 2 * 70


def ajustar(texto, caminho, tamanho):
    """Reduz a fonte até o texto caber na largura do card."""
    while True:
        f = ImageFont.truetype(caminho, tamanho)
        if f.getlength(texto) <= MAX_W - 2 * PAD_X or tamanho < 24:
            return f
        tamanho -= 2


def overlay(destino):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    itens = []
    for texto, caminho, tam, cor in LINHAS:
        f = ajustar(texto, caminho, tam)
        x0, y0, x1, y1 = d.textbbox((0, 0), texto, font=f)
        itens.append((texto, f, cor, x1 - x0, y1 - y0, y0))
    altura = sum(i[4] for i in itens) + GAP * (len(itens) - 1) + 2 * PAD_Y
    largura = max(i[3] for i in itens) + 2 * PAD_X
    bx0 = (W - largura) // 2
    d.rounded_rectangle([bx0, TOPO, bx0 + largura, TOPO + altura], radius=36, fill=(10, 12, 20, 185))
    y = TOPO + PAD_Y
    for texto, f, cor, lw, lh, off in itens:
        d.text(((W - lw) // 2, y - off), texto, font=f, fill=cor)
        y += lh + GAP
    fr = ImageFont.truetype(FONT_SEMI, 26)
    lw = d.textlength(RODAPE, font=fr)
    d.text(((W - lw) // 2, TOPO + altura + 18), RODAPE, font=fr, fill=(255, 255, 255, 220),
           stroke_width=2, stroke_fill=(0, 0, 0, 160))
    img.save(destino)


def main(entrada, saida):
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "texto.png"
        overlay(png)
        filtro = (
            f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[bg];"
            "[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]"
        )
        subprocess.run([
            "ffmpeg", "-v", "error", "-y", "-i", entrada, "-i", str(png),
            "-filter_complex", filtro, "-map", "[v]", "-map", "0:a?",
            "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-r", "30",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", saida,
        ], check=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
