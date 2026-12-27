"""water.py: the walking-on-water shots with the better figures. python water.py name [-d]"""
from hq import *
import scenes3 as S3
Z={}
def scene(n,way,fps,close,box):
    def d(f):Z[f.__name__]=(n,way,fps,close,box,f);return f
    return d
@scene(8,'L',6,0,(.12,.98,1.75,2.16))
def jwater():
    a=jesus(wind=(.55,-.1));stand(a,0,0,10)
    def ps(t):
        w=2*math.pi*t;a.R('spine03','X',1.5*math.sin(w));a.R('spine03','Z',2*math.sin(w+.6));arm(a,'R',52+3*math.sin(w),26,22);curl(a,'R',9);arm(a,'L',6-3*math.sin(w),10,26);curl(a,'L',17);a.R('upperleg01.L','X',-15);a.R('lowerleg01.L','X',13);a.R('foot.L','X',4);a.R('upperleg01.R','X',9);a.R('lowerleg01.R','X',9);a.R('foot.R','X',-8);look(a,6,-8+2*math.sin(w))
    g=dress(a,ps,(.72,.67,.57),(.27,.035,.028),wind=(5.5,1.5),n=8,dirt=.25)
    def f(t,i):g(i);a.face({'smile':.25,'talk':1},[0,.12,.24,.10,0,.18,.12,0][i],0)
    return f
@scene(8,'P',5,1,(.04,1.44,1.06,1.04))
def pfear():
    b=peter(wind=(.35,0));stand(b,0,0,8)
    def ps(t):
        w=2*math.pi*t;lean(b,4+3*math.sin(w),2*math.sin(w+1));arm(b,'R',78+5*math.sin(w),16,46);curl(b,'R',6);arm(b,'L',34,12,58);curl(b,'L',8);look(b,-10-3*math.sin(w),-10+5*math.sin(w))
    g=dress(b,ps,(.085,.15,.29),None,wind=(3.5,1),n=8,wet=.8)
    def f(t,i):g(i);b.face({'fear':.55+.30*t},.06*(i%3),1. if i==4 else 0)
    return f
@scene(8,'P',3.2,0,(-.13,.985,1.55,2.01))
def caught():
    a=jesus(wind=(.5,0));stand(a,-.34,.05,50);b=peter(wind=(.2,0));stand(b,.36,-.05,-62,-.70)
    def pj(t):
        w=2*math.pi*t;lean(a,20+1.5*math.sin(w),0);arm(a,'R',46+1.2*math.sin(w),2,10);arm(a,'L',18+3*math.sin(w),14,34);curl(a,'L',16);curl(a,'R',30);a.R('upperleg01.L','X',-20);a.R('lowerleg01.L','X',22);look(a,20,4)
    def pb(t):
        w=2*math.pi*t;lean(b,-5+1.5*math.sin(w),0);arm(b,'L',98+1.2*math.sin(w),0,12);curl(b,'L',30);arm(b,'R',52+4*math.sin(w),34,36);curl(b,'R',10);look(b,-22,-6)
    pj(0);bpy.context.view_layer.update();T=a.hand('R');pb(0);bpy.context.view_layer.update();W=b.r.matrix_world@b.r.pose.bones['wrist.L'].head.lerp(b.r.pose.bones['wrist.L'].tail,.3);d=T-W;x,y,yw=b.P;print('shift',d);b.dz=max(-.95,min(-.55,b.dz+d.z/b.sc));b.P=(x+d.x,y+d.y-.015,yw)
    g=dress(a,pj,(.72,.67,.57),(.27,.035,.028),wind=(4,1.5),n=8,dirt=.25);h=dress(b,pb,(.085,.15,.29),None,wind=(1.5,.5),n=8,wet=.9)
    def f(t,i):g(i);h(i);a.face({'smile':.3},.2*(i%2),0);b.face({'fear':.45,'awe':.4},.1*(i%3),0)
    return f
if __name__=='__main__':
    S3.Z=Z;act3.HQ=True;act3.bake([x for x in sys.argv[1:] if x[0]!='-'],'-d' in sys.argv)
