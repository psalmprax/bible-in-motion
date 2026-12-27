import cv2,numpy as np,sys
# quick look at the places under three lights, over a plain sky
def tm(x):x=x*1.15;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return np.clip(x,0,1)**(1/2.2)
M=[((.62,.75,1.),.70,(1,.93,.80),1.3,.2,.5,(.80,.88,.95),(.35,.55,.85)),((.55,.50,.72),.45,(1,.60,.28),.25,.8,2.4,(1.,.66,.40),(.30,.30,.50))]
n=[a for a in sys.argv[1:] if a!='test'];pre='t_' if 'test' in sys.argv else '';W,H=600,400;O=np.zeros((H*2*((len(n)+3)//4),W*4,3),np.float32)
for i,k in enumerate(n):
    try:c,l,d=[cv2.imread(f'pl/{pre}{k}{s}.png',-1).astype(np.float32)/255 for s in('','_n','_d')]
    except Exception as e:print(k,e);continue
    h,w=c.shape[:2];a=c[...,3:];C=c[...,:3]**2.2;K=l[...,:3]**2.2;v=np.linspace(.54,-.54,h)[:,None,None]
    for j,(ac,ae,kc,ke,sd,rm,fg,tp) in enumerate(M):
        kl=K[...,2:3]*(1-sd)+K[...,1:2]*sd;x=C*(np.array(ac[::-1])*ae+np.array(kc[::-1])*(kl*ke+K[...,0:1]*rm));x=tm(x);f=np.clip(d[...,2:3]-.03,0,1)**1.2*.62;fc=np.array(fg[::-1]);x=x*(1-f)+fc*f;t=np.clip(v/.42,0,1)**.6;sky=fc*(1-t)+np.array(tp[::-1])*t;sky=np.where(v<0,sky*.6+.02,sky)*np.ones_like(x);o=x*a+sky*(1-a);O[H*(i//4*2+j):H*(i//4*2+j+1),W*(i%4):W*(i%4+1)]=cv2.resize(o,(W,H),interpolation=cv2.INTER_AREA)
cv2.imwrite('pv.png',O*255)
