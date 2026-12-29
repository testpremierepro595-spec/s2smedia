# own geometric cement-tile designs, symmetric so they join up on the floor
import numpy as np,math
from PIL import Image,ImageDraw,ImageFilter
S=1600;rng=np.random.default_rng(3)
def tile(c,kind):
    bg,a,b,d=c;im=Image.new('RGB',(S,S),bg);D=ImageDraw.Draw(im);C=S/2
    def pet(cx,cy,r,w,ang,f):
        P=[]
        for t in np.linspace(0,math.pi,40): P.append((r*t/math.pi, w*math.sin(t)**1.0))
        for t in np.linspace(math.pi,0,40): P.append((r*t/math.pi,-w*math.sin(t)))
        q=[(cx+x*math.cos(ang)-y*math.sin(ang),cy+x*math.sin(ang)+y*math.cos(ang)) for x,y in P];D.polygon(q,fill=f)
    circ=lambda x,y,r,f:D.ellipse([x-r,y-r,x+r,y+r],fill=f)
    if kind==0:
        for x in(0,S):
            for y in(0,S):
                for r,f in((620,a),(560,bg),(500,b),(330,bg),(290,d),(150,bg),(90,a)): circ(x,y,r,f)
        for k in range(8): pet(C,C,430 if k%2==0 else 330,88 if k%2==0 else 64,k*math.pi/4,d if k%2 else a)
        circ(C,C,95,bg);circ(C,C,62,b)
    elif kind==1:
        D.polygon([(C,0),(S,C),(C,S),(0,C)],fill=a);D.polygon([(C,150),(S-150,C),(C,S-150),(150,C)],fill=bg);D.polygon([(C,215),(S-215,C),(C,S-215),(215,C)],fill=b)
        for k in range(8): pet(C,C,470,92,k*math.pi/4,bg)
        for k in range(8): pet(C,C,390,52,k*math.pi/4,d)
        circ(C,C,110,a);circ(C,C,60,bg)
        for x in(0,S):
            for y in(0,S): circ(x,y,330,d);circ(x,y,265,bg);circ(x,y,190,b);circ(x,y,90,bg)
    else:
        for x in(0,S):
            for y in(0,S):
                for r,f in((800,b),(715,bg),(650,a)): circ(x,y,r,f)
                for k in range(16): pet(x,y,600,62,k*math.pi/8,bg)
                circ(x,y,210,d);circ(x,y,120,bg)
        D.polygon([(C+260*math.cos(i*math.pi/4)*(1 if i%2==0 else .5),C+260*math.sin(i*math.pi/4)*(1 if i%2==0 else .5)) for i in range(8)],fill=d);circ(C,C,60,bg)
    im=im.resize((800,800),Image.LANCZOS);x=np.asarray(im).astype('float32');n=Image.fromarray((rng.random((800,800))*255).astype('uint8'))
    g1=np.asarray(n.filter(ImageFilter.GaussianBlur(1))).astype('float32')-127;g2=np.asarray(Image.fromarray((rng.random((9,9))*255).astype('uint8')).resize((800,800),Image.BICUBIC)).astype('float32')-127
    x=x*(1+g1[...,None]*.0011+g2[...,None]*.0007);Image.fromarray(np.clip(x,0,255).astype('uint8'));return Image.fromarray(np.clip(x,0,255).astype('uint8'))
cr=(238,226,202);W=[(cr,(20,104,98),(222,122,40),(122,38,34)),(cr,(178,58,38),(236,176,62),(24,74,92)),(cr,(28,78,122),(116,176,168),(224,150,50)),(cr,(226,158,36),(38,92,70),(150,48,40)),(cr,(98,42,60),(206,120,96),(40,96,104)),(cr,(44,100,66),(200,196,120),(196,84,44))]
i=0
for w in W:
    for k in(0,1): tile(w,k).save(f'tex/m{i}.png');i+=1
tile((cr,(18,98,92),(228,124,36),(116,34,32)),2).save('tex/final.png')
g=Image.new('RGB',(800,800),(186,180,170));a=np.asarray(g).astype('float32')+(np.asarray(Image.fromarray((rng.random((14,14))*255).astype('uint8')).resize((800,800),Image.BICUBIC)).astype('float32')-127)[...,None]*.10+(rng.random((800,800,1))-.5)*9;Image.fromarray(np.clip(a,0,255).astype('uint8')).save('tex/plain.png')
sh=Image.new('RGB',(1600,400))
for j,n in enumerate(('m0','m1','m2','m5','m6','m9','final','plain')): sh.paste(Image.open(f'tex/{n}.png').resize((200,200)),((j%8)*200,0))
sh.crop((0,0,1600,200)).save('t/tex.png')
