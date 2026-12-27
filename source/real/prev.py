import sys,time,traceback
from sets import *
for k in sys.argv[1:]:
    try:
        S=start();t=time.time();r=SETS[k]();S.cycles.samples=24;S.render.resolution_x=324;S.render.resolution_y=576
        if S.world is None:dark()
        S.render.filepath=os.path.abspath(f'p_{k}.png');t1=time.time();bpy.ops.render.render(write_still=True);print('OK',k,'build %d render %d'%(t1-t,time.time()-t1),flush=True)
    except Exception:print('FAIL',k,traceback.format_exc()[-600:],flush=True)
