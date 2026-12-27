"""anim.py figure clip [samples] : renders every frame of one clip of one figure"""
import sys;from hum import *
from recol_tab import V,CAM,CAMF
N,clip=sys.argv[1:3];SA=9
HL={'jesus':(.27,15000,.55,(.045,.020,.009)),'moses':(.20,14000,.5,(.30,.29,.27)),'king':(.15,12000,.6,(.02,.011,.006)),'pharaoh':(.10,9000,.2,(.012,.008,.006)),'priest':(.12,9000,.4,(.03,.02,.012)),'angel':(.30,15000,.4,(.22,.12,.045)),'dav1':(.13,12000,.75,(.06,.022,.008)),'gol1':(.18,11000,.6,(.02,.011,.006))}

base,col=V.get(N,(N,{}));bpy.ops.wm.open_mainfile(filepath='/home/claude/b3d/rigs/%s.blend'%base);S=bpy.context.scene;S.render.engine='CYCLES';S.render.threads_mode='FIXED';S.render.threads=1
C=lambda n,c:mat(n,c,.95,tuple(x*.62 for x in c),.45,45);YAW=S['yaw'];r=bpy.data.objects['rig'];O=[o for o in bpy.data.objects if o.type=='MESH']
for o in O:
    for i,m in enumerate(o.data.materials):
        if m and m.name.split('.')[0] in col:o.data.materials[i]=C('n_'+m.name,col[m.name.split('.')[0]])
    if N in('babking','persian') and o.name=='crown':
        z=min(v.co.z for v in o.data.vertices)
        for v in o.data.vertices:v.co.z=z+(v.co.z-z)*(2.1 if N=='babking' else 1.5)
if N=='queen':
    s=next(o for o in O if o.name=='sheet');t=max((v.co for v in s.data.vertices),key=lambda q:q.z);g=mat('g',(.85,.56,.17),.3);next(x for x in g.node_tree.nodes if x.type=='BSDF_PRINCIPLED').inputs['Metallic'].default_value=.85
    P=[Vector((t.x+.125*math.cos(a),t.y+.145*math.sin(a),t.z-.050)) for a in [i/48*6.2832 for i in range(49)]];K=[tube(P,[.013]*49,8)]+[tube([P[i],P[i]+Vector((0,0,.05)),P[i]+Vector((0,0,.10))],[.020,.014,.002],8) for i in range(0,48,6)]
    for v_,f_ in K:q=obj('cr',v_,f_,g);q.vertex_groups.new(name='head').add(range(len(v_)),1,'REPLACE');m=q.modifiers.new('a','ARMATURE');m.object=r;O.append(q)
hm=next((o for o in O if o.name.split('.')[0]=='hair'),None)
if hm:
    L_,n_h,cu,hc=HL.get(base,(.14,11000,.5,(.03,.015,.008)));st_=locks(hm,L_,n_h,cu,col=hc);pb=r.pose.bones['head'];bpy.context.view_layer.update();w=st_.matrix_world.copy();st_.parent=r;st_.parent_type='BONE';st_.parent_bone='head';bpy.context.view_layer.update();st_.matrix_world=w
E=bpy.data.objects.new('turn',None);S.collection.objects.link(E)
for o in O+[r]:
    M=o.matrix_world.copy();o.parent=E;o.matrix_world=M
feet=lambda:min((r.matrix_world@r.pose.bones[b].tail).z for b in('foot.L','foot.R'));bpy.context.view_layer.update();F0=feet();L0=r.location.copy()
def zero():
    for p in r.pose.bones:p.matrix_basis.identity()
    bpy.context.view_layer.update()
def R(b,ax,d):
    if abs(d)>.05:rot(r,b,ax,d)
RAISED={'teacher','paul','peter'};LOWER={'moses'}
sm=lambda t:max(0,min(1,t))**2*(3-2*max(0,min(1,t)))
def walk(ph,A=20,K=38,lean=3,arm=13):
    s,c=math.sin(ph),math.cos(ph);R('spine05','X',-lean) if False else None;R('spine03','Z',5*s);R('spine03','X',lean)
    R('upperleg01.L','X',-A*s-3);R('lowerleg01.L','X',6+K*max(0,c));R('upperleg01.R','X',A*s-3);R('lowerleg01.R','X',6+K*max(0,-c));R('foot.L','X',-8*s);R('foot.R','X',8*s)
    if base in RAISED:R('upperarm01.R','Y',-52);R('upperarm01.R','X',-arm*s+8);R('upperarm01.L','X',arm*s)
    elif base=='carry':pass
    elif base in('king','soldier','gol1','shep','eli','pharaoh','moses'):R('upperarm01.R','X',-4*s);R('upperarm01.L','X',arm*.8*s)
    else:R('upperarm01.R','X',-arm*s);R('upperarm01.L','X',arm*s)
    R('neck01','X',-lean*.6)
def ground():bpy.context.view_layer.update();return F0-feet()
WY=112 if N!='gol1' else -72
def frames():
    if clip=='still':zero();yield YAW,0,0
    elif clip in('walk','run'):
        for i in range(10):
            zero();ph=i/10*2*math.pi
            if clip=='run':walk(ph,34,72,13,34)
            else:walk(ph)
            yield WY,ground()+(.02 if clip=='run' and i%5 in(1,2) else 0),0
        for i in range(1,4):
            t=i/4;zero();walk(math.pi*2+.9*(1-t),20*(1-t),38*(1-t),3*(1-t),13*(1-t));yield WY+(YAW-WY)*sm(t),ground(),0
    elif clip=='down':            # stand, then sink to the knees and bow
        for i in range(10):
            t=sm(i/9);zero()
            for q in 'LR':R('upperleg01.'+q,'X',-12*t-34*math.sin(t*math.pi));R('lowerleg01.'+q,'X',100*t+30*math.sin(t*math.pi));R('foot.'+q,'X',46*t);R('upperarm01.'+q,'X',-26*t);R('lowerarm01.'+q,'X',-34*t)
            R('spine03','X',18*t);R('head','X',12*t);bpy.context.view_layer.update();k=min((r.matrix_world@r.pose.bones[b].head).z for b in('lowerleg01.L','lowerleg01.R','foot.L','foot.R'))
            yield 112,(F0-feet())*(1-t)+(.07-k)*t,0
    elif clip=='fall':            # shaken, knees give way, down on the face
        n=14
        for i in range(n):
            t=i/(n-1);a=sm(t/.45);b=max(0,(t-.32)/.68)**1.9;zero()
            for q,z in(('L',1),('R',-1)):R('upperleg01.'+q,'X',(-26*a)*(1-b)-4*b+4*z*b);R('lowerleg01.'+q,'X',58*a*(1-b)+(14+10*z)*b);R('foot.'+q,'X',40*b);R('upperarm01.'+q,'X',(-30*math.sin(a*math.pi)-62*b));R('upperarm01.'+q,'Y',(16*b)*(-z))
            R('spine03','X',-14*math.sin(min(1,t/.4)*math.pi)+10*b);R('neck01','X',-16*b);yield (118 if N=='soldier' else WY),(F0-feet())*(1-b),90*min(1,b)
    elif clip=='sit':             # on the stone: thighs level, shins hanging
        for i in range(8):
            t=sm(i/7);zero()
            for q in 'LR':R('upperleg01.'+q,'X',-78*t);R('lowerleg01.'+q,'X',74*t);R('foot.'+q,'X',8*t);R('upperarm01.'+q,'X',18*t);R('lowerarm01.'+q,'X',10*t)
            R('spine03','X',-3*t);yield YAW+(-38-YAW)*t,-.86*t,0
    elif clip=='raise':           # the staff goes up and out over the sea
        for i in range(10):
            t=sm(i/9);zero();R('upperarm01.R','Y',-46*(1-t)+8*t);R('upperarm01.R','X',16*(1-t)-6*t);R('lowerarm01.R','X',10*(1-t));R('upperarm01.L','Y',42*(1-t)-6*t);R('spine03','X',-5*t);R('neck01','X',-8*t);yield YAW,ground(),0
    elif clip=='sling':           # wind up over the head, step, let go
        n=14
        for i in range(n):
            t=i/(n-1);w=sm(t/.30);f=sm((t-.58)/.22);zero();spin=math.sin(t*4.5*2*math.pi)*(1 if .2<t<.6 else 0)
            R('upperarm01.R','Y',92*w*(1-f)+14*f);R('upperarm01.R','X',-10*w+(-76)*f+8*spin);R('lowerarm01.R','X',-26*w*(1-f)+10*f+10*spin);R('lowerarm01.R','Y',10*spin)
            R('upperarm01.L','X',-46*w*(1-f)+40*f);R('spine03','Z',(16*w-34*f));R('spine03','X',-8*w*(1-f)+18*f)
            R('upperleg01.L','X',-14*w-14*f);R('lowerleg01.L','X',12*w+12*f);R('upperleg01.R','X',8*w+22*f);R('lowerleg01.R','X',10*w+16*f);R('foot.R','X',26*f);yield YAW-14*w+6*f,ground(),0
    elif clip=='lift':            # both hands raise the sword
        for i in range(9):
            t=sm(i/8);zero();R('upperarm01.R','Y',-70*(1-t));R('upperarm01.R','X',10*(1-t));R('lowerarm01.R','X',12*(1-t));R('spine03','X',10*(1-t)-6*t);R('neck01','X',10*(1-t)-10*t);yield YAW-10*(1-t),ground(),0
i=0;camera(*CAMF(N,base));light()
if clip=='fall':S.render.resolution_x=1024;S.render.resolution_y=640;S.camera.data.ortho_scale*=2
n_=14
if clip=='sit':S.render.resolution_x=640;S.render.resolution_y=640;S.camera.data.ortho_scale*=1.25
import os
ONE=os.environ.get('ONE')
for yaw,dz,pitch in frames():
    M=Matrix.Rotation(math.radians(yaw),4,'Z')
    if pitch:M=M@Matrix.Rotation(math.radians(pitch),4,'X')
    if pitch:dz+=.10*math.sin(math.radians(pitch))
    if clip=='sling':
        t=i/13
        for o in O:
            b=o.name.split('.')[0]
            if b=='st':o.hide_render=t>.2
            if b=='sl':o.hide_render=.2<t<.62
    E.matrix_world=Matrix.Translation((0,0,dz))@M;
    if ONE and i!=int(ONE):i+=1;continue
    render('/home/claude/b3d/%s.png'%N if clip=='still' else '/home/claude/b3d/frames/%s_%s_%02d.png'%(N,clip,i),SA);i+=1
print('frames',i)
