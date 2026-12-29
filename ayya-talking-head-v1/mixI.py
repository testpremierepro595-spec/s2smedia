src=open('mixH.py').read(); src=src[:src.rindex("exec(m)")]; exec(src)
def r(a,b):
    global m
    assert m.count(a)==1,(m.count(a),a); m=m.replace(a,b)
r("b=17.56;","whoosh(17.92,.28,.7);b=18.15;"); r("whoosh(c+4.85,.26,.6);bell(c+5.0,.08)","whoosh(c+4.72,.24,.7);bell(c+5.0,.08)")
r("x<1.95:","x<1.8:"); r("(x/1.95)","(x/1.8)"); r("riser(b+.9,b+1.95,.09);bell(b+1.97,.2","riser(b+.8,b+1.8,.09);bell(b+1.81,.2"); r("'mixH.wav'","'mixI.wav'")
exec(m)
