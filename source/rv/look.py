import cv2,numpy as np,sys
# relight test: day (sun left), golden hour (sun behind), night with a lamp at the right
def rel(c,l,m):
    a=c[...,3:]/255.;C=(c[...,:3]/255.)**2.2;K=(l[...,:3]/255.)**2.2
    amb,key,side,rim=m;kl=K[...,2:3]*(1-side)+K[...,1:2]*side;kb=K[...,0:1]
    x=C*(np.array(amb[0][::-1])*amb[1]+np.array(key[0][::-1])*(kl*key[1]+kb*rim));x=x*1.15;x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return np.clip(x,0,1)**(1/2.2)*255,a
M=[((( .62,.75,1.),.62),((1,.93,.80),1.5),.15,.5),(((.55,.50,.72),.42),((1,.60,.28),.35),.8,2.6),(((.30,.42,.8),.20),((1,.62,.28),1.2),1.,.25)]
BG=[(200,185,160),(110,150,215),(60,40,25)];n=sys.argv[1:];S=460;O=np.zeros((S*3,S*len(n),3),np.uint8)
for i,x in enumerate(n):
    c=cv2.imread(x+'.png',-1).astype(np.float32);l=cv2.imread(x+'_n.png',-1).astype(np.float32);l[...,:3]*=1
    ys,xs=np.where(c[...,3]>10);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;q=max(y1-y0,x1-x0);cy,cx=(y0+y1)//2,(x0+x1)//2
    for j in range(3):
        p,a=rel(c,l,M[j]);o=p*a+np.array(BG[j])*(1-a);o=cv2.copyMakeBorder(o,q//2,q//2,q//2,q//2,cv2.BORDER_CONSTANT,value=BG[j]);w=o[cy:cy+q,cx:cx+q];O[j*S:j*S+S,i*S:i*S+S]=cv2.resize(w,(S,S),interpolation=cv2.INTER_AREA)
cv2.imwrite('look.png',O)
