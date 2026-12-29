import numpy as np,subprocess
from scipy.signal import butter,sosfilt
SR=48000;D=23.6;N=int(D*SR);fx=np.zeros((N+SR*2,2));rng=np.random.default_rng(4)
T=lambda d:np.arange(int(d*SR))/SR
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(x,t,v,pan=0,peak=0):
    x=np.asarray(x);x=x/np.abs(x).max()*v;a=int((t-peak)*SR);b=max(0,-a);a=max(0,a);x=x[b:];fx[a:a+len(x),0]+=x*(1-max(0,pan));fx[a:a+len(x),1]+=x*(1+min(0,pan))
def whoosh(t,v=.3,d=.6,lo=250,hi=3800,pan=0):
    q=T(d);n=rng.standard_normal(len(q));p=q/d;e=np.where(p<.55,(p/.55)**2.2,((1-p)/.45)**1.7);o=np.zeros(len(q));ed=np.geomspace(lo,hi,7)
    for i in range(6): o+=bp(n,ed[i],ed[i+1])*np.exp(-((p*6*1.1-i-.4)/1.3)**2)
    add(o*e,t,v,pan,d*.55)
def pop(t,v=.2,f=520,pan=0): q=T(.12);add(np.sin(2*np.pi*(f*q+f*.03*(1-np.exp(-q*60))))*np.exp(-q*42)*np.minimum(q/.002,1),t,v,pan)
def tick(t,v=.14): q=T(.04);add(bp(rng.standard_normal(len(q)),2200,7000)*np.exp(-q*160),t,v)
def thump(t,v=.3): q=T(.5);add(np.sin(2*np.pi*(46*q+3.2*(1-np.exp(-q*26))))*np.exp(-q*9)*np.minimum(q/.003,1),t,v)
def bell(t,v=.14,fs=(1046.5,1568,2093)): q=T(1.2);add(sum(np.sin(2*np.pi*f*q)*np.exp(-q*(4+i*2.5))/(i+1) for i,f in enumerate(fs))*np.minimum(q/.004,1),t,v)
def riser(t0,t1,v=.12): q=T(t1-t0);p=q/q[-1];add((bp(rng.standard_normal(len(q)),900,6000)*.5+np.sin(2*np.pi*np.cumsum(180*4**p)/SR)*.25)*p**2.4,t0,v)
whoosh(.45,.24);pop(.62,.18,440,-.3);pop(.76,.18,520,.3);tick(1.0,.1);thump(1.96,.2);tick(2.04,.12);whoosh(3.0,.2,.4);pop(3.4,.18,700);bell(3.48,.11)
whoosh(4.84,.32);[pop(4.84+x,.08,600+90*i) for i,x in enumerate((.02,.18,.75,1.1))];whoosh(6.83,.34);thump(6.95,.2);pop(7.05,.14,480);whoosh(8.85,.24,.5);pop(9.2,.15,430);bell(9.4,.07);whoosh(10.4,.22,.6);whoosh(11.32,.3);thump(11.4,.34)
c=12.32;pop(c+.08,.18,430);whoosh(c+.8,.28,.6);pop(c+1.05,.18,480);[pop(c+1.36+.1*i,.09,560+50*i,(-1)**i*.3) for i in range(6)];tick(c+1.3,.08)
whoosh(c+2.7,.28,.55);thump(c+2.82,.16);[pop(c+3.0+.055*i,.10,470+38*i,(-1)**i*.35) for i in range(9)];whoosh(c+3.95,.28,.55);thump(c+4.08,.16);[pop(c+4.26+.045*i,.10,560+42*i,(-1)**i*.35) for i in range(9)];whoosh(c+4.85,.26,.6);bell(c+5.0,.08)
b=17.56;whoosh(b,.34);pop(b+.06,.2,430);whoosh(b+.35,.24,.5);thump(b+.5,.2)
x=.45
while x<2.6: tick(b+x,.055+.03*rng.random());x+=.052
for i in range(16):
    q=T(.16+.1*rng.random());add(bp(rng.standard_normal(len(q)),1300,5200)*np.sin(np.pi*q/q[-1])**2*(1+.8*np.sin(2*np.pi*31*q)),b+.4+i*.14,.035+.03*rng.random(),rng.uniform(-.6,.6))
for i,x in enumerate((.75,1.1,1.45,1.8,2.1)): bell(b+x,.05+.012*i,(1568*1.06**i,2350*1.06**i,3136*1.06**i))
riser(b+1.1,b+2.2,.08);bell(b+2.24,.15,(1318.5,1975.5,2637));whoosh(20.5,.36)
for i,x in enumerate((.13,.57,1.0)): thump(20.52+x,.42+.05*i);tick(20.52+x,.16);whoosh(20.52+x-.05,.2,.3,300,5000);pop(20.52+x,.12,[220,262,330][i])
bell(21.55,.13,(1318.5,1975.5,2637))
for i in range(7):
    q=T(.2);add(bp(rng.standard_normal(len(q)),1300,5200)*np.sin(np.pi*q/q[-1])**2,21.35+i*.09,.05,rng.uniform(-.6,.6))
whoosh(22.12,.26);pop(22.6,.14,500);bell(22.75,.12)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voice.wav','-f','f32le','-ac','2','-ar','48000','-'],capture_output=True).stdout,'float32').reshape(-1,2);o=fx[:N].copy()*.8;m=min(N,len(v));o[:m]+=v[:m];o[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','alimiter=limit=0.89:level=false,volume=0.6dB,alimiter=limit=0.84:level=false','-c:a','pcm_s16le','mixF.wav'],input=o.astype('float32').tobytes(),check=True)
