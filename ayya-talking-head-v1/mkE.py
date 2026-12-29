exec(open('mkC.py').read())
s=open('mainC.js').read()
i=s.index("// ---------- b-roll: orders arrive"); j=s.index("// thin rising line behind",i); s=s[:i]+open('money.js').read()+s[j:]
# notes also rain between the wall and the speaker on "great sales"
R("const gw=growth(s);","const gw=growth(s),mn=notes(s,{n:26,order:2.2,z:[-2.2,-.5],x:1.5,t0:.28,span:1.1,seed:41,size:.86});"); R("gw(t);","gw(t);mn(t,1-pr(t,1.4,.2,'s'));")
open('mainE.js','w').write(s)
