import sys
N=sys.argv[1];S=open('ppl2.py').read()
S=S.replace("1 if len(sys.argv)<3 else int(sys.argv[2])","1").replace("'/home/claude/b3d/%s.blend'%which","'/home/claude/b3d/%s.blend'%N").replace("render(which+'.png',40)","render(N+'.png',40)")
def r(a,b):
    global S
    assert a in S,a[:60];S=S.replace(a,b,1)
CL="""
def cloak_(col,n=60):
    n1=bone(r,'neck01');cl=sheet(1.15,1.36,.021,(0,0,0),C('cloak',col));vg=cl.vertex_groups.new(name='pin')
    for v in cl.data.vertices:
        t=v.co.x/.575;d=.68-v.co.y;w=min(1,d/.55);v.co=Vector((n1.x+t*(.235+.20*w),n1.y+.10-.055*t*t+.10*w,n1.z+.065-.07*t*t-d))
        if d<.03:vg.add([v.index],1,'REPLACE')
    cloth(cl,n,mass=.35,bend=.4,stiff=12,pin='pin');finish(cl,1,.007);return cl
"""
base={'jesus':'angel','moses':'king','pharaoh':'king','priest':'angel','paul':'teacher','peter':'teacher'}[N]
r("which=sys.argv[1]","which=%r"%base);r("X=[];yaw=158","X=[];yaw=158\n"+CL)
if N=='jesus':
    r("'angel':(.93,.91,.86)","'angel':(.86,.80,.68)");r("mat('fair',(.30,.17,.07),.7),.026,.02,-.07)","mat('fair',(.045,.022,.010),.7),.030,.03,-.15),cloak_((.40,.05,.045))")
if N=='priest':
    r("'angel':(.93,.91,.86)","'angel':(.05,.10,.36)")
    r("X+=[hair(o,r,mat('fair',(.30,.17,.07),.7),.026,.02,-.07)]","""
    top=max((v.co for v in o.data.vertices),key=lambda c:c.z).copy();wh=C('tur',(.88,.85,.78),.5,30)
    for k in range(5):
        V,F=tube([Vector((top.x+(.118-.012*k)*math.cos(a),top.y+.012+(.135-.014*k)*math.sin(a),top.z-.075+k*.030+.012*math.sin(a*2+k))) for a in [i/40*6.284 for i in range(41)]],[.034]*41,12);X+=[obj('tur%d'%k,V,F,wh)]
    X+=[ell('cap',(top.x,top.y+.01,top.z+.03),(.10,.11,.07),wh)];V,F=tube([Vector((top.x+.142*math.cos(a),top.y+.012+.158*math.sin(a),top.z-.055)) for a in [i/40*6.284 for i in range(41)]],[.010]*41,8);X+=[obj('gb',V,F,gold)]
    bm=bmesh.new();bm.from_mesh(g.data);bm.normal_update();n1=bone(r,'neck01');bmesh.ops.delete(bm,geom=[v for v in bm.verts if not(bz-.30<v.co.z<n1.z-.02 and abs(v.co.x-n1.x)<.20)],context='VERTS')
    for _ in range(6):bmesh.ops.smooth_vert(bm,verts=bm.verts,factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update()
    for v in bm.verts:v.co+=v.normal*.020
    me=bpy.data.meshes.new('eph');bm.to_mesh(me);bm.free();p=bpy.data.objects.new('eph',me);bpy.context.collection.objects.link(p);me.materials.clear();m=mat('ephod',(.62,.40,.12),.6);nt=m.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='Z';w.inputs['Scale'].default_value=5;cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';E=cr.color_ramp.elements;E[0].color=(.70,.45,.12,1);E[1].position=.45;E[1].color=(.36,.03,.05,1);e=E.new(.75);e.color=(.22,.06,.30,1);nt.links.new(tc.outputs['Object'],w.inputs['Vector']);nt.links.new(w.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color']);me.materials.append(m);finish(p,1,.008);X+=[p]
    lo=min(v.co.z for v in g.data.vertices)
    c_,R_=ring(g,lo+.05,.015,28)
    for k in range(28):a=k/28*6.283;X+=[ell('bell%d'%k,c_+Vector((math.cos(a),math.sin(a),0))*R_[k],(.017,.017,.022),gold if k%2 else C('pom',(.40,.05,.12)))]""")
if N in('moses','pharaoh'):
    i=S.index("    X+=[hair(o,r,dark,.026");j=S.index("    w=obj('crown'");k=S.index("    # cloak: a wide cloth");e=S.index("h=bone(r,'finger3-1.R',.4)")
    if N=='moses':
        S=S[:i]+"    X+=[hair(o,r,dark,.026,.02,-.07),cloak_((.30,.17,.09))]\n"+S[e:];r("'king':(.17,.035,.12)","'king':(.52,.43,.30)");r("hair(o,r,dark,.026,.02,-.07)","hair(o,r,mat('gry',(.62,.60,.56),.8),.030,.03,-.13)")
        r("if which=='king':down('R',28,-34);bend('R',-50);grip(r,'R',1);down('L',36,-6);bend('L',-60,30);yaw=152","if which=='king':rot(r,'upperarm01.R','Y',58);rot(r,'upperarm01.R','X',-26);bend('R',-46);grip(r,'R',1);rot(r,'upperarm01.L','Y',-30);rot(r,'upperarm01.L','X',-20);bend('L',-40);yaw=158")
        r("X+=[rod(.0,1.55,.013,gold),ell('orb',(h.x+.012,h.y-.02,1.60),(.045,)*3,gold)]","X+=[rod(h.z-.62,h.z+.72,.017,wood)]");r("gold if which=='king' else lea,ctr","lea,ctr")
        S=S.replace("H={'soldier':2.45","camera_=camera\ncamera=lambda a,b,c:camera_(.10,1.12,2.5)\nH={'soldier':2.45")
    else:
        S=S[:i]+"""    st=mat('nem',(.80,.55,.16),.6);nt=st.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');w=nt.nodes.new('ShaderNodeTexWave');w.bands_direction='Z';w.inputs['Scale'].default_value=9;cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';E=cr.color_ramp.elements;E[0].color=(.80,.55,.16,1);E[1].position=.5;E[1].color=(.03,.07,.30,1);nt.links.new(tc.outputs['Object'],w.inputs['Vector']);nt.links.new(w.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED').inputs['Base Color'])
    sc,top=scarf(o,r,st,.80,.74);bd=band(sc,top,.075,gold,.016);X+=[sc,bd];finish(sc,1,.006)
"""+S[e:];r("'king':(.17,.035,.12)","'king':(.88,.84,.74)");r("X+=[hair(o,r,dark,.026,.02,-.07)];","") if "X+=[hair(o,r,dark,.026,.02,-.07)];" in S else None
if N in('paul','peter'):
    r("if which in('teacher','kneel'):","if which=='teacher':X+=[hair(o,r,mat('hr',%s,.8),.024,.02,%s),cloak_(%s)]\nif which=='kneel':"%(('(.20,.17,.15)','-.04','(.17,.22,.12)') if N=='paul' else ('(.03,.018,.01)','-.08','(.44,.30,.14)')));r("'teacher':(.70,.61,.46)","'teacher':(.60,.50,.36)" if N=='paul' else "'teacher':(.13,.22,.34)")
exec(S)
