"""face3.py: skin from photographs, living eyes. Used by hq.make / auto.New"""
import bpy,numpy as np,os
from pathlib import Path
SK=str(Path(__file__).resolve().parent.parent/'deps/user-skins')+'/';_UV=[None]
def uvmap():
    if _UV[0] is None:
        T=[];D={}
        for l in open(str(Path(__file__).resolve().parent.parent/'deps/makehuman/makehuman/data/3dobjs/base.obj')):
            if l.startswith('vt '):T.append([float(x) for x in l.split()[1:3]])
            elif l.startswith('f '):
                q=[tuple(int(z) for z in x.split('/')[:2]) for x in l.split()[1:]];D[tuple(sorted(a-1 for a,_ in q))]={a-1:b-1 for a,b in q}
        _UV[0]=(np.array(T,np.float32),D)
    return _UV[0]
def pick(skin,age,fem):
    g='female' if fem else 'male';ag='old' if age>.62 else 'middleage' if age>.32 else 'young';eth='african' if skin in('dark','deep') else 'asian' if skin=='tan' else 'caucasian'
    d=f'{SK}{ag}_{eth}_{g}/textures/';f=sorted(x for x in os.listdir(d) if 'diffuse' in x and x.endswith('.png'));return d+f[0]
def photo(a,c,skin,age,fem):
    """gives the body its photograph, brought to the skin colour c"""
    me=a.O['body'].data;T,D=uvmap();bi=np.empty(len(me.vertices),np.int32);me.attributes['bi'].data.foreach_get('value',bi)
    if 'ph' not in me.uv_layers:
        lv=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',lv);lv=lv.reshape(-1,4);U=np.zeros((len(me.loops),2),np.float32);k=0;miss=0
        for q in bi[lv]:
            d=D.get(tuple(sorted(q.tolist())))
            if d is None:miss+=1;k+=4;continue
            for v in q.tolist():U[k]=T[d[v]];k+=1
        u=me.uv_layers.new(name='ph');u.data.foreach_set('uv',U.ravel())
        if miss:print('uv miss',miss)
    m=a.O['body'].data.materials[0];t=m.node_tree;L=t.links.new;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');src=b.inputs['Base Color'].links[0].from_socket
    N=lambda ty,**k:(lambda n:[setattr(n,x,y) for x,y in k.items()] and n or n)(t.nodes.new(ty))
    im=bpy.data.images.load(pick(skin,age,fem),check_existing=True);uv=N('ShaderNodeUVMap',uv_map='ph');tx=N('ShaderNodeTexImage',interpolation='Cubic');tx.image=im;L(uv.outputs[0],tx.inputs[0])
    px=np.array(im.pixels[:],np.float32).reshape(512,512,4)[...,:3];px=np.where(px<.04045,px/12.92,((px+.055)/1.055)**2.4);fc=px[210:330,430:470].reshape(-1,3);mean=np.median(fc,0)
    g=N('ShaderNodeVectorMath',operation='MULTIPLY');g.inputs[1].default_value=tuple(float(x/max(y,.01)) *q for x,y,q in zip(c,mean,(.98,.90,.86)));L(tx.outputs[0],g.inputs[0])
    # deepen the photograph a little: lips, folds and shadows are soft in it
    gm=N('ShaderNodeGamma');gm.inputs[1].default_value=1.12;L(g.outputs[0],gm.inputs[0])
    # fine procedural detail over the photograph: ratio of the old material to its own flat colour
    dv=N('ShaderNodeVectorMath',operation='DIVIDE');dv.inputs[1].default_value=tuple(float(x) for x in c);L(src,dv.inputs[0]);mx=N('ShaderNodeMix',data_type='RGBA');mx.inputs[0].default_value=.38;mx.inputs[6].default_value=(1,1,1,1);L(dv.outputs[0],mx.inputs[7]);fi=N('ShaderNodeVectorMath',operation='MULTIPLY');L(gm.outputs[0],fi.inputs[0]);L(mx.outputs[2],fi.inputs[1]);bs=N('ShaderNodeAttribute',attribute_name='beardsh');bm=N('ShaderNodeMapRange');bm.inputs[1].default_value=0;bm.inputs[2].default_value=.45;bm.inputs[3].default_value=1.;bm.inputs[4].default_value=.30;L(bs.outputs['Fac'],bm.inputs[0]);bf=N('ShaderNodeVectorMath',operation='SCALE');L(fi.outputs[0],bf.inputs[0]);L(bm.outputs[0],bf.inputs['Scale']);L(bf.outputs[0],b.inputs['Base Color'])
def eyes(a,iris=(.085,.030,.007)):
    """a wet eye: dark limbal ring, fibres, veins, a clear cornea that bulges and catches light"""
    m=bpy.data.materials.new('EYE3');m.use_nodes=True;m['rv']=1;t=m.node_tree;L=t.links.new;b=next(x for x in t.nodes if x.type=='BSDF_PRINCIPLED');N=lambda ty,**k:(lambda n:([setattr(n,x,y) for x,y in k.items()],n)[1])(t.nodes.new(ty))
    at=N('ShaderNodeAttribute',attribute_name='iris');tc=N('ShaderNodeTexCoord');ns=N('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=900.;ns.inputs['Detail'].default_value=3;L(tc.outputs['Object'],ns.inputs[0]);r=N('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=0;E[0].color=(.003,.002,.002,1);E[1].position=1;E[1].color=(.44,.27,.23,1)
    i=iris
    for p,c in((.19,(.003,.002,.002)),(.235,tuple(x*.75 for x in i)),(.38,tuple(x*1.9 for x in i)),(.50,tuple(x*1.1 for x in i)),(.555,(.012,.008,.006)),(.61,(.30,.27,.25)),(.66,(.60,.56,.53)),(.80,(.56,.48,.44))):e=E.new(p);e.color=(*c,1)
    L(at.outputs['Fac'],r.inputs[0]);mx=N('ShaderNodeMix',data_type='RGBA',blend_type='MULTIPLY');mr=N('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.18;L(ns.outputs[0],mr.inputs[0]);mx.inputs[0].default_value=1;L(r.outputs[0],mx.inputs[6]);L(mr.outputs[0],mx.inputs[7]);L(mx.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.38;b.inputs['Coat Weight'].default_value=.8;b.inputs['Coat Roughness'].default_value=.02;b.inputs['Coat IOR'].default_value=1.42;b.inputs['Subsurface Weight'].default_value=.12;b.inputs['Subsurface Radius'].default_value=(.004,.0015,.001)
    for q in 'LR':
        o=a.O['eye'+q];d=o.data;n=len(d.vertices);v=np.empty(n*3,np.float32);d.vertices.foreach_get('co',v);v=v.reshape(-1,3);c=v.mean(0);ir=np.empty(n,np.float32);d.attributes['iris'].data.foreach_get('value',ir);bul=.055*np.clip(1-(ir/.57)**2,0,1);v=c+(v-c)*(1+bul)[:,None];d.vertices.foreach_set('co',v.astype(np.float32).ravel());d.update();d.materials.clear();d.materials.append(m)
