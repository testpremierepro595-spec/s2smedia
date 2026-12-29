exec(open('mkA.py').read())
s=open('mainA.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
i=s.index("// ---------- shot 1:"); j=s.index("// ---------- full screen speaker",i); s=s[:i]+open('choose.js').read()+s[j:]
R("['AYYA Steel','Our distributorship'","['AYYA Steel','Distributor'")
R("const at_=[-.3,2.72,3.98];","const at_=[-.3,2.72,3.98],AB=card(s,176,176,(x,w,h)=>{white(x,w,h);img(x,IMG.ars,w/2,h/2,128)},2.85,{r:46});")
R("const f=pr(t,at_[1],.55,'io')","place(AB,540,lerp(-200,146,E.back(cl((t-.12)/.5))),-.35);lit(AB,1);const f=pr(t,at_[1],.55,'io')")
R("lerp(-430,418+46*Math.abs(d),a)","lerp(-430,520+30*Math.abs(d),a)"); R("lerp(.86,1.12,v));g.rotation.set(0,-.34","lerp(.80,.98,v));g.rotation.set(0,-.34")
R("[830,520],[985,190]]","[820,540],[925,215]]"); i=s.index("x.translate(e.x,e.y);x.rotate(Math.atan2(d.y,d.x));"); j=s.index("x.restore()",i); s=s[:i]+s[j:]
R("m.scale.setScalar(1.035);s.add(m);","m.scale.setScalar(1.035);s.add(m);const AY=card(s,190,190,(x,w,h)=>{white(x,w,h);img(x,IMG.ayya,w/2,h/2,158)},2.7,{r:48});")
R("m.visible=u>.004&&o>0;","m.visible=u>.004&&o>0;AY.visible=m.visible;"); R("const n=Math.max(1,Math.floor(160*u)),e=S[n],d=S[n].clone().sub(S[n-1]);","const n=Math.max(1,Math.floor(160*u)),e=S[n];place(AY,e.x,e.y,-.3,lerp(.6,1,cl(u*3)));lit(AY,1,o);")
open('mainC.js','w').write(s)
