import numpy as np, wave
sr=44100; T=float(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else 19.5; n=int(sr*T); t=np.arange(n)/sr
def f(m): return 440*2**((m-69)/12)
out=np.zeros(n); bpm=104; beat=60/bpm; L=beat*4
chords=[[57,60,64],[53,57,60],[48,52,55],[55,59,62]]
i=0
while i*L<T:
    ch=chords[i%4]; s=int(i*L*sr); e=min(n,int((i+1)*L*sr+0.5*sr)); tt=np.arange(e-s)/sr
    env=np.minimum(1,tt/0.25)*np.minimum(1,np.maximum(0,(L+0.5-tt)/0.8))
    for m in ch:
        for det,amp in [(0,1),(0.15,.5),(-0.12,.5)]:
            out[s:e]+=0.035*amp*env*np.sin(2*np.pi*(f(m+12)+det)*tt)
    out[s:e]+=0.07*env*np.sin(2*np.pi*f(ch[0]-12)*tt)
    for j in range(8):
        m=[ch[0],ch[1],ch[2],ch[1]][j%4]+24
        ps=s+int(j*beat/2*sr); pe=min(n,ps+int(0.5*sr))
        if ps>=n: break
        pt=np.arange(pe-ps)/sr
        out[ps:pe]+=0.03*np.exp(-pt*7)*np.sin(2*np.pi*f(m)*pt)
    i+=1
k=0
while k*beat<T:
    ps=int(k*beat*sr); pe=min(n,ps+int(0.25*sr)); pt=np.arange(pe-ps)/sr
    g=1.0 if k*beat>3.2 else 0.35
    out[ps:pe]+=0.32*g*np.exp(-pt*18)*np.sin(2*np.pi*(55+90*np.exp(-pt*30))*pt)
    hs=int((k+0.5)*beat*sr); he=min(n,hs+int(0.05*sr))
    if hs<n:
        out[hs:he]+=0.04*g*np.random.RandomState(k).randn(he-hs)*np.exp(-np.arange(he-hs)/sr*80)
    k+=1
d=int(0.29*sr); wet=np.zeros(n); wet[d:]=out[:-d]*0.22; out=out+wet
fade=np.minimum(1,t/0.4)*np.minimum(1,(T-t)/1.2); out*=fade
out=out/np.max(np.abs(out))*0.55
st=np.stack([out,np.roll(out,int(0.01*sr))],1)
w=wave.open("music.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((st*32767).astype(np.int16).tobytes()); w.close()
