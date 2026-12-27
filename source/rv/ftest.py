import sys;sys.path.insert(0,'/home/claude/rv');from actor import *
s=reset();s.render.threads_mode='FIXED';s.render.threads=2
BLK=(.018,.010,.006);BRN=(.045,.022,.010);GRY=(.34,.33,.31)
A=[Actor('man',{},(.10,9000,.5,BLK),(.030,1.,BLK),cols={'robe':'linen'}),Actor('lady',{'C:bones-incr':.4,'E:scale-incr':.4,'nose/nose-scale-horiz-decr':.4},None,None,cols={'robe':'blue','veil':'cream'},skin='tan'),Actor('man',{'nose/nose-hump-incr':.8,'head/head-age-incr':.8,'cheek/l-cheek-inner-decr':.6,'cheek/r-cheek-inner-decr':.6,'E:bag-incr':.6},(.20,11000,.35,GRY),(.11,1.3,GRY,.4),cols={'robe':'brown'},skin='tan',age=1.)]
for i,(a,f,y) in enumerate(zip(A,('stern','calm','awe'),(18,-12,25))):a.at((i-1)*.52,0,y);a.face(f)
camera(0,1.56,1.6,1536);light();s.render.resolution_y=768;s.camera.data.ortho_scale=1.6;s['rvres']=1;s.camera.location.z=1.60+8*.07
render('/home/claude/rv/face.png',40)
