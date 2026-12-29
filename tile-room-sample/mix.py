import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt
SR=48000;D=5.0;N=int(D*SR);fx=np.zeros((N+SR,2));rng=np.random.default_rng(1);T=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def add(x,t,v,p=0):
    x=x/np.abs(x).max()*v;a=int(t*SR);
    if a<0 or a+len(x)>len(fx):return
    fx[a:a+len(x),0]+=x*(1-max(0,p));fx[a:a+len(x),1]+=x*(1+min(0,p))
def clack(t,v,p,f):
    q=T(.11);add(sum(np.sin(2*np.pi*f*r*q)*np.exp(-q*(55+20*i))/(1+i) for i,r in enumerate((1,2.7,5.1)))+bp(rng.standard_normal(len(q)),1500,8000)*np.exp(-q*150)*.8,t,v,p)
for a,b,x,y in json.load(open('hits.json')):
    d=np.hypot(x,y+1);g=1/(1+.45*d)
    for t in(a,b): clack(t,.20*g*rng.uniform(.6,1),np.clip(x/3,-.7,.7),rng.uniform(620,1150)*(1 if t==a else .84))
def sweep(t,d,v,lo,hi):
    q=T(d);n=rng.standard_normal(len(q));o=np.zeros(len(q));ed=np.geomspace(lo,hi,7);p=q/d
    for i in range(6):o+=bp(n,ed[i],ed[i+1])*np.exp(-((p*6-i-.4)/1.5)**2)
    add(o*np.sin(np.pi*p)**1.3,t,v)
sweep(.3,2.0,.10,250,2600);sweep(2.6,1.9,.10,250,2600)
q=T(1.3);add(sum(np.sin(2*np.pi*f*q)*np.exp(-q*(3.2+i))/(i+1) for i,f in enumerate((784,1175,1568)))*np.minimum(q/.01,1),4.28,.10)
o=fx[:N]*np.minimum(1,(D-T(D)[:N])/.15)[:,None]
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af','volume=6dB,alimiter=limit=0.8:level=false','mix.wav'],input=o.astype('float32').tobytes(),check=True)
