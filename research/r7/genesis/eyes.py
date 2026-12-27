"""Dense anatomical eyeball geometry, radial iris shader, convergent gaze.
Works with original restored MakeHuman eye rig; no external image required.
"""
import bpy, math, numpy as np
from mathutils import Vector, Matrix
def build_eyes(a):
    glass=bpy.data.materials.new('R7 anatomically layered iris and sclera');glass.use_nodes=True
    n=glass.node_tree.nodes;l=glass.node_tree.links;p=n.get('Principled BSDF')
    def attr(name):
        x=n.new('ShaderNodeAttribute');x.attribute_name=name;return x.outputs['Fac']
    rho=attr('iris_rho');fib=attr('iris_fibre');vein=attr('sclera_vein')
    ramp=n.new('ShaderNodeValToRGB');E=ramp.color_ramp.elements;E[0].position=0;E[0].color=(.0015,.0011,.0008,1);E[1].position=1;E[1].color=(.36,.30,.275,1)
    for k,c in [(.32,(.0015,.0011,.0008)),(.36,(.010,.006,.003)),(.42,(.085,.024,.004)),(.56,(.060,.019,.004)),(.72,(.039,.014,.003)),(.88,(.045,.017,.005)),(.95,(.008,.005,.003)),(.98,(.011,.008,.006)),(.995,(.28,.235,.215))]:
        E.new(k).color=(*c,1)
    rt=n.new('ShaderNodeMapRange');rt.inputs[1].default_value=1;rt.inputs[2].default_value=2.0;l.new(rho,rt.inputs[0]);l.new(rt.outputs[0],ramp.inputs[0])
    # Ramp input maps rho [0,2] into [0,1] with direct capped scale below.
    l.remove(ramp.inputs[0].links[0]);l.new(rho,ramp.inputs[0])
    mx=n.new('ShaderNodeMixRGB');mx.blend_type='MULTIPLY';mx.inputs[0].default_value=1;l.new(ramp.outputs[0],mx.inputs[1]);l.new(fib,mx.inputs[2])
    mix=n.new('ShaderNodeMixRGB');mix.blend_type='MIX';l.new(vein,mix.inputs[0]);l.new(mx.outputs[0],mix.inputs[1]);mix.inputs[2].default_value=(.24,.095,.075,1);l.new(mix.outputs[0],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.26;p.inputs['Specular IOR Level'].default_value=.28;p.inputs['Coat Weight'].default_value=.40;p.inputs['Coat Roughness'].default_value=.065;p.inputs['Coat IOR'].default_value=1.376;p.inputs['Subsurface Weight'].default_value=.075;p.inputs['Subsurface Radius'].default_value=(.003,.001,.0008);p.inputs['Subsurface Scale'].default_value=1.0
    receipts={}
    for q in 'LR':
        ob=a.O['eye'+q];center=Vector(a.r.data.bones['eye.'+q].head_local);old=ob.data
        # Cylinderical polar mesh along -Y optic axis. 64 azimuth by 48 polar rings.
        v=[];f=[];rr=[];ff=[];vv=[];seg=96;nr=64
        for j in range(nr+1):
            t=math.pi*j/nr
            for k in range(seg):
                an=k*2*math.pi/seg;rad=math.sin(t);x=.01472*rad*math.cos(an);z=.01402*rad*math.sin(an);y=-.01565*math.cos(t);rho=rad*.0145/.0059 if t<math.pi/2 else 2
                # gentle raised corneal cap, tapered smoothly to the limbus
                y-=.00058*max(0,1-rho*rho)**2
                v.append(tuple(center+Vector((x,y,z))));rr.append(float(min(1.0,rho)))
                fiber=(.82+.14*math.sin(13*an+5*rad)+.11*math.sin(37*an+7*rad)+.10*math.sin(79*an+2*math.cos(7*rad))) if rho<.97 else 1.0
                ff.append(float(max(.45,min(1.25,fiber))))
                # Subtle warm vascular pattern only at outer sclera, no cartoon-red veining.
                vmask=max(0,min(1,(rho-1.10)*.75));line=(max(0,math.cos(an*11+rad*6+math.sin(an*7)))**25)*.065*vmask
                vv.append(float(line))
        for j in range(nr):
            for k in range(seg):
                a0=j*seg+k;f.append((a0,j*seg+(k+1)%seg,(j+1)*seg+(k+1)%seg,a0+seg))
        me=bpy.data.meshes.new('R7 dense eye '+q);me.from_pydata(v,[],f);me.update();me.materials.append(glass)
        for name,val in [('iris_rho',rr),('iris_fibre',ff),('sclera_vein',vv)]:
            at=me.attributes.new(name,'FLOAT','POINT');at.data.foreach_set('value',np.array(val,np.float32))
        me.polygons.foreach_set('use_smooth',np.ones(len(f),bool));ob.data=me
        ob.vertex_groups.clear();g=ob.vertex_groups.new(name='eye.'+q);g.add(list(range(len(v))),1.0,'REPLACE')
        for md in list(ob.modifiers):
            if md.type=='SUBSURF':ob.modifiers.remove(md)
        receipts[q]={'vertices':len(v),'faces':len(f),'iris_diameter_m':.0118}
    bpy.context.view_layer.update();return receipts

def optic_axis(a,q):
    ob=a.O['eye'+q];dg=bpy.context.evaluated_depsgraph_get();ev=ob.evaluated_get(dg);me=ev.to_mesh()
    # Pole is first ring of vertices, all identical; centre is midpoint of front/back poles.
    p=ev.matrix_world@me.vertices[0].co;c=(p+ev.matrix_world@me.vertices[-1].co)/2;ev.to_mesh_clear();return c,(p-c).normalized()

def aim_eyes(a,target):
    target=Vector(target);R=a.r.matrix_world.to_quaternion();out={}
    for q in 'LR':
        bpy.context.view_layer.update();c,f=optic_axis(a,q);d=(target-c).normalized()
        Q=(R.inverted()@f).rotation_difference(R.inverted()@d);pb=a.r.pose.bones['eye.'+q];h=pb.head.copy();pb.matrix=Matrix.Translation(h)@Q.to_matrix().to_4x4()@Matrix.Translation(-h)@pb.matrix
        bpy.context.view_layer.update();c2,f2=optic_axis(a,q);error=math.degrees(f2.angle((target-c2).normalized()));out[q]={'error_deg':error,'turn_deg':math.degrees(f.angle(d))}
    return out
