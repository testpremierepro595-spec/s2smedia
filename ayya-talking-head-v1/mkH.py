exec(open('mkG.py').read())
s=open('mainG.js').read()
R("fetch(n+'.png')","fetch((n=='ars'?'ars2':n)+'.png')")
R("const img=(x,i,cx,cy,h)=>{const w=h*i.width/i.height;","const img=(x,i,cx,cy,h)=>{if(i===IMG.ars)h*=.42;const w=h*i.width/i.height;")
R("async function assets(){","let RB=[],NOTE=[];async function assets(){await Promise.all(Array.from({length:51},async(_,i)=>{RB[i]=await createImageBitmap(await(await fetch('rb/'+String(i).padStart(3,'0')+'.png')).blob())}));for(let i=0;i<4;i++){const t=new T.Texture(await createImageBitmap(await(await fetch(`note${i}.png`)).blob(),{imageOrientation:'flipY'}));t.flipY=false;t.colorSpace=T.SRGBColorSpace;t.generateMipmaps=true;t.minFilter=T.LinearMipmapLinearFilter;t.needsUpdate=true;NOTE.push(t)}")
# customer needs: real looking TMT bundle behind the head
R("f1=full({dx:70})","f1=tmt(full({dx:0}))")
R("// ---------- b-roll: how the order travels",open('order.js').read()+r'''// the TMT bundle (rendered in Blender, sources/rebar.py) comes together behind his head
function tmt(s){const up0=s.userData.up,t=cv(1080,700),x=t.image.getContext('2d'),gl_=ord(new T.Mesh(new T.PlaneGeometry(1700*U,1500*U),new T.MeshBasicMaterial({map:cv(850,750,(x,w,h)=>{const g=x.createRadialGradient(w/2,h/2,0,w/2,h/2,w*.44);g.addColorStop(0,'rgba(255,214,160,.95)');g.addColorStop(.45,'rgba(255,150,70,.50)');g.addColorStop(1,'rgba(255,130,40,0)');x.fillStyle=g;x.fillRect(0,0,w,h)}),transparent:true,depthTest:false,depthWrite:false})),2.4),m=ord(new T.Mesh(new T.PlaneGeometry(1270*U,823*U),new T.MeshBasicMaterial({map:t,transparent:true,depthTest:false,depthWrite:false})),2.5);s.add(gl_,m);let l=-1;s.userData.up=q=>{up0(q);const i=Math.max(0,Math.min(50,Math.round(q*25)));if(i!==l){l=i;x.clearRect(0,0,1080,700);x.drawImage(RB[i],0,0);t.needsUpdate=true}const a=pr(q,.05,.5,'s');gl_.material.opacity=a*.9;gl_.position.set(...at(540,380,-.45));m.position.set(...at(540,372+6*Math.sin(q*2),-.3));m.material.opacity=cl(q*8)};return s}
// ---------- b-roll: how the order travels''')
i=s.index("tx:(x,t)=>{const h=hd(4.84+t);arc("); j=s.index("}},",i); s=s[:i]+"tx:(x,t)=>{hero(x,'Customer','needs TMT bars',t,.10,1.46,1580)"+s[j:]
R("['Customer','Needs the steel'","['Customer',''"); R("['Dealer','Buys it'","['Dealer',''"); R("c.fillText(a,344,i==2?215:186)","c.fillText(a,344,215)")
i=s.index("pill(x,'Dealer buys it'"); j=s.index(";",i); s=s[:i]+"orderUI(x,t)"+s[j:]
open('mainH.js','w').write(s)
