import cv2,numpy as np,sys,glob,os
D=sys.argv[1];H=int(sys.argv[2]);ns=sys.argv[3:];R=[]
for n in ns:
    for f in sorted(glob.glob(f'{D}/{n}_[0-9][0-9].png')):
        c=cv2.imread(f,-1).astype(np.float32);a=c[...,3:]/255;K=(c[...,:3]/255)**2.2;nf=f.replace('.png','_n.png')
        if os.path.exists(nf):l=(cv2.resize(cv2.imread(nf),(c.shape[1],c.shape[0])).astype(np.float32)/255)**2.2;x=K*(np.array((.55,.41,.34))+np.array((1.06,1.36,1.55))*((l[...,2:3]*.15+l[...,1:2]*.85)*.6+l[...,0:1]*.74));x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);x=np.clip(x,0,1)**(1/2.2)*255
        else:x=np.clip(K*1.25,0,1)**(1/2.2)*255
        x=(x*a+np.array((165,185,200))*(1-a)).astype(np.uint8);x=cv2.resize(x,(int(x.shape[1]*H/x.shape[0]),H),interpolation=cv2.INTER_AREA);cv2.putText(x,n,(6,16),0,.45,(0,0,0),1);R.append(x)
rows=[[]];w=0
for x in R:
    if w+x.shape[1]>2000 and rows[-1]:rows.append([]);w=0
    rows[-1].append(x);w+=x.shape[1]
M=max(sum(x.shape[1] for x in r) for r in rows);cv2.imwrite('s.png',np.vstack([np.hstack(r+[np.zeros((H,M-sum(x.shape[1] for x in r),3))]) for r in rows]).astype(np.uint8))
