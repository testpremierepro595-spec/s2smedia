exec(open('mkH.py').read())
s=open('mainH.js').read()
import re
# softer curves everywhere, and the camera path itself is smoothed (not on the shaky words shot)
R("io:x=>x<.5?8*x**4:1-(-2*x+2)**4/2","io:x=>x*x*x*(x*(6*x-15)+10)")
R("1+2.35*(x-1)**3+1.35*(x-1)**2","1+1.85*(x-1)**3+.85*(x-1)**2")
R("function rig(k,u){","const GW=[-3,-2,-1,0,1,2,3].map(i=>[i/3*1.9,Math.exp(-.5*(i/3*1.9)**2)]);function rigS(c,u){const sg=c.sm??.075;if(!sg)return rig(c.k,u);const a=c.o||0,b=a+c.d;let W0=0,o=null;for(const [g,w] of GW){const r=rig(c.k,cl(u+g*sg,a,b));W0+=w;if(!o)o={p:r.p.map(v=>v*w),l:r.l.map(v=>v*w),f:r.f*w,r:r.r*w};else{r.p.forEach((v,i)=>o.p[i]+=v*w);r.l.forEach((v,i)=>o.l[i]+=v*w);o.f+=r.f*w;o.r+=r.r*w}}return{p:o.p.map(v=>v/W0),l:o.l.map(v=>v/W0),f:o.f/W0,r:o.r/W0}}\nfunction rig(k,u){")
R("const a=rig(c.k,u-.02),b=rig(c.k,u+.02)","const a=rigS(c,u-.02),b=rigS(c,u+.02)"); R("const r=rig(c.k,q);const an","const r=rigS(c,q);const an")
R("WORDS_SHOT={t:20.52,","WORDS_SHOT={sm:0,t:20.52,")
# first shot: clean warm backdrop without the stripes
R("x.fillStyle='rgba(170,90,20,.035)';for(let y=0;y<h;y+=9)x.fillRect(0,y,w,2)","")
# b-roll backdrop: deep teal stage, warm light, fine dots, slow floating light specks
R("function speaker(s,dx=0)",r'''function stageB(s,cy=0,sp=1){const g=new T.Group();s.add(g);const pl=(w,h,z,n,t,o=1)=>{const m=ord(new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,opacity:o,depthTest:false,depthWrite:false})),n);m.position.set(0,cy,z);g.add(m);return m};
 pl(70,70,-7,-12,cv(1400,1400,(x,w,h)=>{const q=x.createLinearGradient(0,0,w,h);q.addColorStop(0,'#0C4A45');q.addColorStop(.5,'#083834');q.addColorStop(1,'#052624');x.fillStyle=q;x.fillRect(0,0,w,h);for(let i=0;i<26;i++){const a=(i*.618%1)*w,b=(i*.381%1)*h,r=w*(.07+.06*((i*.27)%1)),o=i%3==0;const e=x.createRadialGradient(a,b,0,a,b,r);e.addColorStop(0,o?'rgba(255,140,60,.26)':'rgba(40,150,136,.34)');e.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=e;x.fillRect(0,0,w,h)}}));
 const dt=cv(256,256,x=>{x.fillStyle='rgba(190,235,225,.20)';for(const [a,b] of[[64,64],[192,64],[64,192],[192,192]]){x.beginPath();x.arc(a,b,2.6,0,7);x.fill()}});dt.wrapS=dt.wrapT=T.RepeatWrapping;dt.repeat.set(46,46);pl(46,46,-3.2,-11,dt);
 const sf=cv(128,128,x=>{const e=x.createRadialGradient(64,64,0,64,64,64);e.addColorStop(0,'rgba(255,236,210,1)');e.addColorStop(.25,'rgba(255,200,140,.55)');e.addColorStop(1,'rgba(255,170,100,0)');x.fillStyle=e;x.fillRect(0,0,128,128)}),L=[];for(let i=0;i<54;i++){const r=k=>{const v=Math.sin((i+1)*91.7*(k+1))*43758.5;return v-Math.floor(v)},m=ord(new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({map:sf,transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending})),r(4)>.86?8:-9);const z=r(4)>.86?lerp(1,2.4,r(5)):lerp(-4.5,-.8,r(5));m.userData={x:lerp(-4,4,r(0)),y:cy+lerp(-9,9,r(1)),z,s:lerp(.05,.17,r(2)**2),p:r(3)*6.3};g.add(m);L.push(m)}
 return t=>L.forEach(m=>{const u=m.userData;m.position.set(u.x+.18*Math.sin(t*.7+u.p),u.y+.16*t+.12*Math.cos(t*.9+u.p),u.z);m.scale.setScalar(u.s);m.material.opacity=.30+.28*Math.sin(t*1.7+u.p)})}
function speaker(s,dx=0)''')
i=s.index("function chain()"); j=s.index("const bd=backdrop(s);bd.scale.set(",i); e=s.index(";",s.index("bd.scale.set(",j)); s=s[:j]+"const sB=stageB(s,-.3)"+s[e:]
i=s.index("s.userData.up=t=>{nd.forEach",s.index("function chain()")); s=s[:i]+"s.userData.up=t=>{sB(t);nd.forEach"+s[i+len("s.userData.up=t=>{nd.forEach"):]
i=s.index("function reasons()"); j=s.index("const bd=backdrop(s);bd.scale.set(5,5,1);",i); s=s[:j]+"const sB=stageB(s,-4);"+s[j+len("const bd=backdrop(s);bd.scale.set(5,5,1);"):]
R("s.userData.up=t=>{const all=pr(t,4.62,.3,'s')","s.userData.up=t=>{sB(t);const all=pr(t,4.50,.4,'s')")
# the branch: more time for the whole tree, then the camera glides into the ARS card, which becomes the sales shot
R("top=card(s,640,600,(x,w,h)=>{white(x,w,h);img(x,IMG.ars,w/2,h/2,430)},4,{r:80})","top=card(s,620,330,(x,w,h)=>{white(x,w,h);img(x,IMG.ars,w/2,h/2,430)},4,{r:84})")
R("tube([V(0,-.6,-.1)","tube([V(0,-.4,-.1)"); R("tk.up((-.6-Y0)/6.8+.014)","tk.up((-.4-Y0)/7+.014)"); R("const y=[-.6,","const y=[-.4,")
R("t=>{const y=[-.4,NY[0]+.95,NY[1]+.95,NY[2]+.95];return lerp(lerp(lerp(y[0],y[1],pr(t,.52,.46,'s')),y[2],pr(t,T0[1]-.30,.42,'s')),y[3],pr(t,T0[2]-.30,.42,'s'))}","t=>{const y=[-.4,NY[0]+.95,NY[1]+.95,NY[2]+.95];return lerp(lerp(lerp(y[0],y[1],pr(t,.50,.56,'s')),y[2],pr(t,T0[1]-.38,.54,'s')),y[3],pr(t,T0[2]-.38,.54,'s'))}")
R("top.rotation.set(0,.06*Math.sin(t*1.3),0)","top.rotation.set(0,.06*Math.sin(t*1.3)*(1-pr(t,5.3,.4,'s')),0)"); R("top.position.set(0,.03*Math.sin(t*1.6),0)","top.position.set(0,.03*Math.sin(t*1.6)*(1-pr(t,5.3,.4,'s')),0)")
i=s.index("{t:12.32,d:5.24,s:re"); j=s.index("],tx:()=>{}}",i)
s=s[:i]+"{t:12.32,d:5.83,s:re,sm:.09,ap:.008,k:[[0,[0,.05,5.6],[0,0,0],30,.02],[.42,[0,.02,7.0],[0,-.1,0],30,0,'s'],[1.16,[1.26,-3.0,8.9],[1.14,-2.92,0],30,.014,'io'],[2.22,[1.04,-2.88,8.4],[1.14,-2.92,0],30,.004,'l'],[3.02,[-1.26,-5.6,8.9],[-1.14,-5.52,0],30,-.014,'io'],[3.52,[-1.06,-5.48,8.6],[-1.14,-5.52,0],30,-.004,'l'],[4.26,[1.24,-8.2,8.9],[1.14,-8.12,0],30,.014,'io'],[4.44,[1.18,-8.14,8.8],[1.14,-8.12,0],30,.012,'l'],[5.02,[.12,-4.2,19.6],[0,-4.16,0],30,0,'io'],[5.40,[.02,-4.18,19.2],[0,-4.16,0],30,0,'l'],[5.83,[0,0,6.0],[0,0,0],30,0,'io']"+s[j:]
# sales: starts on the same ARS card, backdrop melts from teal to orange
R("SALES_SHOT={t:17.56,d:2.96,","SALES_SHOT={t:18.15,d:2.37,"); R("[[0,[0,1.55,5.2],[0,1.55,0],30,-.05],[.62,","[[0,[0,1.54,6.0],[0,1.54,0],30,0],[.70,")
R("[2.62,[-.14,.0,9.75],[0,.0,0],30,.008,'l'],[2.96,","[2.02,[-.12,.0,9.8],[0,.0,0],30,.006,'l'],[2.37,"); R("fl:t=>pr(t,2.84,.12,'l'),fc:'#FFF4E8'","fl:t=>pr(t,2.21,.16,'s'),fc:'#0A4A44'")
R("t,.95,2.6,1600","t,.78,2.0,1600"); R("const a=E.back(cl((t+.06)/.42)),b=E.back(cl((t-.20)/.5)),w=Math.sin(t*2.1)","const a=1,b=E.o(cl((t-.18)/.7)),w=Math.sin(t*2.1)")
R("bg.position.z=-5;s.add(bg);\n const back","bg.position.z=-5;s.add(bg);const tb=ord(new T.Mesh(new T.PlaneGeometry(60,60),new T.MeshBasicMaterial({color:'#083B37',transparent:true,depthTest:false,depthWrite:false})),-19);tb.position.z=-4.9;s.add(tb);\n const back"); R("draw(t);back(t);","tb.material.opacity=1-pr(t,.02,.5,'s');draw(t);back(t);")
R("top.userData.ring(pr(t,.1,.6,'io'));pn","top.userData.ring(1);pn")
# joins: same teal on both sides instead of a white flash
i=s.index("t:4.84,d:1.99"); j=s.index("fc:'#FFF1E0'",i); s=s[:j]+"fc:'#083834'"+s[j+len("fc:'#FFF1E0'"):]
i=s.index("{t:6.83,d:4.49,s:ch,"); s=s[:i]+"{t:6.83,d:4.49,s:ch,sm:.09,fl:t=>Math.max(1-pr(t,0,.14,'s'),pr(t,4.33,.16,'s')),fc:'#083834',"+s[i+len("{t:6.83,d:4.49,s:ch,"):]
i=s.index("{t:11.32,d:1.0,"); s=s[:i]+"{t:11.32,d:1.0,fl:t=>Math.max(1-pr(t,0,.14,'s'),pr(t,.86,.14,'s')),fc:'#083834',"+s[i+len("{t:11.32,d:1.0,"):]
R("{t:12.32,d:5.83,s:re,","{t:12.32,d:5.83,s:re,fl:t=>1-pr(t,0,.16,'s'),fc:'#083834',")
R('C1=1.62','C1=1.46')
R('.material.opacity=.95*up','.material.opacity=.55*up')
open('mainI.js','w').write(s)
