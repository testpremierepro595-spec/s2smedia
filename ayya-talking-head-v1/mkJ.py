exec(open('mkI.py').read())
s=open('mainI.js').read()
# real room, no blur and no green grade
i=s.index("vec3 c=vec3(0.);for(int i=0;i<12;i++)"); j=s.index("gl_FragColor=vec4(c*lit,e*op);",i); s=s[:i]+"vec3 c=texture2D(b,clamp(vu(p),.001,.999)).rgb;"+s[j:]
R("c=pow(c,vec3(1.06))*1.06;","")
R("vid='vec2 vu(vec2 q){return vec2(((q.x-540.-dx)/'+SC_.toFixed(3)+'+540.)/1080.,1.-(q.y-oy)/'+SC_.toFixed(3)+'/1920.);}'","vid='uniform float sc;vec2 vu(vec2 q){return vec2(((q.x-540.-dx)/sc+540.)/1080.,1.-(q.y-oy)/sc/1920.);}'")
R("oy:{value:OY},","oy:{value:OY},sc:{value:SC_},")
# first shot and ending: no stretched top edge while he is full screen
i=s.index("function choose()"); a="sp.un.rad.value=lerp(0,70,o);"; j=s.index(a,i); s=s[:j]+a+"sp.un.sc.value=lerp(1.06,SC_,o);sp.un.oy.value=lerp(0,OY,o);"+s[j+len(a):]
R("hx=540+(hd(20.52+t)[0]-540)*SC_,hy=hd(20.52+t)[1]*SC_+OY+70;","sp.un.sc.value=lerp(1.06,SC_,o);sp.un.oy.value=lerp(0,OY,o);hx=540+(hd(20.52+t)[0]-540)*sp.un.sc.value;hy=hd(20.52+t)[1]*sp.un.sc.value+sp.un.oy.value+70;")
# the speaker scene replaces everything between the first shot and the three words
R("function orderUI(x,t){","function orderUI(x,t,cy=1440){"); R("cy=1440,ck=1.30","ck=1.30");R("(t-2.12)/.3","(t-1.84)/.22")
R("for(let i=0;i<4;i++){const t=new T.Texture(","for(const [k,n] of[['g',66],['h',36],['b',36]])OBJ[k]=await Promise.all(Array.from({length:n},async(_,i)=>createImageBitmap(await(await fetch('obj/'+k+String(i).padStart(3,'0')+'.png')).blob())));for(let i=0;i<4;i++){const t=new T.Texture(")
R("// ---------- end: speaker",open('talk.js').read()+"\n// ---------- end: speaker")
i=s.index("function build(){"); R("wd=words(),ou=outro()","wd=words(),ou=outro(),tk=talk()")
i=s.index(" {t:4.84,d:1.99,s:f1"); j=s.index(" WORDS_SHOT,",i)
s=s[:i]+""" {t:4.84,d:6.48,s:tk,sm:.09,ap:.003,k:TK,tx:TX},
 {t:11.32,o:6.48,d:9.20,s:tk,sm:.09,ap:.003,k:TK,tx:TX},
"""+s[j:]
R("let SC;function build(){","""const TK=[[0,[0,-.3,8.3],[0,-.18,0],30,0],[.5,[0,0,9.55],[0,0,0],30,0,'o'],[1.7,[.03,-.02,9.15],[.01,-.06,0],30,0,'s'],[2.6,[-.02,0,9.6],[0,0,0],30,0,'s'],[3.6,[.02,-.03,9.2],[0,-.05,0],30,0,'s'],[4.6,[0,0,9.6],[0,0,0],30,0,'s'],[5.9,[-.03,-.02,9.15],[0,-.05,0],30,0,'s'],[6.47,[0,0,9.5],[0,0,0],30,0,'s'],[6.49,[0,-.12,8.5],[0,-.10,0],30,0,'l'],[7.3,[0,0,9.5],[0,0,0],30,0,'s'],[8.9,[.03,-.03,9.1],[.01,-.06,0],30,0,'s'],[10.2,[0,0,9.6],[0,0,0],30,0,'s'],[11.2,[-.03,-.03,9.2],[0,-.06,0],30,0,'s'],[12.5,[0,0,9.6],[0,0,0],30,0,'s'],[14.2,[.03,-.02,9.25],[0,-.05,0],30,0,'s'],[15.68,[0,0,9.55],[0,0,0],30,0,'s']];
const TX=(x,t)=>{const H=(w,a,b,sub='')=>hero(x,w,sub,t,a,b,1580);H('Customer',.12,1.62,'needs TMT bars');if(t>1.9&&t<4)orderUI(x,t-1.55,1190);H('Dealer',2.02,3.28);H('Comes to us',4.2,6.0);const G=(w,a,b)=>hero(x,w,'',t,a,b,1606);G('Technical',7.66,9.92);G('Manpower',10.26,11.2);G('Gifts',11.52,12.5);if(t>12.7)pill(x,'Sales come automatically',t,13.55,15.3,1680)};
let SC;function build(){""")
R("// camera: whip between the words","const wp=wipe(s,6.9),uW=s.userData.up;s.userData.up=t=>{uW(t);wp(t/.34)};\n // camera: whip between the words")
open('mainJ.js','w').write(s)
