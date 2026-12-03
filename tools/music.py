import numpy as np, wave, sys
SR=44100; BPM=88; beat=60/BPM; DUR=float(sys.argv[1]) if len(sys.argv)>1 else 34.0
N=int(SR*DUR); L=np.zeros(N); R=np.zeros(N)
t_all=np.arange(N)/SR
def note(f): return 440*2**((f-69)/12)
def env(n,a,r):
    e=np.ones(n); A=int(a*SR); Rr=int(r*SR)
    if A+Rr>n: A=n//2; Rr=n-A  # short tail bar at the end of the track
    if A<1 or Rr<1: return np.zeros(n)
    e[:A]=np.linspace(0,1,A); e[-Rr:]*=np.linspace(1,0,Rr); return e
def lp(x,alpha):
    y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s+=alpha*(x[i]-s); y[i]=s
    return y
# chords (midi) Cmaj7 Am7 Fmaj7 G6 -> calm, neutral "market news" feel
prog=[[48,55,59,64],[45,52,55,60],[41,48,52,57],[43,50,55,59]]
bar=beat*4
nbars=int(DUR/bar)+1
for b in range(nbars):
    ch=prog[b%4]; st=int(b*bar*SR); n=min(int(bar*SR*1.05),N-st)
    if n<=0: break
    t=np.arange(n)/SR; e=env(n,0.6,0.9)
    pad=np.zeros(n)
    for m in ch:
        f=note(m+12)
        pad+=np.sin(2*np.pi*f*t)+0.35*np.sin(2*np.pi*f*1.003*t)+0.15*np.sin(2*np.pi*f*2*t)
    pad*=e*0.05
    L[st:st+n]+=pad*0.9; R[st:st+n]+=pad*1.1
    # bass on beats 1 and 3
    for k in (0,2):
        bs=st+int(k*beat*SR); bn=min(int(beat*1.8*SR),N-bs)
        if bn<=0: continue
        tb=np.arange(bn)/SR; fb=note(ch[0]-12)
        bv=np.sin(2*np.pi*fb*tb)*np.exp(-tb*2.2)*0.16
        L[bs:bs+bn]+=bv; R[bs:bs+bn]+=bv
    # soft arpeggio (electric-piano like)
    for k in range(8):
        a_s=st+int(k*beat/2*SR); an=min(int(0.5*SR),N-a_s)
        if an<=0: continue
        ta=np.arange(an)/SR; fa=note(ch[(k*2+k//4)%4]+24)
        av=(np.sin(2*np.pi*fa*ta)+0.3*np.sin(2*np.pi*fa*2*ta))*np.exp(-ta*6)*0.035
        if k%2: L[a_s:a_s+an]+=av*1.2; R[a_s:a_s+an]+=av*0.6
        else: L[a_s:a_s+an]+=av*0.6; R[a_s:a_s+an]+=av*1.2
# light drums from bar 2
rng=np.random.default_rng(7)
total_beats=int(DUR/beat)
for i in range(total_beats):
    s=int(i*beat*SR)
    if i<8: continue
    if i%2==0:  # soft kick
        n=min(int(0.25*SR),N-s); tk=np.arange(n)/SR
        k=np.sin(2*np.pi*(50+60*np.exp(-tk*30))*tk)*np.exp(-tk*14)*0.22
        L[s:s+n]+=k; R[s:s+n]+=k
    for h in (0,0.5):  # hats
        hs=s+int(h*beat*SR); n=min(int(0.05*SR),N-hs)
        if n<=0: continue
        hv=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*90)*0.018
        hv=hv-lp(hv,0.3)
        L[hs:hs+n]+=hv*0.8; R[hs:hs+n]+=hv
    if i%4==2:  # rim/snap
        n=min(int(0.12*SR),N-s); sv=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*35)*0.05
        sv=lp(sv,0.25); L[s:s+n]+=sv; R[s:s+n]+=sv
# master: fades, normalize to modest level
fade=np.ones(N); fi=int(1.5*SR); fo=int(2.5*SR)
fade[:fi]=np.linspace(0,1,fi); fade[-fo:]=np.linspace(1,0,fo)
L*=fade; R*=fade
peak=max(abs(L).max(),abs(R).max()); L=L/peak*0.6; R=R/peak*0.6
st=np.stack([L,R],1); pcm=(st*32767).astype(np.int16)
with wave.open('bgm.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
print('ok')
