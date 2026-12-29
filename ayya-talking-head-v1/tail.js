// ---------- renderer: sub-frame accumulation for real motion blur, text on top
let gl,cam,acc,comp,out,oc,ENV;
const hal=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
function rig(k,u){let i=0;while(i<k.length-2&&u>k[i+1][0])i++;const a=k[i],b=k[i+1]||a,e=b===a?0:E[b[5]||'s'](cl((u-a[0])/(b[0]-a[0]))),m=(p,q)=>p.map((v,j)=>lerp(v,q[j],e));return{p:m(a[1],b[1]),l:m(a[2],b[2]),f:lerp(a[3],b[3],e),r:lerp(a[4],b[4],e)}}
const speed=(c,u)=>{const a=rig(c.k,u-.02),b=rig(c.k,u+.02);return Math.hypot(...a.p.map((v,i)=>v-b.p[i]),...a.l.map((v,i)=>v-b.l[i]))/a.p[2]/.04};
window.boot=async()=>{gl=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});gl.setSize(RW,RH,false);gl.shadowMap.enabled=true;gl.shadowMap.type=T.PCFShadowMap;gl.toneMapping=T.NoToneMapping;gl.outputColorSpace=T.SRGBColorSpace;cam=new T.PerspectiveCamera(30,W/H,.02,200);ENV=new T.PMREMGenerator(gl).fromScene(new RoomEnvironment(),.03).texture;
 for(const n of['pfb','pop','popb']){const f=new FontFace(n,`url(${n}.woff2)`);await f.load();document.fonts.add(f)}
 IMG=await assets();HEAD=await(await fetch('head.json')).json();build();
 const o={type:T.HalfFloatType,depthBuffer:true,minFilter:T.NearestFilter,magFilter:T.NearestFilter};acc=[new T.WebGLRenderTarget(RW,RH,o),new T.WebGLRenderTarget(RW,RH,{...o,type:T.FloatType,depthBuffer:false})];
 const q=new T.PlaneGeometry(2,2),vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';const mk=(fs,un,o)=>{const s=new T.Scene();const m=new T.Mesh(q,new T.ShaderMaterial({vertexShader:vs,fragmentShader:fs,uniforms:un,depthTest:false,depthWrite:false,...o}));m.frustumCulled=false;s.add(m);s.un=un;return s};
 comp=mk('varying vec2 v;uniform sampler2D m;uniform float w;void main(){gl_FragColor=vec4(min(texture2D(m,v).rgb,vec3(1.))*w,1.);}',{m:{value:acc[0].texture},w:{value:1}},{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,transparent:true});
 out=mk('varying vec2 v;uniform sampler2D m;uniform float t;float h(float n){return fract(sin(n)*43758.5453);}void main(){vec3 c=texture2D(m,v).rgb;c=mix(c*12.92,1.055*pow(max(c,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,c));vec2 d=v-.5;c*=1.-.32*pow(dot(d,d)*1.6,1.5);c+=(h(dot(floor(v*vec2(1080.,1920.)),vec2(12.9898,78.233))+t)-.5)*.010;gl_FragColor=vec4(c,1.);}',{m:{value:acc[1].texture},t:{value:0}},{});
 oc=document.createElement('canvas');oc.width=RW;oc.height=RH;document.body.append(oc);window.D_=DUR};
window.frame=async(t,ns)=>{await feed(t);let c=SC[0];for(const s of SC)if(t>=s.t-1e-4)c=s;const u=t-c.t,sp=speed(c,u);const n=ns||Math.max(c.min||0,sp>1.2?18:sp>.35?12:sp>.06?8:5);
 gl.autoClear=false;gl.setRenderTarget(acc[1]);gl.setClearColor(0,1);gl.clear();
 for(let i=0;i<n;i++){const q=cl(u+((i+.5)/n-.5)*.02,0,c.d);c.s.userData.up(q);const r=rig(c.k,q);const an=hal(i+1,2)*6.283,ra=Math.sqrt(hal(i+1,3))*c.ap*3;cam.position.set(r.p[0]+Math.cos(an)*ra,r.p[1]+Math.sin(an)*ra,r.p[2]);cam.fov=r.f;cam.up.set(Math.sin(r.r),Math.cos(r.r),0);cam.lookAt(...r.l);cam.setViewOffset(RW,RH,hal(i+1,5)-.5,hal(i+1,7)-.5,RW,RH);
  gl.setRenderTarget(acc[0]);gl.setClearColor(0,1);gl.clear();gl.render(c.s,cam);comp.un.w.value=1/n;gl.setRenderTarget(acc[1]);gl.render(comp,cam)}
 out.un.t.value=t*13;gl.setRenderTarget(null);gl.clear();gl.render(out,cam);
 const x=oc.getContext('2d');x.setTransform(1,0,0,1,0,0);x.drawImage(gl.domElement,0,0);x.setTransform(K_,0,0,K_,0,0);c.tx&&c.tx(x,u);if(c.fl){const a=c.fl(u);if(a>0){x.globalAlpha=a;x.fillStyle=c.fc;x.fillRect(0,0,W,H);x.globalAlpha=1}}x.setTransform(1,0,0,1,0,0);return n};
window.save=(q=.98)=>new Promise(r=>oc.toBlob(async b=>{r(b)},'image/jpeg',q));
