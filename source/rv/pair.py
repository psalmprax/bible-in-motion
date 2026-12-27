import sys;sys.path.insert(0,'.');from hum import *
random.seed(4);s=reset();s.render.threads_mode='FIXED';s.render.threads=1
FEM={'caucasian-female-young':.45,'african-female-young':.35,'asian-female-young':.2,'universal-female-young-averagemuscle-averageweight':1}
for g,x,sc,L,col in((MALE,-.27,1,.10,(.016,.009,.005)),(FEM,.27,1,.46,(.024,.012,.006))):
    o,r=human(g);o.data.materials.append(mat('skin',(.30,.155,.085),.55,sss=.1))
    for q in 'LR':rot(r,'upperarm01.'+q,'Y',44 if q=='L' else -44)
    bpy.context.view_layer.update();apply(o);h=hair(o,r,mat('hair',col,.7),.026,.02,-.05);ly=locks(h,L,17000,.35,col=col);h.hide_render=True
    M=Matrix.Translation((x,0,0))@Matrix.Rotation(math.radians(172 if x<0 else 188),4,'Z')
    for q in(o,h,ly):q.matrix_world=M@q.matrix_world
import numpy as np
g=np.random.default_rng(5);n=7600;x=g.uniform(-1.0,1.0,n);y=g.uniform(-.75,-.2,n);H=(1.36+.10*np.sin(x*5+1))*g.uniform(.55,1.08,n)*(1-.35*np.abs(x)**3);d=g.normal(0,.13,(n,2));t=np.linspace(0,1,8)[:,None];S=[np.concatenate([np.array([[a,b]])+e*h*t**2,h*t*(1-.12*t)],1) for a,b,h,e in zip(x,y,H,d)]
for k,c in enumerate(((.10,.17,.035),(.17,.22,.06),(.30,.27,.11))):
    q=S[k::3];h=bpy.data.hair_curves.new('gr');h.add_curves([8]*len(q));h.position_data.foreach_set('vector',np.concatenate(q).astype(np.float32).ravel());a=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.tile(np.linspace(.0055,.0012,8),len(q)).astype(np.float32));m=mat('grs%d'%k,c,.6,tuple(v*.5 for v in c));m['rv']=1;h.materials.append(m);bpy.context.collection.objects.link(bpy.data.objects.new('gr',h))
for c in((.85,.80,.68),(.62,.10,.06),(.80,.62,.18)):
    m=mat('fl',c,.6);m['rv']=1
    for i in range(16):
        k=g.integers(n);p=S[k][-1];o=ell('f',p,(.020,.016,.012),m,None,2)
camera(0,1.10,1.62);light();render('pair.png',40)
