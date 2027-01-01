src=open('mixI.py').read(); src=src[:src.rindex("exec(m)")]; exec(src)
# keep the first shot, the rods, and everything from the three words on; rebuild the middle
a=m.index("whoosh(6.83,.34)"); b=m.index("for i,x in enumerate((.13,.57,1.0))"); b=m.rindex("\n",0,m.rindex("thump(20.52+.72",0,b)+1) if "thump(20.52+.72" in m[:b] else b
mid='''
Z=4.84
def knock(t,v,f,pan=0):
    q=T(.14);add((np.sin(2*np.pi*(f*q+f*.02*(1-np.exp(-q*70))))+.5*np.sin(2*np.pi*f*2.4*q))*np.exp(-q*38)+bp(rng.standard_normal(len(q)),800,4000)*np.exp(-q*120)*.5,t,v,pan)
def flut(t,v,pan=0):
    q=T(.22);add(bp(rng.standard_normal(len(q)),1300,5200)*np.sin(np.pi*q/q[-1])**2*(1+.8*np.sin(2*np.pi*31*q)),t,v,pan)
whoosh(Z+1.9,.24,.5);pop(Z+2.15,.14,480);whoosh(Z+2.5,.10,.35);tick(Z+2.86,.24);pop(Z+2.88,.2,620);bell(Z+2.94,.09)
whoosh(Z+3.6,.2,.5);[pop(Z+3.55+.1*i,.13,440+70*i,(i-1)*.4) for i in range(3)];riser(Z+3.8,Z+4.8,.06);pop(Z+4.2,.15,560);pop(Z+4.78,.2,700);bell(Z+4.8,.12);whoosh(Z+6.15,.18,.4)
whoosh(Z+6.6,.30,.45);thump(Z+6.72,.34);bell(Z+6.85,.09);whoosh(Z+7.42,.24,.4)
for i in range(3): clank(Z+7.72+.13*i,.12,300+70*i,(i-1)*.4)
for i in range(30): tick(Z+8.0+i*.073,.035+.02*(i%4==0))
whoosh(Z+10.08,.22,.4)
for i in range(12): knock(Z+10.16+(1+i*1.35+8)/25,.16-.006*i,360+((i*97)%190),(-1)**i*.4)
whoosh(Z+11.34,.22,.4)
for i in range(9): knock(Z+11.42+(1+i*1.5+8)/25,.2-.01*i,170+((i*53)%90),(-1)**i*.35)
b=17.56;whoosh(b,.32,.6);thump(b+.45,.22);x=.34
while x<1.78: tick(b+x,.05+.05*(x/1.8));x+=.045
for i in range(18): flut(b+.3+i*.14,.04+.03*rng.random(),rng.uniform(-.6,.6))
for i,x in enumerate((.75,1.15,1.55)): bell(b+x,.05+.012*i,(1568*1.06**i,2350*1.06**i,3136*1.06**i))
riser(b+.8,b+1.8,.09);bell(b+1.82,.2,(1318.5,1975.5,2637));flut(20.3,.16);flut(20.45,.2);whoosh(20.5,.42,.5)
'''
m=m[:a]+mid+m[b:]; m=m.replace("'mixI.wav'","'mixJ.wav'"); open('mixJ_full.py','w').write(m); exec(m)
