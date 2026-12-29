exec(open('mkE.py').read())
s=open('mainE.js').read()
R("// ---------- end: speaker",open('words.js').read()+"\n// ---------- end: speaker")
R("const gw=growth(s),mn=notes(s,{n:26,order:2.2,z:[-2.2,-.5],x:1.5,t0:.28,span:1.1,seed:41,size:.86});",""); R("gw(t);mn(t,1-pr(t,1.4,.2,'s'));","")
R("t0:.42,t1:1.42","t0:90,t1:99"); R("ou=outro()","wd=words(),ou=outro()")
i=s.index("{t:20.52,d:3.08,s:ou"); s=s[:i]+"WORDS_SHOT,\n {t:22.12,o:1.6,d:1.48,s:ou"+s[i+len("{t:20.52,d:3.08,s:ou"):]
import re
i=s.index("t:22.12"); j=s.index("tx:",i); e=s.index("}}]",j); s=s[:j]+"tx:()=>{"+s[e:]
R("const u=t-c.t,sp=speed(c,u)","const u=t-c.t+(c.o||0),sp=speed(c,u)"); R("cl(u+((i+.5)/n-.5)*.02,0,c.d)","cl(u+((i+.5)/n-.5)*.02,c.o||0,(c.o||0)+c.d)")
open('mainF.js','w').write(s)
m=open('mixE.py').read();i=m.index("riser(20.72,21.6");j=m.index("whoosh(22.25")
m=m[:i]+'''for i,x in enumerate((.13,.57,1.0)): thump(20.52+x,.42+.05*i);tick(20.52+x,.16);whoosh(20.52+x-.05,.2,.3,300,5000);pop(20.52+x,.12,[220,262,330][i])
bell(21.55,.13,(1318.5,1975.5,2637))
for i in range(7):
    q=T(.2);add(bp(rng.standard_normal(len(q)),1300,5200)*np.sin(np.pi*q/q[-1])**2,21.35+i*.09,.05,rng.uniform(-.6,.6))
'''+m[j:].replace("whoosh(22.25","whoosh(22.12",1);open('mixF.py','w').write(m.replace("'mixE.wav'","'mixF.wav'"))
