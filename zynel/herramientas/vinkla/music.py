import numpy as np, wave
sr=44100; bpm=92; beat=60/bpm; dur=34.0; n=int(sr*dur); L=np.zeros(n); R=np.zeros(n)
rng=np.random.default_rng(7)
def nf(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.5):
    i=int(t*sr)
    if i>=n: return
    e=min(n,i+len(sig)); s=sig[:e-i]; L[i:e]+=s*(1-pan)*1.4; R[i:e]+=s*pan*1.4
def keys(m,length,vel=.18):
    x=np.arange(int(length*sr))/sr; f=nf(m)
    s=(np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*2*f*x)*np.exp(-x*6)+.12*np.sin(2*np.pi*3*f*x)*np.exp(-x*9))*np.exp(-x*2.4)
    s*=np.minimum(1,x/.012); s*=1+.08*np.sin(2*np.pi*4.5*x); return s*vel
def pluck(m,vel=.16):
    x=np.arange(int(1.2*sr))/sr; f=nf(m)
    return (np.sin(2*np.pi*f*x)+.25*np.sin(2*np.pi*3*f*x)*np.exp(-x*12))*np.exp(-x*5.5)*np.minimum(1,x/.004)*vel
def bass(m,length):
    x=np.arange(int(length*sr))/sr; f=nf(m)
    return np.sin(2*np.pi*f*x)*np.exp(-x*2.2)*np.minimum(1,x/.01)*.34
def kick():
    x=np.arange(int(.35*sr))/sr; f=50+90*np.exp(-x*28)
    return np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-x*9)*.38
def hat(vel):
    x=np.arange(int(.05*sr))/sr; nz=rng.standard_normal(len(x)); nz=np.diff(nz,prepend=0)
    return nz*np.exp(-x*90)*vel
def clap():
    x=np.arange(int(.18*sr))/sr; nz=rng.standard_normal(len(x))
    k=np.ones(6)/6; nz=np.convolve(nz,k,'same'); return nz*np.exp(-x*22)*.16
# Cmaj7 - Am7 - Fmaj7 - G6 (chord midi notes), roots
CH=[([60,64,67,71],36),([57,60,64,67],33),([53,57,60,64],41),([55,59,62,64],43)]
PENT=[72,74,76,79,81,84]
bars=int(dur/(4*beat))+1
for b in range(bars):
    ch,root=CH[b%4]; t0=b*4*beat
    for k,m in enumerate(ch): add(keys(m,2.2),t0+k*.012,.35+.1*k)
    for off in (2.5,3.5):
        for k,m in enumerate(ch[1:]): add(keys(m,.8,.1),t0+off*beat+k*.01,.4+.1*k)
    add(bass(root,1.6),t0,.5); add(bass(root,1.2),t0+2.5*beat,.5)
    add(kick(),t0,.5); add(kick(),t0+2*beat+beat*.5*(b%2),.5)
    add(clap(),t0+beat,.5); add(clap(),t0+3*beat,.5)
    for e in range(8): add(hat(.05 if e%2==0 else .03),t0+e*beat/2,.35+.3*(e%3==0)*.4)
    if b>=2:
        for j in range(3):
            if rng.random()<.8: add(pluck(PENT[rng.integers(0,6)]),t0+(rng.choice([0.5,1.5,2,3,3.5]))*beat,.6)
# soft reverb-ish echo + lowpass
def echo(x,d,g):
    y=x.copy(); k=int(d*sr); y[k:]+=x[:-k]*g; return y
L=echo(L,.28,.28); R=echo(R,.34,.28)
def lp(x,a=.45):
    y=np.zeros_like(x); p=0
    for i in range(len(x)): p+=a*(x[i]-p); y[i]=p
    return y
from scipy.signal import butter,lfilter
b,a=butter(2,6500/(sr/2)); L=lfilter(b,a,L); R=lfilter(b,a,R)
m=max(np.abs(L).max(),np.abs(R).max()); L/=m; R/=m; g=.8; L*=g; R*=g
fade=np.ones(n); fade[:int(1.2*sr)]=np.linspace(0,1,int(1.2*sr)); fade[-int(2.5*sr):]=np.linspace(1,0,int(2.5*sr))
L*=fade; R*=fade
st=(np.stack([L,R],1)*32767).astype('<i2')
w=wave.open('/tmp/music.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes(st.tobytes()); w.close()
