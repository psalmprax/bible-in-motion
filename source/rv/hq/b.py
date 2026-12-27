from hq import *
from test import shot
reset();a=jesus();stand(a,-.30,0,16);b=peter();stand(b,.30,0,-16);b.face({'fear':.62});a.face({'smile':.22,'calm':1})
def ps(q):
    def f(t):
        for s in 'LR':arm(q,s,8,4,24);curl(q,s,14)
    return f
fa=dress(a,ps(a),(.74,.68,.56),(.30,.045,.035),n=2);fb=dress(b,ps(b),(.10,.17,.33),None,n=2,wet=.6);fa(0);fb(0)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/hq.blend')
shot('/tmp/hq1.png',0,1.50,1.15,1000,720);shot('/tmp/hq2.png',0,.92,2.05,900,1000,16)
