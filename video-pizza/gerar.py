import math, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
F="modelo-legendas/fonts/Montserrat-SemiBold.ttf"
ov=Image.new("RGBA",(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
# cartão claro
cx0,cy0,cx1,cy1=100,470,980,1500
d.rounded_rectangle([cx0,cy0,cx1,cy1],40,fill=(250,248,246,110))
# pizza
R=300; cx,cy=W/2+20,990
box=[cx-R,cy-R,cx+R,cy+R]
d.pieslice(box,120,290,fill=(20,45,110,215))
d.pieslice(box,290,298,fill=(255,70,30,250))
d.pieslice(box,298,480,fill=(255,205,30,205))
f=ImageFont.truetype(F,46); ink=(25,20,18,255)
def pt(a,r): return (cx+r*math.cos(math.radians(a)), cy+r*math.sin(math.radians(a)))
def arrow(p0,p1):
    d.line([p0,p1],fill=ink,width=6)
    ang=math.atan2(p1[1]-p0[1],p1[0]-p0[0])
    for s in (2.6,-2.6):
        d.line([p1,(p1[0]-28*math.cos(ang+s/6*1.2*0+ (0.45 if s>0 else -0.45)), p1[1]-28*math.sin(ang+(0.45 if s>0 else -0.45)))],fill=ink,width=6)
# Aumentar a renda (topo esquerda)
d.text((170,520),"Aumentar\na renda",font=f,fill=ink,spacing=6)
arrow((300,650),pt(215,R*0.85))
# Investimentos (topo direita)
d.text((600,540),"Investimentos",font=f,fill=ink)
arrow((770,612),pt(294,R*0.97))
# Gastar menos (embaixo)
d.text((cx-40,1360),"Gastar\nmenos",font=f,fill=ink,spacing=6,anchor="la")
arrow((cx+10,1352),(cx+10,cy+R+10))
fm=ImageFont.truetype("modelo-legendas/fonts/Montserrat-Bold.ttf",38)
d.text((W/2,1560),"Siga @mnovais",font=fm,fill=(255,255,255,150),anchor="mt")
base=Image.new("RGBA",(W,H),(0,0,0,int(255*0.15)))
from PIL import ImageFilter
ft=ImageFont.truetype("modelo-legendas/fonts/Montserrat-ExtraBold.ttf",92)
sh=Image.new("RGBA",(W,H),(0,0,0,0)); ImageDraw.Draw(sh).text((W/2+3,330+5),"Como ficar rico",font=ft,fill=(0,0,0,210),anchor="mt")
base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
ImageDraw.Draw(ov).text((W/2,330),"Como ficar rico",font=ft,fill=(255,210,31,255),anchor="mt")
base.alpha_composite(ov)
base.save(sys.argv[1])
