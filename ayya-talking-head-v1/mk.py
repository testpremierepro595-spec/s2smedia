import re
s=open('scenes_v1.js').read()
def R(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
def cut(a,z,new):
    global s
    i=s.index(a); j=s.index(z,i); s=s[:i]+new+'\n'+s[j:]
R("`f/${i}a.jpg`","`f/${i}a.png`")
# ---- text: whole words, blur + rise, no typewriter
cut("// big word behind the head","// ---------- overlay text in front",r'''// big word(s) behind the head: each word comes out of a blur and rises
function word3(s,txt,size,o={}){const g=new T.Group();s.add(g);const f='pfb',c=document.createElement('canvas').getContext('2d');c.font=`${size}px ${f}`;c.letterSpacing=(-size*.02)+'px';const ws=txt.split(' '),sp=size*.24,wd=ws.map(w=>c.measureText(w).width),tot=wd.reduce((a,b)=>a+b+sp,-sp);let x0=-tot/2;
 const L=ws.map((w,i)=>{const pad=size*.42,W_=wd[i]+pad*2,H_=size*1.7,k=2,t=cv(W_*k,H_*k),x=t.image.getContext('2d'),m=ord(new T.Mesh(new T.PlaneGeometry(W_*U,H_*U),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,depthTest:false})),o.n||3);let last=-1;m.userData={x:(x0+wd[i]/2)*U,draw:b=>{b=Math.round(b*2)/2;if(b===last)return;last=b;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,t.image.width,t.image.height);x.setTransform(k,0,0,k,0,0);x.filter=b>.4?`blur(${b*k}px)`:'none';x.font=`${size}px ${f}`;x.letterSpacing=(-size*.02)+'px';x.textBaseline='middle';const q=x.createLinearGradient(0,size*.5,0,size*1.25);q.addColorStop(0,o.c1||'#FFFFFF');q.addColorStop(1,o.c2||'#FFB074');x.fillStyle=q;x.shadowColor='rgba(0,8,8,.42)';x.shadowBlur=size*.10*k;x.fillText(w,pad,H_/2);t.needsUpdate=true}};x0+=wd[i]+sp;g.add(m);return m});
 g.userData.up=(t,t0,t1=99,st=.13)=>L.forEach((m,i)=>{const a=E.rise(cl((t-t0-i*st)/.85)),b=E.i(cl((t-t1-i*.05)/.34));m.userData.draw(size*.13*(1-a)+size*.09*b);const z=lerp(.93,1,a);m.scale.set(z,z,1);m.position.set(m.userData.x*z,(-size*.26*(1-a)+size*.16*b)*U,0);m.material.opacity=cl(a*1.25)*(1-b);m.visible=m.material.opacity>.002});return g}''')
cut("function hero(x","function arc(x",r'''// one word: blur -> sharp, rise, soft scale. leaves the same way
function wr(x,str,cx,y,a,b,s,fill){if(a<=.002||b>=1)return;x.save();x.globalAlpha=cl(a*1.25)*(1-b);const bl=s*.16*(1-a)+s*.11*b;if(bl>.4)x.filter=`blur(${bl*K_}px)`;const z=lerp(.94,1,a);x.translate(cx,y+s*.34*(1-a)-s*.2*b);x.scale(z,z);x.textAlign='center';fill(x);x.fillText(str,0,0);x.restore()}
function line(x,str,y,t,t0,t1,s,o){const ws=str.split(' '),sp=o.sp??s*.24,wd=ws.map(w=>x.measureText(w).width);let q=540-wd.reduce((a,b)=>a+b+sp,-sp)/2;ws.forEach((w,i)=>{wr(x,w,q+wd[i]/2,y,E.rise(cl((t-t0-i*o.st)/o.d)),E.i(cl((t-t1-i*.04)/.32)),s,o.fill);q+=wd[i]+sp})}
function hero(x,big,small,t,t0,t1,y,o={}){if(t<t0||t>t1+.6)return;x.save();x.textBaseline='alphabetic';const s=o.size||128;pf(x,s);line(x,big,y,t,t0,t1,s,{st:.11,d:.8,fill:c=>{const g=c.createLinearGradient(0,-s*.78,0,s*.12);g.addColorStop(0,'#FFFFFF');g.addColorStop(.35,'#FFF1E2');g.addColorStop(1,'#FF9A4A');c.fillStyle=g;c.shadowColor='rgba(0,14,14,.85)';c.shadowBlur=34*K_;c.shadowOffsetY=5*K_}});
 if(small){pop(x,46);line(x,small,y+74,t,t0+.26,t1+.03,46,{st:.08,d:.7,sp:13,fill:c=>{c.fillStyle='#fff';c.shadowColor='rgba(0,14,14,.95)';c.shadowBlur=20*K_}})}x.restore()}
// label: the box opens from the centre, then the words settle in it
function pill(x,str,t,t0,t1,y,lt=0){if(t<t0||t>t1+.4)return;const o=E.i(cl((t-t1)/.3)),k=E.rise(cl((t-t0)/.6));x.save();pf(x,66);x.textBaseline='middle';const w=x.measureText(str).width+84,ww=lerp(108,w,k),h=116;x.globalAlpha=cl((t-t0)/.14)*(1-o);if(o>.02)x.filter=`blur(${12*o*K_}px)`;x.translate(0,-16*o);x.shadowColor='rgba(120,50,0,.34)';x.shadowBlur=34*K_;x.shadowOffsetY=14*K_;const g=x.createLinearGradient(540-w/2,0,540+w/2,0);g.addColorStop(0,lt?'#FFFFFF':'#F96400');g.addColorStop(1,lt?'#FFF3E6':'#FF9433');x.fillStyle=g;x.beginPath();x.roundRect(540-ww/2,y-h/2,ww,h,30);x.fill();x.shadowColor='transparent';x.save();x.clip();line(x,str,y+4,t,t0+.12,99,66,{st:.09,d:.62,fill:c=>{c.fillStyle=lt?MD:'#fff'}});x.restore();x.restore()}''')
R("const a=E.rise(cl((t-t0)/.55));let q=an","const a=E.rise(cl((t-t0)/.8));let q=an")
R("const bl=14*(1-a);if(bl>.4)x.filter=`blur(${bl}px)`","const bl=15*(1-a);if(bl>.4)x.filter=`blur(${bl*K_}px)`")
# ---- cards: icon draws itself, active card gets a drawn ring
R("g.userData={m,st,w,h};return g}",r'''g.userData={m,st,w,h};
 const layer=(W_,H_,nn,px,py)=>{const k=2,t=cv(W_*k,H_*k),q=ord(new T.Mesh(new T.PlaneGeometry(W_*U,H_*U),new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,depthTest:false})),nn);q.position.set((px-w/2)*U,(h/2-py)*U,.012);g.add(q);let last;return{q,paint:(key,f)=>{if(key===last)return;last=key;const x=t.image.getContext('2d');x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,t.image.width,t.image.height);x.setTransform(k,0,0,k,W_*k/2,H_*k/2);f(x);t.needsUpdate=true}}};
 if(o.ic){const L=layer(290,290,n+.2,o.ic[1],o.ic[2]);g.userData.im=L.q;g.userData.icon=(u,w_=0)=>{const a=Math.round(cl(u)*200)/200,b=Math.round(w_*100)/100;L.paint(a+'|'+b,x=>{x.scale(o.ic[3],o.ic[3]);x.strokeStyle=Y;x.fillStyle=Y;x.lineWidth=11;x.lineJoin=x.lineCap='round';if(a>0)ic[o.ic[0]](x,a,b)})}}
 {const L=layer(w+60,h+60,n+.12,w/2,h/2);g.userData.rg=L.q;g.userData.ring=(u,c=Y)=>{const a=Math.round(cl(u)*150)/150;L.q.visible=a>0;L.paint(a+c,x=>{if(a<=0)return;const P=2*(w+h)-8*r+2*Math.PI*r;x.strokeStyle=c;x.lineWidth=9;x.lineCap='round';x.setLineDash([P*a/2,P]);for(const s_ of[1,-1]){x.save();x.scale(s_,1);x.beginPath();x.moveTo(0,h/2);x.lineTo(w/2-r,h/2);x.arc(w/2-r,h/2-r,r,Math.PI/2,0,true);x.lineTo(w/2,-h/2+r);x.arc(w/2-r,-h/2+r,r,0,-Math.PI/2,true);x.lineTo(0,-h/2);x.stroke();x.restore()}})}}
 return g}''')
R("g.userData.st.material.opacity=.3*op*v};","g.userData.st.material.opacity=.3*op*v;for(const n of['im','rg']){const m=g.userData[n];if(m){n=='im'&&m.material.color.setRGB(k,k,k);m.material.opacity=op}}};")
cut("const ic={","const icon=",r'''const seg=(x,u,n=560)=>{x.strokeStyle=u>0?Y:'rgba(0,0,0,0)';x.setLineDash([Math.max(.01,u*n),4000])};
const ic={person:(x,u=1)=>{seg(x,u,230);x.beginPath();x.arc(0,-34,34,-1.57,4.9);x.stroke();seg(x,cl(u*1.4-.4),230);x.beginPath();x.arc(0,78,70,Math.PI*1.03,Math.PI*1.97);x.stroke()},
shop:(x,u=1)=>{const a=cl(u*2),b=cl(u*2-.7),c=cl(u*2-1);seg(x,a,460);x.beginPath();x.moveTo(-80,-60);x.lineTo(80,-60);x.lineTo(100,-10);x.lineTo(-100,-10);x.closePath();x.stroke();for(let i=0;i<4;i++){seg(x,cl(b*1.8-i*.25),80);x.beginPath();x.arc(-75+i*50,-10,25,Math.PI,0,true);x.stroke()}seg(x,c,390);x.beginPath();x.moveTo(-78,20);x.lineTo(-78,88);x.lineTo(78,88);x.lineTo(78,20);x.stroke();seg(x,c,190);x.beginPath();x.moveTo(12,88);x.lineTo(12,38);x.lineTo(52,38);x.lineTo(52,88);x.stroke()},
helmet:(x,u=1)=>{seg(x,cl(u*1.6),250);x.beginPath();x.arc(0,18,78,Math.PI,0);x.stroke();seg(x,cl(u*1.6-.3),220);x.beginPath();x.moveTo(-108,20);x.lineTo(108,20);x.stroke();for(const q of[-24,24]){seg(x,cl(u*2-.8),50);x.beginPath();x.moveTo(q,-54);x.lineTo(q,-10);x.stroke()}seg(x,cl(u*2-1),150);x.beginPath();x.arc(0,30,50,.15,Math.PI-.15);x.stroke()},
team:(x,u=1)=>{[[-72,.72],[72,.72],[0,1]].forEach(([a,k],i)=>{const v=E.back(cl(u*2-i*.45));if(v<=0)return;x.save();x.translate(a,(k<1?14:0)+40*(1-v));x.scale(k*v,k*v);x.globalAlpha=cl(v);x.save();x.fillStyle='#FFE9D2';x.beginPath();x.arc(0,-34,40,0,7);x.fill();x.restore();ic.person(x,1);x.restore()})},
gift:(x,u=1,w=0)=>{seg(x,cl(u*1.7),560);x.strokeRect(-84,-22,168,108);seg(x,cl(u*2-.8),110);x.beginPath();x.moveTo(0,-20);x.lineTo(0,86);x.stroke();x.save();x.translate(0,-34*w);x.rotate(-.10*w);x.save();x.setLineDash([]);x.fillStyle='#FFE9D2';x.globalAlpha=w>0?1:0;x.fillRect(-98,-58,196,38);x.restore();seg(x,cl(u*1.8-.35),470);x.strokeRect(-98,-58,196,38);for(const q of[-1,1]){seg(x,cl(u*2-1),260);x.beginPath();x.moveTo(0,-58);x.bezierCurveTo(q*20,-120,q*90,-112,q*62,-62);x.stroke()}x.restore()}};''')
# ---- shot 1: marks draw themselves, chosen card gets its ring
cut(" const mark=(ok)=>{"," s.userData.up=t=>{const o=pr(t,.22",r''' const mark=ok=>{const t=cv(390,390),x=t.image.getContext('2d'),m=ord(new T.Mesh(new T.PlaneGeometry(130*U,130*U),new T.MeshBasicMaterial({map:t,transparent:true,depthTest:false,depthWrite:false})),2.6);let l=-1;m.userData.draw=u=>{u=Math.round(u*60)/60;if(u===l)return;l=u;x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,390,390);x.scale(1.5,1.5);x.setLineDash([]);x.fillStyle=ok?'#12A150':'#E5322D';x.beginPath();x.arc(130,130,104,0,7);x.fill();x.lineWidth=12;x.strokeStyle='#fff';x.stroke();x.lineWidth=24;x.lineCap=x.lineJoin='round';if(u>0){if(ok){x.setLineDash([u*150,900]);x.beginPath();x.moveTo(82,134);x.lineTo(116,168);x.lineTo(180,96);x.stroke()}else for(const [a,b,k] of[[92,168,cl(u*2)],[168,92,cl(u*2-1)]])if(k>0){x.setLineDash([k*110,900]);x.beginPath();x.moveTo(a,92);x.lineTo(b,168);x.stroke()}}t.needsUpdate=true};s.add(m);return m};const no=mark(0),ok=mark(1);''')
R("no.visible=n>0;ok.visible=y>0;","no.visible=n>0;ok.visible=y>0;no.userData.draw(pr(t,2.02,.3,'s'));ok.userData.draw(pr(t,3.44,.3,'s'));A_.userData.ring(0);B_.userData.ring(pr(t,2.98,.6,'io'));{const q=cl((t-2.0)/.42);A_.position.x+=.05*Math.sin(q*18.85)*(1-q)*(q>0?1:0)}")
R("hero(x,\"We don't\",'promote ARS',t,.12,2.7,1560);hero(x,'ARS','promotes everyone',t,2.96,4.5,1560,{size:190})","hero(x,\"We don't\",'promote ARS',t,.12,2.62,1580);hero(x,'ARS','promotes everyone',t,2.96,4.42,1580,{size:150})")
# ---- chain
R("ware',-.75","ayya',-.75")
i=s.index("=>{const g=card(s,760,430,"); j=s.index("},4);g.position.set(x,y,z)",i)
s=s[:i]+"=>{const g=card(s,760,430,(c,w,h)=>{white(c,w,h);c.fillStyle='#FFE9D2';c.beginPath();c.roundRect(44,85,260,260,60);c.fill();if(i==2)img(c,IMG.ayya,174,215,210);c.textAlign='left';c.textBaseline='middle';c.fillStyle=MD;pf(c,i==2?72:84);c.fillText(a,344,186);c.fillStyle='#7a6654';pop(c,38,0);c.fillText(b,344,268)},4,i<2?{ic:[k,174,215,.95]}:{});g.position.set(x,y,z)"+s[j+len("},4);g.position.set(x,y,z)"):]
R("['Our distributorship','AYYA Steel'","['AYYA Steel','Our distributorship'")
R("lit(g,Math.max(all,i==cur?1:lerp(1,.35,pr(t,on[Math.min(2,i+1)],.35,'s'))),cl(a*2))","g.userData.icon&&g.userData.icon(pr(t,on[i]+.10,.7,'s'));g.userData.ring(i==0?0:pr(t,on[i]+.2,.7,'io')*(1-pr(t,i==1?2.3:3.3,.3,'s')));lit(g,Math.max(all,i==cur?1:lerp(1,.35,pr(t,on[Math.min(2,i+1)],.35,'s'))),cl(a*2))")
# ---- reasons
R("x.fill();icon(x,k,215,i==0?190:178,1.02);","x.fill();"); R("pop(x,36,0);x.fillText(b,w/2,462)}))","pop(x,36,0);x.fillText(b,w/2,462)},2,{ic:[k,215,i==0?190:182,1.02]}))")
R("lit(g,.12+.88*v);","{const t0=[.3,at_[1]+.1,at_[2]+.1][i];g.userData.icon(pr(t,t0,.8,'s'),i==2?Math.sin(Math.PI*cl((t-t0-.62)/.5))*(1-.0):0);g.userData.ring(i==0?pr(t,.5,.7,'io')*(1-pr(t,at_[1]-.1,.25,'s')):i==1?pr(t,at_[1]+.2,.6,'io')*(1-pr(t,at_[2]-.1,.25,'s')):pr(t,at_[2]+.2,.6,'io'))}lit(g,.12+.88*v);")
R("g.userData.m.renderOrder=2.1+k*.2","g.userData.m.renderOrder=2.1+k*.2;g.userData.rg.renderOrder=2.12+k*.2;g.userData.im.renderOrder=2.15+k*.2")
s=re.sub(r"(hero\(x,'(?:Technical|Manpower|Gifts)'[^)]*?),1560,\{size:\d+\}\)",r"\1,1580,{size:128})",s)
R("1590,{size:120})","1580,{size:118})") if "1590,{size:120})" in s else R("1600,{size:120})","1580,{size:118})")
# ---- sales
cut("// ---------- b-roll: ribbed steel","// ---------- end: speaker",open('sales.js').read())
R("ba=bars()","ba=sales()")
i=s.index("{t:17.56,",s.index("SC=[")); j=s.index("{t:20.52,",i); s=s[:i]+"SALES_SHOT,\n "+s[j:]
s=s.replace("let SC;function build(){","let SC;function build(){",1)
# growth line behind the head on "great sales"
R("s.userData.up=t=>{up0(t);","const gw=growth(s);s.userData.up=t=>{up0(t);gw(t);")
R("word:'Great sales',size:196,y:706,t0:.5,t1:1.42,c1:'#fff',c2:'#FF9C4D',n:3","")
R("'So we get','',t","'So we get','great sales',t")
# cards carry the logo only: the words are already in the text below
import re as _r
i=s.index(" const A_=card(s,430,560,"); j=s.index(" const mark=ok",i)
s=s[:i]+" const A_=card(s,430,480,(x,w,h)=>{white(x,w,h);img(x,IMG.ayya,w/2,h/2,370)});\n const B_=card(s,430,480,(x,w,h)=>{white(x,w,h);img(x,IMG.ars,w/2,h/2,318)});\n"+s[j:]
R("A_.position.y+.72","A_.position.y+.61"); R("B_.position.y+.82","B_.position.y+.70"); R("lerp(-420,410,a)","lerp(-420,425,a)"); R("lerp(-420,410,b)","lerp(-420,425,b)")
open('main.js','w').write(open('engine.js').read()+s+open('tail.js').read())
