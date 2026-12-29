m=open('mixG.py').read()
a=m.index("whoosh(.45,.24)"); b=m.index("whoosh(4.84,.32)"); c=m.index("whoosh(6.83"); d=m.index("whoosh(8.85",c)
m=m[:a]+'''whoosh(.45,.24);pop(.62,.18,440,-.3);pop(.76,.18,520,.3);whoosh(1.62,.18,.4);bell(1.8,.10);whoosh(3.0,.22,.45);pop(3.2,.12,560);pop(3.34,.12,620);pop(3.46,.12,680)
def clank(t,v,f,pan=0):
    q=T(.38);add(sum(np.sin(2*np.pi*f*r*q+r)*np.exp(-q*(16+7*i))/(1+i*.5) for i,r in enumerate((1,2.32,3.87,5.41,7.2)))*np.minimum(q/.0008,1)+bp(rng.standard_normal(len(q)),2500,9000)*np.exp(-q*120)*.7,t,v,pan)
whoosh(4.84,.30)
for i in range(19): clank(4.84+(1+i*.85+4.5)/25,.05+.045*(i%4==0),620+((i*137)%340),(-1)**i*.35)
thump(4.84+.95,.26);clank(4.84+.98,.13,410);clank(4.84+1.06,.13,440)
'''+"whoosh(6.83,.34);thump(6.95,.2);whoosh(7.3,.12,.4);tick(8.12,.22);pop(8.14,.2,620);bell(8.2,.09);"+m[d:]
m=m.replace("for i,x in enumerate((.13,.57,1.0)):","thump(20.52+.72,.3);thump(20.52+.84,.36);pop(20.52+.72,.1,294);pop(20.52+.84,.1,349)\nfor i,x in enumerate((.13,.57,1.0)):").replace("'mixG.wav'","'mixH.wav'")
exec(m)
