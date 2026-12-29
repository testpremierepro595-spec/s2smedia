import bpy,math,sys,numpy as np
from mathutils import Vector,noise
O='/tmp/claude-0/s/523591589636/scratchpad/bl/';bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
NX,NY=60,26;L,Hh=1.5,.66
def verts(v,u):
    out=[];p=2*math.pi*u
    for j in range(NY+1):
        for i in range(NX+1):
            x=(i/NX-.5)*L;y=(j/NY-.5)*Hh;k=[2.6,3.4,2.2,4.2][v];a=[.10,.075,.15,.06][v]
            z=a*math.sin(k*x+p*(1 if v!=2 else 0)+v)+.05*math.sin(2.2*y+p+v*2)*(x/L*2)+.012*noise.noise(Vector((x*4+v*7,y*4,v)))+.006*noise.noise(Vector((x*13,y*13,v*3)))
            if v==2: z+=.09*(x/L*2)**2*math.cos(p)
            out.append((x*(1-.10*a*8*abs(math.cos(k*x+p))**2*.3),y,z))
    return out
f=[(j*(NX+1)+i,j*(NX+1)+i+1,(j+1)*(NX+1)+i+1,(j+1)*(NX+1)+i) for j in range(NY) for i in range(NX)]
me=bpy.data.meshes.new('n');me.from_pydata(verts(0,0),[],f);uv=me.uv_layers.new()
for p in me.polygons:
    p.use_smooth=True
    for l in p.loop_indices: vi=me.loops[l].vertex_index;uv.data[l].uv=((vi%(NX+1))/NX,(vi//(NX+1))/NY)
m=bpy.data.materials.new('n');m.use_nodes=True;n=m.node_tree.nodes;k=m.node_tree.links;b=n['Principled BSDF'];g=n.new('ShaderNodeNewGeometry');mx=n.new('ShaderNodeMix');mx.data_type='RGBA'
T=[]
for nm in('front','back'):
    t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(O+f'note_{nm}.png');T.append(t)
uvn=n.new('ShaderNodeUVMap');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(-1,1,1);mp.inputs['Location'].default_value=(1,0,0);k.new(uvn.outputs[0],T[0].inputs[0]);k.new(uvn.outputs[0],mp.inputs[0]);k.new(mp.outputs[0],T[1].inputs[0])
k.new(g.outputs['Backfacing'],mx.inputs['Factor']);k.new(T[0].outputs[0],mx.inputs[6]);k.new(T[1].outputs[0],mx.inputs[7]);k.new(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.62
tr=n.new('ShaderNodeBsdfTranslucent');k.new(mx.outputs[2],tr.inputs[0]);ms=n.new('ShaderNodeMixShader');ms.inputs[0].default_value=.22;k.new(b.outputs[0],ms.inputs[1]);k.new(tr.outputs[0],ms.inputs[2]);k.new(ms.outputs[0],n['Material Output'].inputs[0])
me.materials.append(m);o=bpy.data.objects.new('n',me);sc.collection.objects.link(o)
def area(loc,size,e,col):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;q=bpy.data.objects.new('a',l);sc.collection.objects.link(q);q.location=loc;q.rotation_euler=(-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-2.4,3.4,2.6),1.6,190,(1,.96,.90));area((3,-1,2.4),2,55,(.9,.95,1));area((1,2.5,-3),2,70,(1,.9,.75))
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.9,.93,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.55
c=bpy.data.cameras.new('c');c.type='PERSP';c.lens=70;co=bpy.data.objects.new('c',c);sc.collection.objects.link(co);sc.camera=co;co.location=(0,0,3.75)
r=sc.render;r.engine='CYCLES';sc.cycles.samples=12;sc.cycles.use_denoising=True;r.film_transparent=True;r.use_persistent_data=True;r.resolution_x=r.resolution_y=440;sc.view_settings.view_transform='Standard';r.image_settings.color_mode='RGBA'
AX=[(1,.18,.1),(.25,1,.2),(.15,.1,0),(.8,-.75,.25)]
from mathutils import Matrix
for v in range(4):
    for i in range(24):
        if __import__('os').path.exists(O+f'nt/{v}_{i:02d}.png'): continue
        u=i/24;me.vertices.foreach_set('co',np.array(verts(v,u),'float32').ravel());me.update()
        if v==2: M=Matrix.Rotation(.75*math.sin(2*math.pi*u),4,'X')@Matrix.Rotation(.55*math.cos(2*math.pi*u),4,'Y')
        else: M=Matrix.Rotation(2*math.pi*u,4,Vector(AX[v]).normalized())
        o.matrix_world=Matrix.Rotation([.2,-.3,.1,.5][v],4,'Z')@M;r.filepath=O+f'nt/{v}_{i:02d}.png';bpy.ops.render.render(write_still=True)
import cv2
for v in range(4):
    F=[cv2.imread(O+f'nt/{v}_{i:02d}.png',-1) for i in range(24)];cv2.imwrite(f'/tmp/claude-0/s/523591589636/scratchpad/w/pub/note{v}.png',np.vstack([np.hstack(F[q*6:q*6+6]) for q in range(4)]))
print('ATLAS OK')
