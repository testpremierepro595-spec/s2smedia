import cv2,numpy as np
im=cv2.imread('/tmp/claude-0/s/523591589636/scratchpad/img/c011.img').astype('float32');c=im[34:141,16:314];BG=np.array([160,129,120.],'float32')
k=16;C=cv2.resize(c,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);BL=np.array([160,75,12.]);RD=np.array([36,28,237.])
d=np.stack([np.linalg.norm(C-v,axis=2) for v in(BG,BL,RD)],2);l=d.argmin(2)
def sm(m,s): 
    a=cv2.GaussianBlur(m.astype('float32'),(0,0),s);return np.clip((a-.5)*9+.5,0,1)
def clean(m,mn):
    n,q,st,_=cv2.connectedComponentsWithStats(m.astype('uint8'));o=np.zeros(m.shape,bool)
    for i in range(1,n):
        if st[i,4]>mn:o|=q==i
    return o
r=clean(l==2,3000);b=clean((l==1),3000);b=~clean(~b,1500)
# blue/red mix pixels between white gap are neither; keep them out
R,B=sm(r,8),sm(b&~r,8);A=np.maximum(R,B);col=(np.array([38,30,232.])*R[...,None]+np.array([158,74,10.])*(1-R[...,None]))
o=np.dstack([col,A*255]).astype('uint8');ys,xs=np.where(A>.5);o=o[ys.min()-6:ys.max()+6,xs.min()-6:xs.max()+6];o=cv2.resize(o,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA);print(o.shape);cv2.imwrite('/tmp/claude-0/s/523591589636/scratchpad/w/pub/ars2.png',o)
a=o[...,3:]/255.;cv2.imwrite('/tmp/claude-0/s/523591589636/scratchpad/bl/t/logo.png',cv2.resize((o[...,:3]*a+255*(1-a)).astype('uint8'),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
