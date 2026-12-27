import sys
import os;os.chdir("/home/claude/rv")
_a=sys.argv[:];_t=open('/home/claude/rv/props2.py').read();sys.argv=['x','none'];exec(_t[:_t.index("if which=='donkey':")]);sys.argv=_a
WL=mat('wool',(.95,.90,.80),1,(.80,.72,.58),.5,30);SK=mat('skin',(.085,.058,.046),.8,(.05,.034,.027),.4,20)
def sheep(ph=None,graze=0,k=1,x=0,y=0,yaw=0,n=9000):
    """one sheep; ph is the point in its walk, None for standing"""
    n0=set(bpy.data.objects);b=.010*abs(math.sin(ph)) if ph is not None else 0;nod=.03*math.sin(2*ph) if ph is not None else 0
    B=[((0,0,.66),(.42,.29,.30)),((.24,0,.70),(.25,.26,.28)),((-.28,0,.69),(.25,.27,.29)),((-.50,0,.60),(.07,.07,.10))]
    if graze:N=[((.38,0,.66),(.13,.13,.13)),((.50,0,.48),(.11,.11,.12)),((.57,0,.38),(.08,.085,.08))];hd=[((.655,0,.27),(.14,.078,.078),62),((.71,0,.155),(.085,.060,.060),70)];er=(.60,.37);ey=(.69,.285)
    else:N=[((.38,0,.82),(.14,.14,.16)),((.45,0,.97),(.11,.11,.12)),((.49,0,1.09+nod),(.085,.09,.078))];hd=[((.62,0,1.05+nod),(.145,.080,.084),32),((.735,0,.975+nod),(.09,.062,.064),38)];er=(.53,1.085+nod);ey=(.665,1.09+nod)
    R.seed(5);random.seed(5);w=wool([((c[0],c[1],c[2]+b),q) for c,q in B+N],WL,1500,(.030,.055),.013);fuzz(w,WL,n,.042)
    fuse([ell('h',(c[0],c[1],c[2]+b),q,SK,Matrix.Rotation(math.radians(a),4,'Y'),3) for c,q,a in hd],.009,SK,5)
    for s in(-1,1):path([(er[0],s*.06,er[1]+b),(er[0]-.05,s*.145,er[1]-.005+b),(er[0]-.08,s*.20,er[1]-.045+b)],[.024,.036,.008],SK,10);ell('e',(ey[0],s*.066,ey[1]+b),(.013,.008,.013),eye)
    for i,(lx,ly) in enumerate(((.27,-.12),(.20,.12),(-.27,-.12),(-.34,.12))):
        q=(ph or 0)+(0,math.pi,math.pi*1.5,math.pi*.5)[i];a=math.radians(21*math.sin(q)) if ph is not None else 0;kn=math.radians((42 if i<2 else -34)*max(0,math.cos(q))) if ph is not None else 0
        h=(lx,ly,.52+b);kx=lx+.24*math.sin(a)+(-.03 if i>1 else 0);kz=.52+b-.24*math.cos(a);a2=a-kn;fx=kx+.25*math.sin(a2)+(.03 if i>1 else 0);fz=max(.03,kz-.25*math.cos(a2))
        path([h,(kx,ly,kz),(fx,ly,fz),(fx+.045,ly,fz-.022)],[.062,.036,.027,.034],SK,12)
    M=Matrix.Translation((x,y,0))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Scale(k,4)
    for o in set(bpy.data.objects)-n0:o.matrix_world=M@o.matrix_world
FL=((-1.0,-.05,1,192,1,0),(-.72,.55,.98,-12,0,2.1),(.30,.62,.98,14,0,4.0),(-.18,.12,1.02,-6,1,1.2),(.86,-.02,1.0,-8,1,3.1),(.12,-.42,.62,16,0,5.2))
def scene(kind,ph):
    for o in list(bpy.data.objects):
        if o.type=='MESH':bpy.data.objects.remove(o)
    if kind=='lamb':sheep(ph,0,1,0,0,0,14000)
    else:
        for x,y,k,yaw,g,p in FL:sheep(None if ph is None else ph+p,g if ph is None else 0,k,x,y,yaw if ph is None else (yaw if abs(yaw)<90 else 5),6000)
if __name__=='__main__':
    kind,what=_a[1:3];camera(*((.06,.66,1.62) if kind=='lamb' else (-.05,.52,3.55)));light()
    if what=='still':scene(kind,None);render(kind+'.png',28)
    else:
        for i in range(8):scene(kind,i/8*2*math.pi);render('/home/claude/b3d/frames/%s_walk_%02d.png'%(kind,i),8)
        print('frames 8')
