import sys;sys.path.insert(0,'/home/claude/rv');from actor import *
s=reset();s.render.threads_mode='FIXED';s.render.threads=2
BLK=(.018,.010,.006);BRN=(.045,.022,.010);WHT=(.55,.53,.50)
A=[(Actor('cloak',{},(.27,13000,.35,BRN),(.030,.9,BRN),cols={'robe':'white','cloak':'red'}),'calm',-.0,20),(Actor('head',{'nose/nose-hump-incr':.8,'head/head-age-incr':.8},(.05,5000,.6,WHT),(.13,1.3,WHT,.35),brow=(.4,.38,.36),cols={'robe':'blue','sc':'cream'},age=1.),'plead',.62,-25),(Actor('lad',{'E:scale-incr':.3},(.07,9000,.9,BLK),None,cols={'robe':'cream'},sc=.90),'smile',1.15,-35),(Actor('head',{'chin/chin-width-incr':.6,'C:bones-incr':.6},None,None,cols={'robe':'white','sc':stripes((.62,.42,.10),(.03,.08,.28),85),'band':goldmat('band'),'lea':goldmat('lea')},skin='tan'),'cold',-.62,28)]
for a,f,x,y in A:a.at(x,0,y);a.face(f)
camera(.25,1.0,2.4,1024);light();s['rvres']=1
render('/home/claude/rv/face2.png',30)
