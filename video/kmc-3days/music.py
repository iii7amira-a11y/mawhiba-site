# Original cinematic score for the KMC "3 days" film (synthesised, no samples, no licensing).
import numpy as np, wave
K=1.35; C0=48.6
SR=44100; DUR=C0+8.0; N=int(SR*DUR)
L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(3)
def mf(m): return 440*2**((m-69)/12)
def add(sig,t0,pan=0.0,gain=1.0,raw=False):
    i=int((t0 if raw else t0*K)*SR); j=min(N,i+len(sig)); s=sig[:j-i]*gain
    L[i:j]+=s*np.sqrt((1-pan)/2); R[i:j]+=s*np.sqrt((1+pan)/2)
def env(n,a,r,sus=1.0):
    e=np.ones(n)*sus; A=int(a*SR); Rr=int(r*SR)
    e[:A]=np.linspace(0,sus,A)**1.5 if A>0 else e[:A]
    if Rr>0: e[-Rr:]*=np.linspace(1,0,Rr)**2
    return e
def pad(midis,t0,dur,amp=0.05,bright=4.0,a=1.4,r=1.8,raw=False):
    dur=dur if raw else dur*K
    n=int((dur+r)*SR); t=np.arange(n)/SR; out=np.zeros(n)
    for m in midis:
        f=mf(m)
        for det in (-0.09,0.0,0.11):
            ff=f*2**(det/12); ph=rng.random()*6.28
            for k in range(1,9):
                if ff*k>9000: break
                out+=np.sin(2*np.pi*ff*k*t+ph*k)*(1/k)*np.exp(-k/bright)
    out*=env(n,a,r)*amp/len(midis)
    # slow tremolo for life
    out*=1+0.08*np.sin(2*np.pi*0.23*t)
    return out
def piano(m,t0,vel=0.25,pan=0.0,dec=1.0,raw=False):
    f=mf(m); n=int(4.5*SR); t=np.arange(n)/SR; s=np.zeros(n)
    for k in range(1,7):
        fk=f*k*np.sqrt(1+0.0004*k*k)
        s+=np.sin(2*np.pi*fk*t)*(1/k**1.4)*np.exp(-t*(0.9+k*0.7)/dec)
    s*=np.minimum(1,t/0.004)
    add(s*vel,t0,pan,raw=raw)
def bell(m,t0,vel=0.18,pan=0.0,raw=False):
    f=mf(m); n=int(5*SR); t=np.arange(n)/SR
    s=(np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*2)+0.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*4))*np.exp(-t*0.9)
    s*=np.minimum(1,t/0.002); add(s*vel,t0,pan,raw=raw)
def boom(t0,amp=0.9,f0=70,f1=34,dur=3.0,raw=False):
    n=int(dur*SR); t=np.arange(n)/SR
    f=f1+(f0-f1)*np.exp(-t*5); ph=2*np.pi*np.cumsum(f)/SR
    s=np.sin(ph)*np.exp(-t*1.4)*np.minimum(1,t/0.006)
    nz=rng.standard_normal(n); nz=np.convolve(nz,np.ones(40)/40,'same')*np.exp(-t*9)*0.5
    add((s+nz)*amp,t0,raw=raw)
def heartbeat(t0,amp=0.5):
    for d,a in ((0,1.0),(0.24,0.6)): boom(t0+d,amp*a,f0=58,f1=40,dur=0.9)
def riser(t0,t1,amp=0.12,f0=200,f1=2400):
    n=int((t1-t0)*K*SR); t=np.arange(n)/SR; p=t/((t1-t0)*K)
    nz=rng.standard_normal(n)
    # crude rising "filter": mix of smoothed noise with shrinking window
    out=np.zeros(n); seg=4096
    for i in range(0,n,seg):
        w=max(2,int(60*(1-p[i])**2)+2); chunk=nz[i:i+seg]
        out[i:i+seg]=np.convolve(chunk,np.ones(w)/w,'same')
    f=f0*(f1/f0)**p; tone=np.sin(2*np.pi*np.cumsum(f)/SR)*0.25
    s=(out+tone)*(p**2.2)*amp; s[-200:]*=np.linspace(1,0,200)
    add(s,t0)
def reverse_swell(t_hit,dur=1.6,amp=0.18,midis=(65,69,72)):
    p=pad(midis,0,dur,amp=amp,bright=6,a=0.01,r=0.01,raw=True)[:int(dur*SR)]
    p*=np.linspace(0,1,len(p))**3; add(p,t_hit-dur/K)

# ---------- Part 1: the night (past) — D minor ----------
D1=[(0,[38,50,57,62,65]),(3.5,[34,46,58,62,65]),(7.0,[31,43,58,62,67]),(10.5,[33,45,57,61,64])]
for t0,ch in D1: add(pad(ch,t0,3.5,amp=0.11,bright=2.6,a=1.6,r=1.6),t0)
add(pad([26],0,13.8,amp=0.10,bright=1.2,a=3,r=1.0),0)      # sub drone
# sparse piano: "minds lighting up"
mel1=[(1.8,74),(2.6,77),(3.4,81),(5.0,74),(5.6,77),(6.2,79),(6.8,82),(8.4,79),(9.0,82),(9.6,86),(10.9,76),(11.5,79),(12.1,81),(12.7,85)]
for i,(t,m) in enumerate(mel1): piano(m,t,0.16+0.02*(i%3),pan=0.3*np.sin(i*1.7))
for t in (9.8,10.8,11.7,12.5,13.15): heartbeat(t,0.42)
riser(11.9,13.75,amp=0.10)
reverse_swell(13.75,1.8,0.16,(65,69,72,77))

# ---------- Part 2: the light (today) — F major ----------
bell(84,13.78,0.22,0.0); bell(89,13.95,0.12,0.4); boom(13.75,0.45,f0=90,f1=45,dur=2.2)
P2=[(13.8,[41,53,60,65,69]),(17.05,[36,48,60,64,67]),(20.3,[38,50,57,62,65]),(23.55,[34,46,58,62,65])]
for t0,ch in P2: add(pad(ch,t0,3.25,amp=0.12,bright=3.4+(t0-13.8)/6,a=1.0,r=1.6),t0)
arp={13.8:[65,69,72,77],17.05:[64,67,72,76],20.3:[62,65,69,74],23.55:[62,65,70,74]}
beat=60/72
for t0,notes in arp.items():
    k=0;t=t0+0.6
    while t<t0+3.25:
        sp=beat/2 if t0>=20 else beat
        piano(notes[k%4]+(12 if (k//4)%2 else 0),t,0.11+0.03*(t0>=20),pan=0.5*np.sin(k));k+=1;t+=sp
# soft pulse from S5 to build
for i in range(int((27.0-19.5)/beat)):
    boom(19.5+i*beat,0.16+0.02*i,f0=62,f1=44,dur=0.7)

# ---------- Part 3: the triangle reveal ----------
add(pad([36,48,55,60,62,67],26.8,3.0,amp=0.12,bright=4,a=0.6,r=0.4),26.8)     # Csus tension
for k,t in enumerate((27.75,28.17,28.59,29.01)): piano(72+5*k,t,0.26,pan=(-0.4,0.4,0,-0.2)[k]); piano(84+5*k,t,0.10)
riser(27.9,29.62,amp=0.16,f1=3400)
reverse_swell(29.65,1.4,0.2,(65,72,77,81))
boom(29.65,1.0,f0=75,f1=32,dur=4.0)
bell(89,29.66,0.2,-0.3); bell(96,29.7,0.12,0.3)
P3=[(29.65,[29,41,53,60,65,69,72]),(32.2,[28,40,55,60,64,67,72]),(33.7,[38,50,57,62,65,69]),(35.0,[34,46,58,62,65,70])]
for t0,ch in P3: add(pad(ch,t0,(32.2 if t0<30 else t0+1.5)-t0 if t0<35 else 1.4,amp=0.15,bright=5,a=0.3 if t0<30 else 0.8,r=1.4),t0)
mel3=[(30.4,77),(30.8,81),(31.2,84),(31.8,82),(32.6,79),(33.2,81),(33.8,77),(34.6,81),(35.0,86),(35.4,84),(35.8,82)]
for i,(t,m) in enumerate(mel3): piano(m,t,0.2,pan=0.3*np.sin(i))
for i in range(int((36.0-30.2)/beat)): boom(30.2+i*beat,0.22,f0=60,f1=42,dur=0.8)

# ---------- Coda: Mawhiba logo ending (calm note as the logo appears, ~1s in) ----------
add(pad([41,53,60,65,69,72],C0-0.4,8.2,amp=0.13,bright=3.2,a=1.2,r=2.6,raw=True),C0-0.4,raw=True)
bell(84,C0+1.4,0.10,0.0,raw=True)                  # the line collapses into the dot
for d,m,v,pn in ((1.9,77,0.20,-0.2),(2.25,81,0.16,0.2),(2.6,84,0.16,0.0),(3.2,89,0.15,0.1)):
    bell(m,C0+d,v,pn,raw=True); piano(m-12,C0+d,0.10,raw=True)
boom(C0+1.85,0.28,f0=80,f1=40,dur=2.5,raw=True)
for d,m in ((4.2,72),(4.6,77),(5.2,81)): piano(m,C0+d,0.09,raw=True)
# ---------- reverb + master ----------
irn=int(3.2*SR); ti=np.arange(irn)/SR
def conv(x,ir):
    n=1<<int(np.ceil(np.log2(len(x)+len(ir))))
    return np.fft.irfft(np.fft.rfft(x,n)*np.fft.rfft(ir,n),n)[:len(x)]
irL=rng.standard_normal(irn)*np.exp(-ti/0.75); irR=rng.standard_normal(irn)*np.exp(-ti/0.75)
irL[:int(0.02*SR)]=0; irR[:int(0.027*SR)]=0
wl=conv(L,irL); wr=conv(R,irR); sc=np.max(np.abs(L))/max(1e-9,np.max(np.abs(wl)))
L2=L+wl*sc*0.55; R2=R+wr*sc*0.55
st=np.stack([L2,R2],1)
st=np.tanh(st/np.max(np.abs(st))*1.6)  # gentle glue
fade=np.ones(N); fade[:int(0.3*SR)]=np.linspace(0,1,int(0.3*SR)); fade[-int(1.5*SR):]=np.linspace(1,0,int(1.5*SR))**1.5
st*=fade[:,None]; st=st/np.max(np.abs(st))*0.89
with wave.open('music.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok')
