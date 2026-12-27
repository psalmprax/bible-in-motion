import cv2,numpy as np,sys
def two(f,out,h=None):
    c=cv2.imread(f+'.png',-1).astype(np.float32);l=cv2.imread(f+'_n.png',-1).astype(np.float32);C=(c[...,:3]/255)**2.2;K=(l[...,:3]/255)**2.2;a=c[...,3:]/255
    def r(am,su,ky,rk,sd,bg):
        x=C*(np.array(am[::-1])+np.array(su[::-1])*((K[...,2:3]*(1-sd)+K[...,1:2]*sd)*ky+K[...,0:1]*rk));x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return (np.clip(x,0,1)**(1/2.2)*255)*a+np.array(bg)*(1-a)
    return r((.34,.41,.55),(1.55,1.36,1.06),.6,.74,.85,(215,190,150)),r((.31,.25,.35),(1.95,.92,.36),.3,1.3,.15,(120,150,215))
if __name__=='__main__':
    fs=sys.argv[2:];R=[two(f,0)[i%2] for i,f in enumerate(fs)];h=int(sys.argv[1]);R=[cv2.resize(x,(int(x.shape[1]*h/x.shape[0]),h),interpolation=cv2.INTER_AREA) for x in R];W=2400;rows=[[]];w=0
    for x in R:
        if w+x.shape[1]>W:rows.append([]);w=0
        rows[-1].append(x);w+=x.shape[1]
    M=max(sum(x.shape[1] for x in r) for r in rows);cv2.imwrite('s.png',np.vstack([np.hstack(r+[np.zeros((h,M-sum(x.shape[1] for x in r),3))]) for r in rows]).astype(np.uint8))
