import cv2,numpy as np,json,os
from concurrent.futures import ProcessPoolExecutor
W,H=1080,1920
def go(i):
    im=cv2.imread(f'raw/{i}.png');cv2.imwrite(f'pub/f/{i}b.jpg',im,[1,96])
    if not os.path.exists(f'r/{i}.png'):
        cv2.imwrite(f'pub/f/{i}.jpg',im,[1,90]);cv2.imwrite(f'pub/f/{i}a.png',np.zeros((H,W),'uint8'));return [540.,700.]
    a=cv2.imread(f'r/{i}.png',0).astype('float32')/255;a=np.clip((a-.06)/.88,0,1);f=cv2.imread(f'r/{i}f.jpg').astype('float32')
    f=np.where((a>.97)[...,None],im,f)
    # keep only the person: largest blob, drops stray wall bits
    n,l,st,_=cv2.connectedComponentsWithStats((a>.15).astype('uint8'));k=1+int(st[1:,4].argmax());keep=cv2.dilate((l==k).astype('uint8'),np.ones((9,9),'uint8'));a*=keep
    R0,R1=1100,1480;m=(a[R0:R1]*255).astype('uint8');c=cv2.morphologyEx(cv2.resize(m,(270,95)),cv2.MORPH_CLOSE,np.ones((9,33),'uint8'));c=cv2.GaussianBlur(cv2.resize(c,(W,R1-R0)),(0,0),5).astype('float32')/255
    ramp=np.clip((np.arange(R0,R1)-1240)/80,0,1)[:,None];aa=a[R0:R1];add=np.clip(c*ramp-aa,0,1);q=(add/np.maximum(aa+add,1e-3))[...,None]*(add>.02)[...,None];f[R0:R1]=f[R0:R1]*(1-q)+im[R0:R1]*q;a[R0:R1]=np.clip(aa+add,0,1);a[R1:]=0
    ys=np.where((a[:900]>.5).sum(1)>30)[0];top=int(ys[0]);b=a[top:top+330]>.5
    cv2.imwrite(f'pub/f/{i}.jpg',f.astype('uint8'),[1,95]);cv2.imwrite(f'pub/f/{i}a.png',(a*255).astype('uint8'),[cv2.IMWRITE_PNG_COMPRESSION,1])
    return [float((b*np.arange(W)).sum()/b.sum()),top+190.]
if __name__=='__main__':
    with ProcessPoolExecutor(4) as ex: h=np.array(list(ex.map(go,range(560),chunksize=8)))
    g=np.exp(-.5*(np.arange(-12,13)/5)**2);g/=g.sum();B=[0,121,283,513,560]
    h=np.concatenate([np.stack([np.convolve(np.pad(h[a:b,k],12,'edge'),g,'valid') for k in(0,1)],1) for a,b in zip(B,B[1:])]);json.dump(h.round(1).tolist(),open('pub/head.json','w'));print(h.min(0),h.max(0))
