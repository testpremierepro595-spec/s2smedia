import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('rvm.onnx',providers=['CPUExecutionProvider']);B=[0,121,283,560]
B=[0,121,283,513,560]
for a,b in zip(B,B[1:]):
    r=[np.zeros((1,1,1,1),'float32')]*4
    for i in [a]*5+list(range(a,b)):
        if 443<i<508: continue
        im=cv2.imread(f'raw/{i}.png');x=im[...,::-1].astype('float32').transpose(2,0,1)[None]/255
        fg,p,*r=s.run(None,dict(src=x,r1i=r[0],r2i=r[1],r3i=r[2],r4i=r[3],downsample_ratio=np.array([.375],'float32')))
        cv2.imwrite(f'r/{i}.png',(p[0,0]*255).astype('uint8'));cv2.imwrite(f'r/{i}f.jpg',(fg[0].transpose(1,2,0)[...,::-1]*255).astype('uint8'),[1,96])
    print(b,flush=True)
