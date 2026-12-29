# own-design rupee-style note, not a copy of a real one: no portrait, no bank name, no emblem
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=2048,900;rng=np.random.default_rng(2);X,Y=np.meshgrid(np.arange(W),np.arange(H))
def face(back):
    base=np.zeros((H,W,3),'float32')+np.array([190,198,180],'float32') # stone paper
    g=(X/W);base=base*(1-.35*np.exp(-((g-.5)/.22)**2))[...,None]+np.array([176,190,160],'float32')*(.35*np.exp(-((g-.5)/.22)**2))[...,None]
    base+=np.array([10,-6,-14],'float32')*np.clip((g-.72)*3,0,1)[...,None]
    im=Image.fromarray(np.clip(base,0,255).astype('uint8')).convert('RGBA')
    S=2;ov=Image.new('RGBA',(W*S,H*S));d=ImageDraw.Draw(ov)
    def curve(f,c,w=2):
        t=np.linspace(0,1,900);p=[(x*S,y*S) for x,y in zip(*f(t))];d.line(p,fill=c,width=w)
    for k in range(46):  # wave ground
        curve(lambda t,k=k:(t*W,H/2+(k-23)*20+26*np.sin(t*21+k*.32)+11*np.sin(t*57-k*.5)),(96,112,96,70),2)
    def ros(cx,cy,R,c,n=36,a=9,w=2):
        for k in range(n):
            th=np.linspace(0,2*np.pi,700);r=R*(.55+.45*np.cos(a*th/2+k*2*np.pi/n)**2)*(.35+.65*k/n);d.line([((cx+r_*np.cos(q))*S,(cy+r_*np.sin(q))*S) for r_,q in zip(r,th)],fill=c,width=w)
    ros(W*.5,H*.5,330,(74,96,84,120));ros(W*.5,H*.5,205,(120,84,60,130),24,14);ros(W*.86,H*.33,150,(150,92,50,120),22,8);ros(W*.13,H*.68,150,(66,100,96,130),22,10)
    for i in range(3): d.rectangle([(26+i*9)*S,(26+i*9)*S,(W-26-i*9)*S,(H-26-i*9)*S],outline=(78,92,84,210-i*50),width=5-i)
    for y0 in(52,H-92):
        for k in range(64): x=70+k*30;d.polygon([(x*S,(y0+20)*S),((x+14)*S,y0*S),((x+28)*S,(y0+20)*S),((x+14)*S,(y0+40)*S)],outline=(84,98,90,170))
    # building silhouette with columns, fine hatching
    bx,by=W*.5-300,H*.5+150
    if back:
        d.rectangle([bx*S,(by-34)*S,(bx+600)*S,by*S],fill=(86,98,92,225));d.polygon([(bx-10)*S,(by-250)*S,(bx+300)*S,(by-372)*S,(bx+610)*S,(by-250)*S],fill=(96,108,100,230))
        for i in range(9): x=bx+18+i*66;d.rectangle([x*S,(by-246)*S,(x+34)*S,(by-34)*S],fill=(92,104,97,230));[d.line([(x+j)*S,(by-244)*S,(x+j)*S,(by-36)*S],fill=(170,178,166,150),width=2) for j in range(4,34,6)]
    else:
        d.ellipse([(W*.5-190)*S,(H*.5-190)*S,(W*.5+190)*S,(H*.5+190)*S],fill=(178,186,170,235),outline=(74,88,80,255),width=8)
    im.alpha_composite(ov.resize((W,H),Image.LANCZOS));d=ImageDraw.Draw(im)
    F=lambda s:ImageFont.truetype(P,s)
    def rup(cx,cy,h,c,w):
        k=h/100;q=lambda x,y:(cx+x*k,cy+y*k);d.line([q(-32,-44),q(34,-44)],fill=c,width=w);d.line([q(-32,-17),q(34,-17)],fill=c,width=w);t=np.linspace(-np.pi/2,np.pi/2,40);d.line([q(-32,-44),q(-8,-44)]+[q(-8+26*np.cos(a),-18+26*np.sin(a)) for a in t]+[q(-28,8),q(22,52)],fill=c,width=w,joint='curve')
    if not back: rup(W*.5,H*.5,250,(58,74,66,255),32)
    for (x,y,s,c) in((W*.745,H*.70,158,(150,76,32,255)),(W*.055,H*.10,96,(60,78,70,255)),(W*.055,H*.745,110,(60,78,70,255))):
        rup(x+s*.28,y+s*.60,s*.72,c,int(s*.085));d.text((x+s*.62,y),'500',font=F(s),fill=c)
    # security thread, serial, watermark
    a=np.array(im.convert('RGB')).astype('float32');tx=int(W*(.655 if not back else .345))
    th=np.clip(1-np.abs(X-tx)/13,0,1)>0;seg=((Y//58)%2==0)|(np.abs(X-tx)<5);col=np.where((Y%116<58)[...,None],np.array([54,142,112.]),np.array([72,110,160.]));a=np.where((th&seg)[...,None],col,a)
    wm=np.exp(-(((X-W*.245)/150.)**2+((Y-H*.46)/220.)**2)**2);a=a+(wm*16)[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype('uint8'));d=ImageDraw.Draw(im)
    for (x,y) in((W*.70,H*.085),(W*.42,H*.90)): 
        for i,ch in enumerate('5AY 550218'): d.text((x+i*34,y-6-i*.6),ch,font=F(40+i),fill=(40,44,52) if not back else (150,50,40))
    a=np.array(im).astype('float32')
    n=cv2.GaussianBlur(rng.standard_normal((H,W)).astype('float32'),(0,0),1.1)*7;big=cv2.resize(rng.standard_normal((9,20)).astype('float32'),(W,H),interpolation=cv2.INTER_CUBIC)*5;a+=(n+big)[...,None];m_=a.mean(2,keepdims=True);a=m_+(a-m_)*1.45
    a[:,W//2-2:W//2+2]*=.90;a[:,W//2+2:W//2+5]*=1.05
    return np.clip(a,0,255).astype('uint8')
import glob,subprocess
P='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
import os
if not os.path.exists(P): P=subprocess.check_output("fc-list : file | grep -i bold | head -1 | cut -d: -f1",shell=True,text=True).strip()
for n,b in(('front',0),('back',1)): Image.fromarray(face(b)).save(f'/tmp/claude-0/s/523591589636/scratchpad/bl/note_{n}.png')
Image.fromarray(np.vstack([face(0),face(1)])).resize((1024,900)).save('/tmp/claude-0/s/523591589636/scratchpad/bl/t/note.png')
