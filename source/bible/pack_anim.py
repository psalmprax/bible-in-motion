import cv2,numpy as np,glob,os,json,sys
B='/home/claude/b3d/';M={'shepherd':'shep','elijah':'eli'};R={v:k for k,v in M.items()};CY={'chariot':8,'camel':8,'donkey':8,'lion':8,'horse':8,'flock':8,'lamb':8,'oxen':8,'deer':8,'wolf':8,'pigs':8,'dove':8,'eagle':8,'family':10,'soldiers':10,'israel':10}
G={}
for f in sorted(glob.glob(B+'frames/*_*_??.png')):
    a=os.path.basename(f)[:-7];G.setdefault(a,[]).append(f)
D={};tot=0
for a,fs in G.items():
    n,c=a.rsplit('_',1);out=R.get(n,n);lg=B+f'frames/{a}.log' if n not in CY and n!='crowd' else B+f'frames/{n}.log'
    if n!='gol1' or c!='walk':
        if not os.path.exists(lg) or 'frames %d'%len(fs) not in open(lg).read():print('unfinished',a);continue
    st=cv2.imread(B+n+'.png',-1);ys,xs=np.where(st[...,3]>12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=x1-x0,y1-y0;k=min(500/w,500/h);W,H=round(w*k),round(h*k);ox=(512-W)//2
    sh=256 if c=='fall' else 64 if c in('sit','fly') else 0;qx=lambda p:((p-sh-x0)*k+ox)/512-.5;sv=64 if c in('fall','sit','fly') else 0;qy=lambda p:1-((p-sv-y1)*k+507)/512
    I=[cv2.imread(f,-1) for f in fs];N=[cv2.imread(f.replace('.png','_n.png'),-1) for f in fs];al=np.max([i[...,3] for i in I],0);ys,xs=np.where(al>12);X0,X1,Y0,Y1=max(0,xs.min()-3),min(al.shape[1],xs.max()+4),max(0,ys.min()-3),min(al.shape[0],ys.max()+4)
    rot=(X1-X0)>(Y1-Y0)*1.02;S=np.zeros((1024,1792,4),np.uint8);SN=np.zeros((512,896,3),np.uint8);SN[:]=(255,128,128)
    for i,(p,q) in enumerate(zip(I,N)):
        m=(p[...,3]==0).astype(np.uint8);b=np.ones((3,3),np.uint8);rgb=p[...,:3].copy();near=cv2.dilate(1-m,b,iterations=4);rgb[(m==1)]=0;rgb=cv2.inpaint(rgb,(m&near),3,cv2.INPAINT_TELEA);kk=cv2.edgePreservingFilter(rgb,flags=1,sigma_s=4,sigma_r=.14);rgb=cv2.addWeighted(kk,1.35,cv2.GaussianBlur(kk,(0,0),1.6),-.35,0)
        af=p[...,3:].astype(np.float32)/255;nn=cv2.GaussianBlur(q[...,:3].astype(np.float32)*af,(0,0),.9)/np.maximum(cv2.GaussianBlur(af[...,0],(0,0),.9)[...,None],.02);nn=np.where(af>0,nn,np.array([255,128,128],np.float32)).clip(1,255).astype(np.uint8)
        e=np.dstack([rgb,p[...,3]])[Y0:Y1,X0:X1];z=nn[Y0:Y1,X0:X1]
        if rot:e=e.transpose(1,0,2);z=z.transpose(1,0,2)
        r_,c_=divmod(i,7);S[r_*512:r_*512+512,c_*256:c_*256+256]=cv2.resize(e,(256,512),interpolation=cv2.INTER_AREA);SN[r_*256:r_*256+256,c_*128:c_*128+128]=cv2.resize(z,(128,256),interpolation=cv2.INTER_AREA)
    from PIL import Image
    A_=S[...,3]>0;S[~A_]=0
    for p,q,Q in((f'site/art/{out}_{c}.webp',cv2.cvtColor(S,cv2.COLOR_BGRA2RGBA),60),(f'site/art/{out}_{c}_n.webp',cv2.cvtColor(SN,cv2.COLOR_BGR2RGB),60)):Image.fromarray(q).save(p,quality=Q,alpha_quality=62,method=6);tot+=os.path.getsize(p)
    D.setdefault(out,{})[c]=[len(fs),round(qx(X0),4),round(qy(Y1),4),round(qx(X1),4),round(qy(Y0),4),int(rot),CY.get(n,10) if c in('walk','run','fly') else len(fs)]
open('anims.js','w').write("/* strips of frames: figure, clip, [frames, left, bottom, right, top, turned, frames in the walking loop] */\nconst ANIM="+json.dumps(D,separators=(',',':'))+";\n");print(len(D),'figures',sum(map(len,D.values())),'clips',tot//1024,'KB')
