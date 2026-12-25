# Trilha original (piano + pad), sintetizada: 5s gancho, 3.2s frases, 3.5s final
import numpy as np, wave, sys
sr=44100; D=11.7; N=int(sr*D); L=np.zeros(N+sr*4); R=np.zeros(N+sr*4)
f=lambda m:440*2**((m-69)/12)
def note(t,m,v=.2,d=3.,pan=0.):
    n=int(sr*d); x=np.arange(n)/sr
    y=sum(a*np.sin(2*np.pi*f(m)*k*(1+.0004*k*k)*x)*np.exp(-x*(1.1+.7*k)) for k,a in enumerate([1,.45,.22,.1,.05],1))
    y*=np.minimum(1,x/.004)*np.minimum(1,(d-x)/.1)*v; i=int(t*sr)
    L[i:i+n]+=y*(1-pan)*.7; R[i:i+n]+=y*(1+pan)*.7
def pad(t,d,ms,v=.03):
    n=int(sr*d); x=np.arange(n)/sr; e=np.minimum(1,x/.6)*np.minimum(1,(d-x)/.6); i=int(t*sr)
    for m in ms:
        L[i:i+n]+=v*e*np.sin(2*np.pi*f(m)*1.002*x); R[i:i+n]+=v*e*np.sin(2*np.pi*f(m)*.998*x)
ch=[(48,[60,64,67,72]),(43,[59,62,67,74]),(45,[60,64,69,76]),(41,[60,65,69,72])]
for c,(b,ms) in enumerate(ch):
    t=c*1.25; note(t,b,.3); pad(t,1.9,ms[:3])
    for k in range(4): note(t+k*.3125,ms[[0,2,1,3][k]],.15,2.5,(-1)**k*.3)
# frases: pulso a cada troca de versículo (0,1s)
sc=[72,76,79,84,79,76,74,79]
for k in range(32): note(5+k*.1,sc[k%8]+(0 if k<16 else 5),.07+.002*k,.6,(-1)**k*.4)
pad(5,3.2,[48,55,60,64],.04); note(5,36,.35); note(6.6,41,.35)
for j,m in enumerate([36,48,55,60,64,67,72]): note(8.2+j*.05,m,.22,3.4)
pad(8.2,3.4,[60,64,67],.03)
for ch_,s in ((L,.071),(R,.083)):
    for g,k in ((.25,1),(.14,2),(.08,3)):
        d=int(sr*s*k*1.7); ch_[d:]+=g*ch_[:-d].copy()
y=np.stack([L,R],1)[:N]; y[-int(sr*.8):]*=np.linspace(1,0,int(sr*.8))[:,None]; y=y/np.abs(y).max()*.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((y*32767).astype('<i2').tobytes())
