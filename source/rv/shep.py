import sys;sys.path.insert(0,'.');from hum import *
random.seed(4);s=reset();o,r=human(MALE);skin=mat('skin',(.30,.155,.085),.55,sss=.1);o.data.materials.append(skin)
W=(.30,.165,.085);wool=mat('wool',W,.95,(.17,.085,.045),.5,45);cream=mat('cream',(.74,.62,.44),.95,(.56,.45,.30),.4,60);red=mat('red',(.33,.05,.03),.9);lea=mat('lea',(.10,.045,.022),.7);wood=mat('wood',(.22,.115,.05),.8,(.11,.05,.02),.4,30)
# right hand forward on the crook, left arm relaxed, mid-stride
rot(r,'upperarm01.R','Y',-26);rot(r,'upperarm01.R','X',24);rot(r,'lowerarm01.R','X',62);rot(r,'lowerarm01.R','Z',14)
rot(r,'upperarm01.L','Y',36);rot(r,'lowerarm01.L','X',18);rot(r,'lowerarm01.L','Y',12)
rot(r,'upperleg01.L','X',18);rot(r,'lowerleg01.L','X',-16);rot(r,'upperleg01.R','X',-12);rot(r,'lowerleg01.R','X',-10);rot(r,'head','X',8)
for n in r.pose.bones.keys():
    if n.startswith('finger') and n.endswith('.R'):pb=r.pose.bones[n];rot(r,n,Vector((0,0,1)) if '1-' in n else pb.x_axis.copy(),0)
bpy.context.view_layer.update();apply(o)
collide(o);g,bz=robe(o,r,wool,length=.13,flare=.13,sleeve=.8,frames=50);b=beltring(g,bz,lea);collide(g,.008)
sc,top=scarf(o,r,cream);bd=band(sc,top,.085,red)
h=bone(r,'finger3-1.R',.5);cr=crook(h+Vector((-.01,-.01,0)),wood)
finish(g);finish(sc,1,.005)
turn([o,g,b,sc,bd,cr],float(sys.argv[1]) if len(sys.argv)>1 else 160)
camera(0,.93,2.0);light();render('shep.png',48)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/b3d/shep.blend')
