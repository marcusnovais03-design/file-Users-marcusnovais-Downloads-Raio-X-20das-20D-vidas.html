"""Post estático de frase: patrimônio x dívida (modelo oficial, slide escuro)."""
import sys
sys.path.insert(0, "../../modelo")
from PIL import ImageDraw
import marcus_slides as m

X, MAXW = 90, 900
P1 = "Patrimônio que cresce mais devagar que a dívida [r]não é riqueza[/r]."
P2 = "É uma conta [g]que ainda não chegou[/g]."
TS, LH = 84, 96


def draw(img, y0):
    d = ImageDraw.Draw(img)
    y = m.kicker(d, "Patrimônio × dívida", X, y0, m.GOLD_DARK)
    y += 14
    y = m.rich(d, P1, X, y, MAXW, m.TITLE(TS), m.TITLE(TS), LH, m.WHITE, m.GOLD_DARK, m.RED_DARK, tracking=-1, upper=True)
    y += 34
    d.line([(X, y), (X + 140, y)], fill=m.GOLD_DARK, width=6)
    y += 50
    y = m.rich(d, P2, X, y, MAXW, m.TITLE(TS), m.TITLE(TS), LH, m.WHITE, m.GOLD_DARK, m.RED_DARK, tracking=-1, upper=True)
    return d, y


# 1ª passada para medir a altura e centralizar o bloco
tmp = m.background(True)
_, end = draw(tmp, 0)
img = m.background(True)
d, _ = draw(img, (m.H - end) // 2 - 20)
d.text((X, 1257), m.FOOTER, font=m.FOOT, fill=m.WHITE)
img.convert("RGB").save("frase-patrimonio-divida.png", quality=95)
print("ok", end)
