exec(open('mkA.py').read())
s=open('mainA.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index("// ---------- shot 1:"); j=s.index("// ---------- full screen speaker",i); s=s[:i]+open('choose.js').read()+s[j:]
R("['AYYA Steel','Our distributorship'","['AYYA Steel',''"); R("c.fillText(a,344,186)","c.fillText(a,344,i==2?215:186)"); R("'Comes to our distributorship'","'Comes to us'")
i=s.index("// ---------- three reasons"); j=s.index("// ---------- b-roll: orders",i); s=s[:i]+open('tree.js').read()+s[j:]
R("const seg=(x,u,n=560)=>{x.strokeStyle=u>0?Y:","let ICC=Y;const seg=(x,u,n=560)=>{x.strokeStyle=u>0?ICC:")
R("const L=layer(290,290,n+.2","const q0=290*Math.max(1,o.ic[3]),L=layer(q0,q0,n+.2")
R("const ic={person:","const ic={gear:(x,u=1)=>{seg(x,u,900);x.beginPath();for(let i=0;i<=16;i++){const a=i/16*6.2832,b=a+.196,r=i%2?62:88;if(i==16)break;x.lineTo(r*Math.cos(a-.15),r*Math.sin(a-.15));x.lineTo(r*Math.cos(a+.15),r*Math.sin(a+.15))}x.closePath();x.stroke();x.beginPath();x.arc(0,0,27,0,6.3);x.stroke()},plan:(x,u=1)=>{seg(x,u,900);x.beginPath();x.roundRect(-66,-86,132,172,16);x.stroke();for(const [y,w] of[[-40,34],[0,34],[40,8]]){x.beginPath();x.moveTo(-34,y);x.lineTo(w,y);x.stroke()}},person:")
i=s.index(" {t:12.32,"); j=s.index("SALES_SHOT,",i)
s=s[:i]+""" {t:12.32,d:5.24,s:re,ap:.010,k:[[0,[0,.1,5.4],[0,.02,0],30,.03],[.50,[0,.05,7.6],[0,0,0],30,0,'o'],[1.12,[1.28,-3.05,8.9],[1.14,-2.92,0],30,.025,'io'],[2.34,[1.04,-2.86,8.35],[1.14,-2.92,0],30,.004,'l'],[3.02,[-1.28,-5.65,8.9],[-1.14,-5.52,0],30,-.02,'io'],[3.62,[-1.04,-5.46,8.45],[-1.14,-5.52,0],30,-.004,'l'],[4.26,[1.28,-8.25,8.9],[1.14,-8.12,0],30,.02,'io'],[4.60,[1.1,-8.1,8.75],[1.14,-8.12,0],30,.01,'l'],[5.02,[.15,-4.4,20.6],[0,-4.36,0],30,0,'io'],[5.24,[0,-4.36,20.0],[0,-4.36,0],30,0,'l']],tx:()=>{}},
 """+s[j:]
R("[830,520],[985,190]]","[820,540],[925,215]]"); i=s.index("x.translate(e.x,e.y);x.rotate(Math.atan2(d.y,d.x));"); j=s.index("x.restore()",i); s=s[:i]+s[j:]
R("m.scale.setScalar(1.035);s.add(m);","m.scale.setScalar(1.035);s.add(m);const AY=card(s,190,190,(x,w,h)=>{white(x,w,h);img(x,IMG.ayya,w/2,h/2,158)},2.7,{r:48});")
R("m.visible=u>.004&&o>0;","m.visible=u>.004&&o>0;AY.visible=m.visible;"); R("const n=Math.max(1,Math.floor(160*u)),e=S[n],d=S[n].clone().sub(S[n-1]);","const n=Math.max(1,Math.floor(160*u)),e=S[n];place(AY,e.x,e.y,-.3,lerp(.6,1,cl(u*3)));lit(AY,1,o);")
open('mainC.js','w').write(s)
