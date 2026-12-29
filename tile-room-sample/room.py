import bpy,math,random,sys,numpy as np
from mathutils import Vector,Matrix
O='/tmp/claude-0/s/523591589636/scratchpad/tile/';A=sys.argv[sys.argv.index('--')+1:];bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;random.seed(7)
def mat(n,col=(.8,.8,.8),r=.5,m=0,img=None,wood=False,noise=0):
    M=bpy.data.materials.new(n);M.use_nodes=True;N=M.node_tree.nodes;L=M.node_tree.links;b=N['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    if img:
        t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(O+f'tex/{img}.png',check_existing=True);u=N.new('ShaderNodeUVMap');L.new(u.outputs[0],t.inputs[0]);L.new(t.outputs[0],b.inputs['Base Color']);b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.12
    if wood:
        c=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(9,9,.7);w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=2.4;w.inputs['Detail'].default_value=7;w.inputs['Distortion'].default_value=1.2;R=N.new('ShaderNodeValToRGB');e=R.color_ramp.elements;e[0].position=.32;e[0].color=(.050,.018,.007,1);e[1].position=.72;e[1].color=(.23,.095,.036,1);L.new(c.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],w.inputs['Vector']);L.new(w.outputs['Fac'],R.inputs[0]);L.new(R.outputs[0],b.inputs['Base Color']);b.inputs['Coat Weight'].default_value=.4;b.inputs['Coat Roughness'].default_value=.2
    if noise:
        c=N.new('ShaderNodeTexCoord');w=N.new('ShaderNodeTexNoise');w.inputs['Scale'].default_value=1.3;w.inputs['Detail'].default_value=9;R=N.new('ShaderNodeValToRGB');e=R.color_ramp.elements;e[0].color=(*[v*(1-noise) for v in col],1);e[1].color=(*col,1);e[0].position=.3;e[1].position=.65;L.new(c.outputs['Object'],w.inputs['Vector']);L.new(w.outputs['Fac'],R.inputs[0]);L.new(R.outputs[0],b.inputs['Base Color']);bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;L.new(w.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    return M
WD=mat('wood',r=.38,wood=True);PL=mat('plaster',(.86,.77,.62),.85,noise=.16);BAND=mat('band',(.36,.10,.055),.6,noise=.25);BR=mat('brass',(.86,.58,.22),.22,1);ST=mat('stone',(.42,.38,.33),.7,noise=.2);DK=mat('grout',(.20,.18,.16),.9);LF=mat('leaf',(.045,.16,.04),.42);CL=mat('clay',(.42,.15,.07),.75,noise=.2)
def ob(n,me,m,loc=(0,0,0),rot=(0,0,0)):
    o=bpy.data.objects.new(n,me);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot
    if m and not me.materials: me.materials.append(m)
    return o
def box(sx,sy,sz,m,loc,bev=.012,rot=(0,0,0)):
    x,y,z=sx/2,sy/2,sz/2;me=bpy.data.meshes.new('b');me.from_pydata([(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)],[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.update();o=ob('b',me,m,loc,rot)
    if bev: q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=3
    return o
def lathe(pts,m,loc,n=40):
    v=[];f=[]
    for r,z in pts:
        for i in range(n): a=2*math.pi*i/n;v.append((r*math.cos(a),r*math.sin(a),z))
    for j in range(len(pts)-1):
        for i in range(n): f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
    me=bpy.data.meshes.new('l');me.from_pydata(v,[],f);me.update()
    for p in me.polygons:p.use_smooth=True
    return ob('l',me,m,loc)
# room: 10 x 16 tiles of 0.6 m
T=.6;NX,NY=10,16;X0=-NX*T/2;YB=NY*T
box(NX*T+4,YB+8,.1,DK,(0,YB/2-1,-.12),0);box(9,.3,4.4,PL,(0,YB+.15,2.2),0);box(8,.05,.95,BAND,(0,YB-.02,.47),.006);box(8,.09,.07,WD,(0,YB-.05,.97))
box(.3,YB+6,4.4,PL,(X0-.15,YB/2-1,2.2),0);box(.05,YB+6,.95,BAND,(X0+.02,YB/2-1,.47),.006);box(.09,YB+6,.07,WD,(X0+.05,YB/2-1,.97))
# door
box(2.1,.16,3.05,WD,(0,YB-.08,1.52),.02);box(1.62,.12,2.62,mat('dark',(.02,.012,.008),.5),(0,YB-.13,1.33),0)
for s in(-1,1):
    box(.80,.07,2.60,WD,(s*.405,YB-.18,1.32),.012)
    for z in(.45,1.28,2.10): box(.56,.05,.62,WD,(s*.405,YB-.225,z),.03)
    lathe([(0,.0),(.05,0),(.055,.02),(.02,.05),(.0,.06)],BR,(s*.08,YB-.22,1.25)).rotation_euler=(math.pi/2,0,0)
box(2.5,.26,.20,WD,(0,YB-.12,3.12),.03)
for x in(-2.05,2.05):
    box(.95,.10,1.3,WD,(x,YB-.05,1.95),.02);box(.75,.06,1.1,mat('win',(1,.86,.62),.4),(x,YB-.09,1.95),0)
    for k in range(5): box(.022,.022,1.12,WD,(x-.3+.15*k,YB-.13,1.95),.004)
# pillars and beams, open side on the right
for y in(.2,2.75,5.3,7.85):
    for x in(X0+NX*T-.16,):
        box(.42,.42,.34,ST,(x,y,.17),.03);lathe([(.13,.34),(.155,.40),(.12,.50),(.125,1.2),(.135,1.9),(.12,2.75),(.16,2.86),(.13,2.95),(.19,3.08)],WD,(x,y,0));box(.52,.52,.14,WD,(x,y,3.15),.02);box(1.0,.16,.14,WD,(x,y,3.28),.02)
box(.24,YB+5,.26,WD,(X0+NX*T-.16,YB/2-1,3.48),.02)
for i in range(18): box(NX*T+.6,.13,.17,WD,(0,-1.6+i*.68,3.72),.012)
box(NX*T+1,YB+6,.06,mat('ceil',(.42,.20,.10),.8,noise=.3),(0,YB/2-1,3.86),0);box(6,YB+12,.06,mat('court',(.62,.52,.38),.95,noise=.2),(X0+NX*T+3.4,YB/2-1,-.16),0)
# swing
SW=bpy.data.objects.new('sw',None);sc.collection.objects.link(SW);SW.location=(-1.55,6.9,3.6)
q=box(1.55,.62,.085,WD,(0,0,-2.95),.02);q.parent=SW
for sx in(-.68,.68):
    for sy in(-.24,.24):
        c=lathe([(.011,-2.92),(.011,0)],BR,(sx,sy,0),10);c.parent=SW
        for k in range(30): r=lathe([(.011,-.026),(.022,-.013),(.022,.013),(.011,.026)],BR,(sx,sy,-.08-k*.096),10);r.parent=SW
def plant(x,y,s):
    lathe([(0,0),(.17*s,0),(.24*s,.22*s),(.25*s,.40*s),(.28*s,.43*s),(.24*s,.44*s),(.22*s,.38*s),(0,.38*s)],CL,(x,y,0))
    for i in range(34):
        a=random.uniform(0,6.28);L=random.uniform(.55,1.0)*s;w=.075*s;v=[];n=9;b=random.uniform(.5,1.25)
        for j in range(n+1):
            t=j/n;r=L*(math.sin(b*t)/b)*.95;z=.38*s+L*t*math.cos(b*t*.8);ww=w*math.sin(math.pi*min(1,t*.93+.07))
            for e in(-1,1): v.append((r*math.cos(a)-e*ww*math.sin(a),r*math.sin(a)+e*ww*math.cos(a),z+abs(e)*.0))
        me=bpy.data.meshes.new('p');me.from_pydata(v,[],[(2*j,2*j+1,2*j+3,2*j+2) for j in range(n)]);me.update();[setattr(p,'use_smooth',True) for p in me.polygons];ob('p',me,LF,(x,y,0))
plant(-2.55,9.0,1.15);plant(2.35,9.05,1.0);plant(-2.55,4.0,.9)
# tiles
MS=[mat(f'm{i}',r=.26,img=f'm{i}') for i in range(12)];FN=mat('final',r=.24,img='final');PN=mat('plain',r=.42,img='plain');ED=mat('edge',(.55,.50,.43),.8)
h,t=T/2-.006,.022
def tmesh():
    me=bpy.data.meshes.new('t');me.from_pydata([(-h,-h,-t),(h,-h,-t),(h,h,-t),(-h,h,-t),(-h,-h,t),(h,-h,t),(h,h,t),(-h,h,t)],[],[(4,5,6,7),(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);uv=me.uv_layers.new()
    for p in me.polygons:
        for k,l in enumerate(p.loop_indices): uv.data[l].uv=((0,0),(1,0),(1,1),(0,1))[k]
        p.material_index=min(p.index,2)
    return me
FPS=25;NF=125;TL=[];C=Vector((0,2.4));last=-1
for i in range(NX):
    for j in range(-2,NY):
        x=X0+(i+.5)*T;y=(j+.5)*T;me=tmesh();k=random.randrange(12)
        while k==last: k=random.randrange(12)
        last=k
        for m in(PN,MS[k],ED): me.materials.append(m)
        o=ob('tile',me,None,(x,y,-t));d=(Vector((x,y))-C);r=d.length;ax=Vector((-d.y,d.x,0)).normalized() if r>.01 else Vector((1,0,0))
        # turn about the nearest edge axis so a square tile lands square
        ax=Vector((1,0,0)) if abs(ax.x)>=abs(ax.y) else Vector((0,1,0));sg=1 if (d.y if ax.x else -d.x)>=0 else -1
        a1=.45+r*.20+random.uniform(-.03,.03);a2=2.80+(YB-y)*.115+abs(x)*.05+random.uniform(-.02,.02);TL.append((o,a1,a2,ax,sg,y))
E_=lambda u:u*u*u*(u*(6*u-15)+10)
def pose(o,a1,a2,ax,sg,tt):
    D=.62;u=min(1,max(0,(tt-a1)/D));w=min(1,max(0,(tt-a2)/D));s=u if w<=0 else w;ang=math.pi*(E_(u)+E_(w))*sg*-1;zz=.36*math.sin(math.pi*E_(s))
    if 1>tt-((a2 if w>0 else a1)+D)>0: q=tt-((a2 if w>0 else a1)+D);zz+=.018*math.exp(-q*14)*abs(math.sin(q*26))
    o.rotation_mode='QUATERNION';o.rotation_quaternion=Matrix.Rotation(ang,3,ax).to_quaternion();return zz
for (o,a1,a2,ax,sg,y) in TL:
    fs=sorted({0,NF}|{f for a in(a1,a2) for f in range(max(0,int(a*FPS)-1),min(NF,int((a+1.0)*FPS)+2))})
    for f in fs: z=pose(o,a1,a2,ax,sg,f/FPS);o.location.z=-t+z;o.keyframe_insert('location',index=2,frame=f);o.keyframe_insert('rotation_quaternion',frame=f)
for f in range(0,NF+1,5): SW.rotation_euler=(math.radians(3.2)*math.sin(f/FPS*1.75),0,0);SW.keyframe_insert('rotation_euler',frame=f)
import json;json.dump([[a1+.62,a2+.62,o.location.x,y] for (o,a1,a2,ax,sg,y) in TL],open(O+'hits.json','w'))
# light: low sun through the open side
l=bpy.data.lights.new('sun','SUN');l.energy=5.2;l.angle=.012;l.color=(1,.83,.62);s=bpy.data.objects.new('sun',l);sc.collection.objects.link(s);s.rotation_euler=Vector((-.86,.36,-.60)).to_track_quat('-Z','Y').to_euler()
def area(loc,size,e,col,to):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((5.2,3,2.4),4,260,(.80,.90,1),(0,5,.6));area((0,-2.6,3.0),3,95,(1,.93,.84),(0,5,.8))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.72,.84,1,1);w.node_tree.nodes['Background'].inputs[1].default_value=.9
c=bpy.data.cameras.new('c');c.lens=27;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;c.dof.use_dof=True;c.dof.aperture_fstop=5.6
for f in range(0,NF+1,2):
    u=f/NF;e=u*u*(3-2*u)*.7+u*.3;co.location=(.34-.50*e,-1.45+2.5*e,1.98-.42*e);co.rotation_euler=(Vector((-.05+.03*e,6.2,.30+.16*e))-co.location).to_track_quat('-Z','Y').to_euler();c.dof.focus_distance=5.2-.6*e;co.keyframe_insert('location',frame=f);co.keyframe_insert('rotation_euler',frame=f);c.dof.keyframe_insert('focus_distance',frame=f)
r=sc.render;r.engine='CYCLES';cy=sc.cycles;cy.use_denoising=True;cy.max_bounces=4;cy.diffuse_bounces=3;cy.glossy_bounces=3;cy.sample_clamp_indirect=4;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.1;r.use_persistent_data=True;r.use_motion_blur=True;r.motion_blur_shutter=.45;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';sc.view_settings.exposure=.25;r.image_settings.file_format='JPEG';r.image_settings.quality=96
res=int(A[2]);r.resolution_x,r.resolution_y=res,res*16//9;cy.samples=int(A[3])
def go(f,p):
    tt=f/FPS
    for (o,a1,a2,ax,sg,y) in TL:
        m=FN if tt>a1+.7 else PN
        if o.data.materials[0]!=m:o.data.materials[0]=m
    sc.frame_set(f);r.filepath=p;bpy.ops.render.render(write_still=True)
if A[0]=='still':
    for f in map(int,A[1].split(',')): go(f,O+f't/s{f:03d}.jpg')
else:
    a,b=map(int,A[1].split(','))
    import os
    for f in range(a,b):
        p=O+f'fr2/{f:04d}.jpg'
        if not os.path.exists(p): go(f,p)
