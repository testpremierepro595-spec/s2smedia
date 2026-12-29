# natural wall: no blur, no green grade. text that sits on the bright wall turns teal / orange
exec(open('mkC.py').read())
s=open('mainC.js').read()
i=s.index("vec3 c=vec3(0.);for(int i=0;i<12;i++)"); j=s.index("gl_FragColor=vec4(c*lit,e*op);",i)
s=s[:i]+"vec3 c=texture2D(b,clamp(vu(p),.001,.999)).rgb;"+s[j:]
R("c=pow(c,vec3(1.06))*1.06;","")
R("full({word:'ARS',","full({c1:'#0B5F59',c2:'#072B2A',word:'ARS',"); R("c1:'#fff',c2:'#FF9C4D'","c1:'#0B5F59',c2:'#072B2A'")
R("x.shadowColor='rgba(0,8,8,.42)'","x.shadowColor=o.c1=='#0B5F59'?'rgba(255,248,236,.95)':'rgba(0,8,8,.42)'")
a=s.index("function arc(x"); b=s.index("// ---------- icons",a); q=s[a:b]; assert q.count("'#FFB477':'#fff'")==1; q=q.replace("'#FFB477':'#fff'","'#F26A0A':'#072B2A'"); import re
q=re.sub(r"x\.shadowColor='rgba\([^']*'","x.shadowColor='rgba(255,248,236,.95)'",q); s=s[:a]+q+s[b:]
open('mainD.js','w').write(s)
