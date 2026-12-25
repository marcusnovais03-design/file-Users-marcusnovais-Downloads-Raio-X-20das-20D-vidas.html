"""uso: render.py hook_sdr.mp4 trilha.wav versiculos.json pasta_saida"""
import sys, json, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H_=os.path.dirname(os.path.abspath(__file__))
hook,trilha,vj,out=sys.argv[1:5]
W,H,FPS=1080,1920,30
NH,HOLD,NF=150,3,105           # 5s gancho, 3 quadros por versículo, 3,5s final
V=json.load(open(vj)); SEQ=V*2
HANDLE='@MNOVAIS'; CREME=(247,243,232); INK=(24,22,20)
F=lambda n,s: ImageFont.truetype(f'{H_}/fontes/{n}.ttf',s)
def center(d,y,t,f,fill): d.text((W/2,y),t,font=f,fill=fill,anchor='mm')
def icon(sz,cor=0.):
    k=4; s=sz*k; m=Image.new('L',(s,s),0); d=ImageDraw.Draw(m); w=int(s*.095)
    d.rounded_rectangle((w//2,w//2,s-w//2,s-w//2),radius=int(s*.27),outline=255,width=w)
    r=s*.235; d.ellipse((s/2-r,s/2-r,s/2+r,s/2+r),outline=255,width=w)
    r=s*.06; c=s*.745; d.ellipse((c-r,s-c-r,c+r,s-c+r),fill=255)
    m=m.resize((sz,sz),Image.LANCZOS)
    y,x=np.mgrid[0:sz,0:sz]/sz; t=((1-y)*.6+x*.4)[...,None]
    a,b,c_=[np.array(v,float) for v in ((255,190,60),(235,30,100),(150,40,220))]
    g=np.where(t<.5,a+(b-a)*t*2,b+(c_-b)*(t*2-1)); g=255*(1-cor)+g*cor
    im=Image.fromarray(g.astype('uint8'),'RGB').convert('RGBA'); im.putalpha(m); return im
def alpha(im,a):
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:int(v*a))); return im
ease=lambda x: 1-(1-min(1,max(0,x)))**3
# camada do gancho
txt=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(txt)
center(d,926,'O versículo que você pausar é',F('Montserrat-Regular',52),'white')
center(d,994,'para as suas finanças em 2027',F('Montserrat-Bold',56),'white')
sh=Image.new('RGBA',(W,H)); sh.putalpha(txt.getchannel('A').filter(ImageFilter.GaussianBlur(9)).point(lambda v:int(v*.55)))
hooklayer=Image.alpha_composite(sh,txt)
yy=np.arange(H)[:,None,None]/H
dark=.66-.14*np.exp(-((yy-.5)/.09)**2)   # escurece o quadro, um pouco mais atrás da frase
def wrap(t,f,mw):
    L=[];c=''
    for w in t.split():
        n=(c+' '+w).strip()
        if f.getlength(n)<=mw: c=n
        else: L.append(c); c=w
    return L+[c]
def card(v):
    im=Image.new('RGB',(W,H),CREME); d=ImageDraw.Draw(im); s=54
    f=F('LibreBaskerville-Regular',s); base=wrap(v['t'],f,880); n=len(base); mw=880
    while mw>400 and len(wrap(v['t'],f,mw-20))==n: mw-=20    # quebra equilibrada
    L=wrap(v['t'],f,mw); lh=int(s*1.55); y=H/2-20-(n*lh+90)/2+lh/2
    for l in L: center(d,y,l,f,INK); y+=lh
    center(d,y+30,v['r'],F('Montserrat-Bold',34),(150,112,40)); return im
def final(i):
    im=Image.new('RGBA',(W,H),(0,0,0,255)); t=i/FPS
    ic=icon(150,ease((t-.5)/.5)); a=ease(t/.35); im.alpha_composite(alpha(ic,a),(W//2-75,int(800+30*(1-a))))
    for (y,s,f) in ((1025,HANDLE,F('Oswald-Regular',58)),(1150,'Comenta qual versículo você pausou',F('Montserrat-Regular',38))):
        l=Image.new('RGBA',(W,H)); center(ImageDraw.Draw(l),y,s,f,'white')
        im.alpha_composite(alpha(l,ease((t-(.35 if y<1100 else .8))/.4)))
    l=Image.new('RGBA',(W,H)); center(ImageDraw.Draw(l),1420,'Textos: Bíblia Livre (CC BY 3.0 BR)',F('Montserrat-Regular',26),(150,150,150))
    im.alpha_composite(alpha(l,ease((t-.8)/.4)))
    return im.convert('RGB')
def frames():
    p=subprocess.Popen(['ffmpeg','-v','error','-i',hook,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    ic0=icon(62)
    for i in range(NH):
        a=np.frombuffer(p.stdout.read(W*H*3),'uint8').reshape(H,W,3)
        im=Image.fromarray((a*dark).astype('uint8')).convert('RGBA'); im.alpha_composite(hooklayer)
        yield im.convert('RGB')
    p.kill()
    cs=[card(v) for v in V]
    for k in range(len(SEQ)):
        for _ in range(HOLD): yield cs[k%len(V)]
    for i in range(NF): yield final(i)
if __name__=='__main__':
    n=NH+HOLD*len(SEQ)+NF; mudo=f'{out}/versiculos-2027-sem-audio.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-',
      '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','16','-preset','medium','-g','15',
      '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',mudo],stdin=subprocess.PIPE)
    for im in frames(): e.stdin.write(im.tobytes())
    e.stdin.close(); assert e.wait()==0
    subprocess.check_call(['ffmpeg','-v','error','-y','-i',mudo,'-i',trilha,'-c:v','copy','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-t',str(n/FPS),'-movflags','+faststart',f'{out}/versiculos-2027-com-trilha.mp4'])
    print(n/FPS,'s')
