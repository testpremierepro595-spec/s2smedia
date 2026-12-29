import bpy,math,random,sys,numpy as np
from mathutils import Vector
OUT='/tmp/claude-0/s/523591589636/scratchpad/bl/'
argv=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['still'];mode=argv[0]
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def node_mat(name,f):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;b=n['Principled BSDF'];f(n,l,b);return m
def steel(n,l,b):
    tc=n.new('ShaderNodeTexCoord');oi=n.new('ShaderNodeObjectInfo');mp=n.new('ShaderNodeMapping');l.new(tc.outputs['Object'],mp.inputs['Vector']);l.new(oi.outputs['Random'],mp.inputs['Location'])
    a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=2.2;a.inputs['Detail'].default_value=8;a.inputs['Roughness'].default_value=.65;l.new(mp.outputs[0],a.inputs['Vector'])
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.36;e[0].color=(.045,.055,.07,1);e[1].position=.62;e[1].color=(.15,.175,.205,1);x=e.new(.76);x.color=(.17,.10,.058,1);l.new(a.outputs['Fac'],r.inputs['Fac']);l.new(r.outputs[0],b.inputs['Base Color'])
    g=n.new('ShaderNodeTexNoise');g.inputs['Scale'].default_value=45;g.inputs['Detail'].default_value=6;l.new(mp.outputs[0],g.inputs['Vector']);q=n.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=.24;q.inputs['To Max'].default_value=.52;l.new(g.outputs['Fac'],q.inputs['Value']);l.new(q.outputs[0],b.inputs['Roughness'])
    u=n.new('ShaderNodeBump');u.inputs['Strength'].default_value=.12;u.inputs['Distance'].default_value=.01;l.new(g.outputs['Fac'],u.inputs['Height']);l.new(u.outputs[0],b.inputs['Normal']);b.inputs['Metallic'].default_value=.88
def cut(n,l,b):
    tc=n.new('ShaderNodeTexCoord');a=n.new('ShaderNodeTexNoise');a.inputs['Scale'].default_value=14;l.new(tc.outputs['Object'],a.inputs['Vector']);r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.35;e[0].color=(.42,.40,.38,1);e[1].position=.7;e[1].color=(.72,.64,.52,1);l.new(a.outputs['Fac'],r.inputs['Fac']);l.new(r.outputs[0],b.inputs['Base Color']);b.inputs['Metallic'].default_value=.95;b.inputs['Roughness'].default_value=.34
ST,CT=node_mat('steel',steel),node_mat('cut',cut);SP=node_mat('strap',lambda n,l,b:(b.inputs['Base Color'].__setattr__('default_value',(.55,.57,.6,1)),b.inputs['Metallic'].__setattr__('default_value',1),b.inputs['Roughness'].__setattr__('default_value',.25)))
# one TMT bar: crescent ribs on two sides, a longitudinal rib between them
def rod(L=6.0,R=.115,na=56,pitch=.078):
    ny=int(L/pitch*13);y=np.linspace(-L/2,L/2,ny);a=np.linspace(0,2*math.pi,na,endpoint=False);Y,A=np.meshgrid(y,a,indexing='ij');s=np.sin(A);side=np.where(s>0,0,.5);w=np.abs(np.abs((A%math.pi)-math.pi/2))
    ph=((Y/pitch+side+(A%math.pi)*.62)%1)-.5;env=np.clip(np.cos(w*1.08),0,1)**.7*(w<1.36);rib=np.exp(-(ph/.135)**2)*env*.0135;lon=np.exp(-(np.minimum(A%math.pi,math.pi-A%math.pi)/.10)**2)*.011
    r=R+rib+lon;X=r*np.cos(A);Z=r*np.sin(A);v=np.stack([X,Y,Z],2).reshape(-1,3);f=[]
    i=np.arange(ny-1)[:,None];j=np.arange(na)[None];q=np.stack([i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j],2).reshape(-1,4)
    me=bpy.data.meshes.new('rod');me.from_pydata(v.tolist(),[],q.tolist()+[list(range(na))[::1],[(ny-1)*na+t for t in range(na)][::-1]]);me.materials.append(ST);me.materials.append(CT);me.update()
    for p in me.polygons:p.use_smooth=len(p.vertices)==4
    me.polygons[-1].material_index=me.polygons[-2].material_index=1;me.polygons[-1].use_smooth=False;me.validate();return me
ME=rod(L=4.3);random.seed(4);D=.258;pts=[]
for q in range(-2,3):
    for r in range(-2,3):
        if abs(q+r)<=2: pts.append((D*(q+r/2),D*r*.866))
P=bpy.data.objects.new('pivot',None);sc.collection.objects.link(P);rods=[]
pts.sort(key=lambda p:(p[1],p[0]))
for i,(x,z) in enumerate(pts):
    o=bpy.data.objects.new(f'r{i}',ME);sc.collection.objects.link(o);o.parent=P;o.location=(x,random.uniform(-.13,.13),z);o.rotation_euler=(0,random.uniform(0,6.28),random.uniform(-.004,.004));rods.append(o)
straps=[];hr=.258*2+.142
for y in(-1.15,1.0):
    ring=[]
    for c in range(6):
        for d in np.linspace(-11,11,7):
            t=math.radians(60*c+d);t0=math.radians(60*c);ctr=.516;ring.append((ctr*math.cos(t0)+.142*math.cos(math.radians(60*c+d*2.72)),ctr*math.sin(t0)+.142*math.sin(math.radians(60*c+d*2.72))))
    n=len(ring);v=[];hw=.045;th=.008
    for (x,z) in ring:
        l=math.hypot(x,z)
        for (k,yy) in((0,-hw),(0,hw),(th,hw),(th,-hw)): v.append((x*(1+k/l),yy,z*(1+k/l)))
    f=[(4*i+j,4*i+(j+1)%4,4*((i+1)%n)+(j+1)%4,4*((i+1)%n)+j) for i in range(n) for j in range(4)]
    me=bpy.data.meshes.new('strap');me.from_pydata(v,[],f);me.materials.append(SP);o=bpy.data.objects.new('strap',me);sc.collection.objects.link(o);o.parent=P;o.location=(0,y,0);straps.append(o)
# light: big soft boxes, warm key, cool rim
def area(loc,size,e,col,to=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3,-4,5),3.2,620,(1,.95,.88));area((4,-2,3.2),2.2,360,(.86,.93,1));area((0,3.5,4),3,300,(1,.8,.6));area((-4,-1,-1.5),2,90,(1,.75,.5))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.86,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
cam=bpy.data.cameras.new('c');cam.lens=62;co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;co.location=(-2.6,-8.8,3.3);co.rotation_euler=(Vector((0,0,-.02))-co.location).to_track_quat('-Z','Y').to_euler()
P.rotation_euler=(0,0,math.radians(52))
sc.render.engine='CYCLES';sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.render.film_transparent=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.render.image_settings.file_format='PNG';sc.render.image_settings.color_mode='RGBA'
if mode=='still':
    sc.render.resolution_x,sc.render.resolution_y=1300,850;sc.cycles.samples=40;sc.render.filepath=OUT+'t/rebar.png';bpy.ops.render.render(write_still=True)

if mode=='anim':
    sc.frame_start,sc.frame_end=0,50;f0,f1=int(argv[1]),int(argv[2]);res=(1080,700);sc.render.resolution_x,sc.render.resolution_y=res;sc.cycles.samples=22;sc.render.use_persistent_data=True;sc.render.use_motion_blur=True;sc.render.motion_blur_shutter=.45
    order=list(range(19))
    def kf(o,path,fr,val,i=-1):
        setattr(o,path,val);o.keyframe_insert(path,frame=fr)
    for n,o in enumerate(rods):
        home=o.location.copy();t0=1+n*.85
        for k in range(0,10):
            u=k/9;e=1-(1-u)**4;kf(o,'location',t0+k,Vector((home.x,home.y-9*(1-e),home.z)))
        kf(o,'location',0,Vector((home.x,home.y-9,home.z)))
    for n,o in enumerate(straps):
        t0=22+n*2;y=o.location.y
        for fr,sz in((0,.001),(t0-1,.001),(t0,2.0),(t0+2,1.25),(t0+4,.985),(t0+6,1.0)): kf(o,'scale',fr,(sz,1 if sz>.01 else .001,sz))
    for k in range(0,51,2):
        u=k/50;P.rotation_euler=(math.radians(-3+5*u),0,math.radians(47-21*(1-(1-u)**2)));P.keyframe_insert('rotation_euler',frame=k)
        d=1+.16*(1-u)**2-.05*u;co.location=(-2.6*d,-8.8*d,3.3*d);co.keyframe_insert('location',frame=k)
    for fr in range(f0,f1):
        sc.frame_set(fr);sc.render.filepath=OUT+f'rb2/{fr:03d}.png';bpy.ops.render.render(write_still=True)
