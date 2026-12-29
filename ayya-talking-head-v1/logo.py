import cv2,numpy as np
im=cv2.imread('lg.png').astype('float32');BG=np.array([160,129,120.],'float32')
def key(x0,x1,y0,y1,out,rod=None):
    c=im[y0:y1,x0:x1];d=np.linalg.norm(c-BG,axis=2);s=(d>70).astype('float32')
    solid=cv2.erode(s,np.ones((3,3)))
    solid=np.maximum(solid,s*(cv2.dilate(solid,np.ones((3,3)))==0))
    F=np.zeros_like(c);W=np.zeros(d.shape,'float32')
    for sg in(.7,1.3,2.5):
        w=cv2.GaussianBlur(solid,(0,0),sg);e=cv2.GaussianBlur(c*solid[...,None],(0,0),sg)/np.maximum(w,1e-4)[...,None];m=(W==0)&(w>.02);F[m]=e[m];W[m]=1
    v=F-BG;a=np.clip(((c-BG)*v).sum(2)/np.maximum((v*v).sum(2),1),0,1);a[W==0]=0;a[solid>0]=1
    C=np.where((solid>0)[...,None],c,np.where((W>0)[...,None],F,c))
    if rod:
        r0,r1,q0,q1=rod;a[r0:r1,q0:q1]=1;C[r0:r1,q0:q1]=c[r0:r1,q0:q1]
    k=6;A=cv2.GaussianBlur(cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC),(0,0),2.6);A=np.clip((A-.5)*2.2+.5,0,1);C=cv2.resize(C,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);C=C+(C-cv2.GaussianBlur(C,(0,0),4))*.35
    cv2.imwrite(out,np.dstack([np.clip(C,0,255),A*255]).astype('uint8'))
key(2,322,32,298,'pub/ars.png',(224-32,248-32,14-2,307-2));key(690,950,28,292,'pub/ayya.png')
A=[]
for n in('ars','ayya'):
    q=cv2.imread(f'pub/{n}.png',-1).astype('float32');a=q[...,3:]/255;A.append(cv2.resize(q[...,:3]*a+255*(1-a),(960,960)))
cv2.imwrite('lt.png',np.hstack(A).astype('uint8'))
