# real looking props for the three strengths: gears (Technical), helmets (Manpower), gift boxes (Gifts)
import bpy,math,random,sys,os
from mathutils import Vector
O='/tmp/claude-0/s/523591589636/scratchpad/obj/';A=sys.argv[sys.argv.index('--')+1:];kind=A[0];bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(5)
def mat(n,c,r,m=0,coat=0,bump=0,brushed=False):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.06
    if bump:
        t=N.new('ShaderNodeTexCoord');x=N.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=bump;x.inputs['Detail'].default_value=6;p=N.new('ShaderNodeBump');p.inputs['Strength'].default_value=.10;L.new(t.outputs['Object'],x.inputs['Vector']);L.new(x.outputs['Fac'],p.inputs['Height']);L.new(p.outputs[0],b.inputs['Normal']);q=N.new('ShaderNodeMapRange');q.inputs['To Min'].default_value=r*.7;q.inputs['To Max'].default_value=min(1,r*1.5);L.new(x.outputs['Fac'],q.inputs['Value']);L.new(q.outputs[0],b.inputs['Roughness'])
    return M
def mesh(v,f,m,smooth=True,bev=0):
    me=bpy.data.meshes.new('m');me.from_pydata(v,[],f);me.materials.append(m);me.update();o=bpy.data.objects.new('o',me);sc.collection.objects.link(o)
    for p in me.polygons:p.use_smooth=smooth
    if bev:q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3;q.limit_method='ANGLE';q.angle_limit=.6
    return o
def rot(f,o,p,fr): setattr(o,p,f);o.keyframe_insert(p,frame=fr)
back=lambda u:0 if u<=0 else 1 if u>=1 else 1+1.9*(u-1)**3+.9*(u-1)**2
def gear(nt,R,th,m):
    P=[];
    for i in range(nt):
        a=2*math.pi*i/nt;w=2*math.pi/nt
        for d,r in((-.30,R),(-.17,R*1.0+.16),(.17,R+.16),(.30,R)): P.append((r*math.cos(a+d*w),r*math.sin(a+d*w)))
    hb=R*.34;n=len(P);H=[(hb*math.cos(2*math.pi*i/n),hb*math.sin(2*math.pi*i/n)) for i in range(n)];v=[(x,y,z) for z in(-th,th) for x,y in P]+[(x,y,z) for z in(-th,th) for x,y in H];f=[]
    for i in range(n):
        j=(i+1)%n;f+=[(i,j,n+j,n+i),(2*n+j,2*n+i,3*n+i,3*n+j),(n+i,n+j,3*n+j,3*n+i),(j,i,2*n+i,2*n+j)]
    o=mesh(v,f,m,False,.018)
    # raised ring and bolts
    for rr,zz in((R*.62,th),):
        bpy.ops.mesh.primitive_torus_add(major_radius=rr,minor_radius=.035,major_segments=72,location=(0,0,zz));t=bpy.context.object;t.data.materials.append(m);t.parent=o
    for k in range(6):
        a=k*math.pi/3;bpy.ops.mesh.primitive_cylinder_add(vertices=6,radius=.055,depth=.07,location=(R*.80*math.cos(a),R*.80*math.sin(a),th+.02));t=bpy.context.object;t.data.materials.append(BOLT);t.parent=o
    return o
def helmet(m):
    nu,nv=48,20;v=[];f=[]
    for j in range(nv+1):
        ph=j/nv*math.pi/2
        for i in range(nu):
            a=2*math.pi*i/nu;r=math.cos(ph);x=.50*r*math.cos(a)*1.0;y=.62*r*math.sin(a);z=.50*math.sin(ph)**.92;rib=0
            for c,w,h in((0,.060,.030),(.17,.032,.016),(-.17,.032,.016)): rib=max(rib,h*math.exp(-((x-c)/w)**4))
            z+=rib*(math.sin(ph)>.12);v.append((x,y,z))
    for j in range(nv):
        for i in range(nu): f.append((j*nu+i,j*nu+(i+1)%nu,(j+1)*nu+(i+1)%nu,(j+1)*nu+i))
    o=mesh(v,f,m);b0=[];N=64
    for k,(s,z) in enumerate(((1.0,0),(1.02,-.03),(1.13,-.045),(1.14,-.062),(.98,-.05))):
        for i in range(N): a=2*math.pi*i/N;ex=.16*max(0,-math.sin(a))**2 if k in(2,3) else 0;b0.append(((.50*s)*math.cos(a),(.62*s+ex)*math.sin(a),z-ex*.22))
    g=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(4) for i in range(N)];q=mesh(b0,g,m);q.parent=o;s=o.modifiers.new('s','SOLIDIFY');s.thickness=.02;return o
def rbox(x,y,z,m,loc,bev=.02):
    o=mesh([(a*x/2,b*y/2,c*z/2) for a in(-1,1) for b in(-1,1) for c in(-1,1)],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m,False,bev);o.location=loc;return o
def gift(s,mb,mr):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);h=.80
    for o in(rbox(1,1,h,mb,(0,0,h/2)),rbox(1.10,1.10,.24,mb,(0,0,h+.10)),rbox(.20,1.012,h+.004,mr,(0,0,h/2),.004),rbox(1.012,.20,h+.004,mr,(0,0,h/2),.004),rbox(.205,1.115,.248,mr,(0,0,h+.10),.006),rbox(1.115,.205,.248,mr,(0,0,h+.10),.006)):o.parent=e
    for k in range(6):
        a=k*math.pi/3+.3;cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';sp=cu.splines.new('BEZIER');sp.bezier_points.add(3);L=.42 if k%2==0 else .33;up=.34 if k%2==0 else .24
        for bp,(r,z) in zip(sp.bezier_points,((.0,0),(L*.75,up),(L,up*.35),(.03,.02))):bp.co=(r*math.cos(a),r*math.sin(a),z);bp.handle_left_type=bp.handle_right_type='AUTO'
        cu.extrude=.085;cu.bevel_depth=.004;cu.resolution_u=14;cu.materials.append(mr);o=bpy.data.objects.new('bow',cu);sc.collection.objects.link(o);o.location=(0,0,h+.22);o.parent=e
    e.scale=(s,)*3;return e
ORG,TEA,CRM,WHT=(.85,.17,.012),(.006,.14,.125),(.80,.66,.47),(.82,.80,.76)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co
def cam(loc,to,lens):co.location=loc;co.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();c.lens=lens
if kind=='g':
    NF=66;BOLT=mat('bolt',(.18,.19,.21),.28,1);S1=mat('s1',(.55,.57,.60),.24,1,0,30);S2=mat('s2',(.90,.36,.06),.26,1,0,30);S3=mat('s3',(.16,.18,.20),.30,1,0,30);RT=bpy.data.objects.new('r',None);sc.collection.objects.link(RT)
    G=[(gear(16,1.0,.17,S1),(-.50,-.18,0),16,0),(gear(11,.66,.17,S2),(1.22,.28,0),11,.13),(gear(9,.52,.17,S3),(.48,1.30,0),9,.10)]
    for i,(o,l,n,ph) in enumerate(G):
        o.parent=RT;o.location=l
        for f in range(0,NF+1,1):
            k=back((f-1-i*3)/12);t=f/25;w=1.15*16/n*(1 if i==0 else -1);o.scale=(max(.001,k),)*3;o.keyframe_insert('scale',frame=f);o.rotation_euler=(0,0,ph+w*t+(1-k)*2.5);o.keyframe_insert('rotation_euler',frame=f)
    for f in(0,NF):RT.rotation_euler=(math.radians(-32),math.radians(-16+20*f/NF),math.radians(-4));RT.keyframe_insert('rotation_euler',frame=f)
    cam((.1,.1,10.2),(.18,.22,0),62)
elif kind=='h':
    NF=36;M=[mat('o',ORG,.30,0,.8),mat('w',WHT,.32,0,.8),mat('t',TEA,.30,0,.8)];pos=[]
    for r,(n,y,z) in enumerate(((3,0,0),(4,1.25,.62),(5,2.5,1.24))):
        for i in range(n):pos.append(((i-(n-1)/2)*1.16,y,z,r))
    pos.sort(key=lambda p:(p[3],abs(p[0])))
    for i,(x,y,z,r) in enumerate(pos):
        o=helmet(M[(i*2+r)%3 if i else 0]);rz=random.uniform(-.22,.22)
        for f in range(0,NF+1):
            u=(f-1-i*1.35)/9;k=back(u);d=max(0,1-min(1,max(0,u)))**2;o.location=(x,y,z+1.5*d);o.keyframe_insert('location',frame=f);o.scale=(max(.001,min(1,max(0,u)*3)),)*3;o.keyframe_insert('scale',frame=f);o.rotation_euler=(.12+.5*d,0,rz+.9*d);o.keyframe_insert('rotation_euler',frame=f)
    cam((-.5,-7.6,3.1),(0,1.0,.78),50)
else:
    NF=36;rb=[mat('ro',ORG,.28,0,.6),mat('rt',TEA,.28,0,.6),mat('rc',(.86,.60,.22),.24,.9)];bx=[mat('bc',CRM,.55,0,.15,60),mat('bt',TEA,.45,0,.3,60),mat('bo',ORG,.45,0,.3,60),mat('bw',WHT,.5,0,.2,60)];items=[(0,-.35,0,1.25,0,0),(-1.42,.35,0,1.0,1,2),(1.42,.30,0,1.05,2,2),(-.75,-1.25,0,.62,3,0),(.95,-1.15,0,.66,1,0),(-2.35,-.35,0,.66,2,2),(2.45,-.45,0,.60,0,1),(-.55,1.15,.0,1.15,2,2),(.75,1.2,.0,1.2,3,1)]
    for i,(x,y,z,s,b,r) in enumerate(items):
        e=gift(s,bx[b],rb[r]);rz=random.uniform(-.5,.5)
        for f in range(0,NF+1):
            t=(f-1-i*1.5)/8;d=max(0,1-max(0,t));bo=.10*s*math.exp(-max(0,t-1)*3)*abs(math.sin(max(0,t-1)*3.6)) if t>1 else 0;e.location=(x,y,4.2*d*(2-d) if t<1 else bo);e.keyframe_insert('location',frame=f);e.rotation_euler=(.7*d,.4*d,rz+1.2*d);e.keyframe_insert('rotation_euler',frame=f)
    cam((.3,-8.6,3.9),(0,0,.66),52)
def area(loc,size,e,col,to=(0,0,.4)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
if kind=='g':area((-3,4,5),3,520,(1,.96,.9));area((4,1,3),2,260,(.85,.93,1));area((0,-4,3),2,200,(1,.6,.3))
else:area((-3.5,-5,5.5),3,720,(1,.96,.9));area((4.5,-2.5,3.5),2.4,330,(.86,.93,1));area((0,5,4),3.5,420,(1,.75,.5))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.84,.9,1);w.node_tree.nodes['Background'].inputs[1].default_value=.5
r=sc.render;r.engine='CYCLES';cy=sc.cycles;cy.samples=int(A[3]);cy.use_denoising=True;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.06;cy.max_bounces=5;r.film_transparent=True;r.use_persistent_data=True;r.use_motion_blur=True;r.motion_blur_shutter=.45;r.resolution_x,r.resolution_y=int(A[2]),int(A[2])*13//20;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Punchy';sc.view_settings.exposure=-.25;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA'
fr=[int(x) for x in A[1].split(',')] if A[1]!='all' else range(NF)
for f in fr:
    p=O+(f't/{kind}{f}.png' if A[1]!='all' else f'{kind}/{f:03d}.png')
    if os.path.exists(p) and A[1]=='all':continue
    sc.frame_set(f);r.filepath=p;bpy.ops.render.render(write_still=True)
