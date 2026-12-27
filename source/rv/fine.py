"""fine.py: 12 real poses -> 23 smooth frames (movement measured between each pair), one sheet with 6 columns"""
import cv2,numpy as np,math
from PIL import Image
from pack_bleed import bleed
def pack(nm,F,way,fps,close,cx,cz,w,h,d):
    I=[cv2.imread(f,-1) for f in F];H,W=I[0].shape[:2];L=[cv2.resize(cv2.imread(f.replace('.png','_n.png'),-1),(W,H),interpolation=cv2.INTER_LINEAR) for f in F]
    al=np.max([i[...,3] for i in I],0);ys,xs=np.where(al>10);x0,x1,y0,y1=max(0,int(xs.min())-7),min(W,int(xs.max())+8),max(0,int(ys.min())-7),min(H,int(ys.max())+8)
    if close:y1=H
    pm=lambda i:np.dstack([i[...,:3].astype(np.float32)*(i[...,3:]/255.),i[...,3].astype(np.float32)])
    C_=[pm(i) for i in I];N_=[np.dstack([bleed(l[...,:3],np.minimum(l[...,3],c[...,3])).astype(np.float32)]) for l,c in zip(L,I)]
    G=[cv2.cvtColor(np.clip(c[...,:3]+(255-c[...,3:])*.5,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY) for c in C_];ds=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);wp=lambda im,fl,k:cv2.remap(im,xx+fl[...,0]*k,yy+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out=[];n=len(F);pairs=n if way=='L' else n-1
    for i in range(n):
        out.append((C_[i],N_[i]))
        if i<pairs:
            j=(i+1)%n;f=cv2.GaussianBlur(ds.calc(G[i],G[j],None),(0,0),2.);b=cv2.GaussianBlur(ds.calc(G[j],G[i],None),(0,0),2.);out.append(((wp(C_[i],f,-.5)+wp(C_[j],b,-.5))*.5,(wp(N_[i],f,-.5)+wp(N_[j],b,-.5))*.5))
    cw,ch=x1-x0,y1-y0;C=6 if cw/ch<1.25 else 4;N=len(out);r=math.ceil(N/C);k=min(1,4090/(C*cw),math.sqrt((8.6e6 if close else 7.4e6)/(cw*ch*C*r)),4090/((r+math.ceil(N/(2*C))/2)*ch));w2=int(cw*k)//4*4;h2=int(ch*k)//4*4;lr=math.ceil(N/(2*C));S=np.zeros((h2*r+h2//2*lr,w2*C,4),np.uint8);S[h2*r:,:,3]=255
    for i,(c,l) in enumerate(out):
        a=c[...,3];p=np.clip(c[...,:3]/np.maximum(a[...,None],1)*255,0,255);p=bleed(p.astype(np.uint8),np.clip(a,0,255).astype(np.uint8))[y0:y1,x0:x1];a=np.clip((a[y0:y1,x0:x1]-5)*255/245,0,255).astype(np.uint8);q,o=divmod(i,C);S[q*h2:q*h2+h2,o*w2:o*w2+w2]=np.dstack([cv2.resize(p,(w2,h2),interpolation=cv2.INTER_AREA),cv2.resize(a,(w2,h2),interpolation=cv2.INTER_AREA)]);q,o=divmod(i,2*C);S[h2*r+q*(h2//2):h2*r+q*(h2//2)+h2//2,o*(w2//2):o*(w2//2)+w2//2,:3]=cv2.resize(np.clip(l[y0:y1,x0:x1],0,255).astype(np.uint8),(w2//2,h2//2),interpolation=cv2.INTER_AREA)
    Image.fromarray(cv2.cvtColor(S,cv2.COLOR_BGRA2RGBA)).save(d,quality=78,alpha_quality=80,method=5)
    X=lambda x:float(round((cx+(x/W-.5)*w)/1.95,4));Y=lambda y:float(round((cz+(.5-y/H)*h)/1.95,4));o6=6 if way=='P' else 12
    return[o6,o6//2,way,round(fps*(o6-1)/(n-1),2) if way!='L' else fps*o6/n,int(close),X(x0),Y(y1),X(x1),Y(y0),h2,None,None,None,{'n':N,'c':C,'r':r,'fps':round(fps*2,2)}]

def film(nm,F,way,fps,close,cx,cz,w,h,d):
    """actors filmed under real light: colour only"""
    I=[cv2.imread(f,-1) for f in F]
    for i in I:# the dark inside of a neckline becomes cloth and skin
        H,W=i.shape[:2];k=((i[...,:3].max(2)<20)&(i[...,3]>240)).astype(np.uint8);n_,lb,st,_=cv2.connectedComponentsWithStats(k);mk=np.zeros_like(k)
        for q in range(1,n_):
            _x,_y,_w,_h,_s=st[q]
            if 20<_s<W*H*.0020 and _s>.20*_w*_h and max(_w,_h)<W*.09:mk[lb==q]=1
        if mk.any():i[...,:3]=cv2.inpaint(i[...,:3].copy(),cv2.dilate(mk,np.ones((7,7),np.uint8)),6,cv2.INPAINT_TELEA);H,W=I[0].shape[:2];al=np.max([i[...,3] for i in I],0);ys,xs=np.where(al>10);x0,x1,y0,y1=max(0,int(xs.min())-7),min(W,int(xs.max())+8),max(0,int(ys.min())-7),min(H,int(ys.max())+8)
    if close:y1=H
    import os,json
    B7='/home/claude/rv/fr7/';X7=[B7+os.path.basename(f)[:-6] for f in F];ex=all(os.path.exists(x+'_m.png') for x in X7) and not os.path.exists(B7+nm+'.lock');MJ=json.load(open(B7+nm+'.json')) if ex else {};sp=MJ.get('sp',0) if ex and all(os.path.exists(x+'_b.png') for x in X7) else 0
    K_=[cv2.resize(cv2.imread(x+'_m.png',-1)[...,:3],(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32) for x in X7] if ex else None
    def lay(i,x,t):
        q=cv2.imread(x+t,-1);z=np.minimum(q[...,3:],i[...,3:])/255.;r=i.copy();r[...,:3]=i[...,:3]*(1-z)+q[...,:3]*z;return r
    MA=[[lay(i,x,t) for i,x in zip(I,X7)] for t in('_a.png','_b.png')] if sp else None
    pm=lambda i:np.dstack([i[...,:3].astype(np.float32)*(i[...,3:]/255.),i[...,3].astype(np.float32)]);C_=[pm(i) for i in I];MA=[[pm(i) for i in q] for q in MA] if sp else None
    G=[cv2.cvtColor(np.clip(c[...,:3]+(255-c[...,3:])*.4,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY) for c in C_];ds=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);wp=lambda im,fl,k:cv2.remap(im,xx+fl[...,0]*k,yy+fl[...,1]*k,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    out=[];ok_=[];om=[[],[]];n=len(F);hard=nm in('baaldance','rodcast','cainstrike','davidrun','stonehit');pairs=0 if hard else n if way=='L' else n-1
    for i in range(n):
        out.append(C_[i]);ex and ok_.append(K_[i]);[om[z].append(MA[z][i]) for z in(0,1) if sp]
        if i<pairs:
            j=(i+1)%n;f=cv2.GaussianBlur(ds.calc(G[i],G[j],None),(0,0),2.);b=cv2.GaussianBlur(ds.calc(G[j],G[i],None),(0,0),2.);mid=lambda Q:(wp(Q[i],f,-.5)+wp(Q[j],b,-.5))*.5;out.append(mid(C_));ex and ok_.append(mid(K_));[om[z].append(mid(MA[z])) for z in(0,1) if sp]
    cw,ch=x1-x0,y1-y0;C=6 if cw/ch<1.25 else 4;N=len(out);r=math.ceil(N/C);k=min(1,4090/(C*cw),math.sqrt(9.4e6/(cw*ch*C*r)),4090/(r*ch));w2=int(cw*k)//4*4;h2=int(ch*k)//4*4;S=np.zeros((h2*r,w2*C,4),np.uint8)
    for i,c in enumerate(out):
        a=c[...,3];p=np.clip(c[...,:3]/np.maximum(a[...,None],1)*255,0,255);p=bleed(p.astype(np.uint8),np.clip(a,0,255).astype(np.uint8))[y0:y1,x0:x1];a=np.clip((a[y0:y1,x0:x1]-42)*255/196,0,255).astype(np.uint8);q,o=divmod(i,C);S[q*h2:q*h2+h2,o*w2:o*w2+w2]=np.dstack([cv2.resize(p,(w2,h2),interpolation=cv2.INTER_AREA),cv2.resize(a,(w2,h2),interpolation=cv2.INTER_AREA)])
    ex_={}
    if ex:# below the pictures: which pixels are clothing (red, green: tunics; blue: cloaks and scarves), at half size
        lr=math.ceil(N/(2*C));hm=h2//2;T=np.zeros((hm*lr,w2*C,4),np.uint8);T[...,3]=255;sm=np.zeros((3,3));wt=np.zeros(3)
        for i,m in enumerate(ok_):
            m=np.clip(cv2.resize(m[y0:y1,x0:x1],(w2//2,hm),interpolation=cv2.INTER_AREA),0,255);q,o=divmod(i,2*C);T[q*hm:q*hm+hm,o*(w2//2):o*(w2//2)+w2//2,:3]=m
            if i%4==0:
                q,o=divmod(i,C);c=cv2.resize(S[q*h2:q*h2+h2,o*w2:o*w2+w2],(w2//2,hm),interpolation=cv2.INTER_AREA).astype(float)
                for z,ch_ in enumerate((2,1,0)):k_=m[...,ch_]>200;sm[z]+=c[k_][:,[2,1,0]].sum(0) if k_.any() else 0;wt[z]+=k_.sum()
        ex_['my']=h2*r;ex_['rc']=[[int(v) for v in sm[z]/wt[z]] if wt[z]>120 else 0 for z in range(3)];S=np.vstack([S,T])
    if sp:# and the lower faces, closed and open
        fr=[[cv2.resize(om[z][i][y0:y1,x0:x1],(w2,h2),interpolation=cv2.INTER_AREA) for z in(0,1)] for i in range(N)];D_=[cv2.GaussianBlur(cv2.dilate((np.abs(a[...,:3]-b[...,:3]).max(2)>9).astype(np.float32),np.ones((5,5))),(0,0),3) for a,b in fr];cells=[]
        for i,d_ in enumerate(D_):
            n_,lb,st,_=cv2.connectedComponentsWithStats((cv2.dilate(d_,np.ones((15,15)))>.15).astype(np.uint8));st=sorted([tuple(int(v) for v in st[q]) for q in range(1,n_) if st[q][4]>160],key=lambda v:-v[4])[:sp];cells.append([(max(0,x-6),max(0,y-6),min(w2,x+w+6),min(h2,y+h+6)) for x,y,w,h,_ in st])
        if any(cells):
            cw_=max(b[2]-b[0] for c in cells for b in c);ch_=max(b[3]-b[1] for c in cells for b in c);cw_+=cw_%2;ch_+=ch_%2;L_=[(i,b,z) for i,c in enumerate(cells) for b in c for z in(0,1)];pr=max(1,(w2*C)//cw_);T=np.zeros((math.ceil(len(L_)/pr)*ch_,w2*C,4),np.uint8);at=[[] for _ in range(N)]
            for q,(i,b,z) in enumerate(L_):
                p=fr[i][z][b[1]:b[3],b[0]:b[2]];g=np.clip(D_[i][b[1]:b[3],b[0]:b[2]]*1.6,0,1);e=np.minimum(np.minimum(np.arange(p.shape[1])[None]+1,p.shape[1]-np.arange(p.shape[1])[None]),np.minimum(np.arange(p.shape[0])[:,None]+1,p.shape[0]-np.arange(p.shape[0])[:,None]))/6.;g=g*np.clip(e,0,1)*(p[...,3]/255.);yy_,xx_=divmod(q,pr);c=np.clip(p[...,:3]/np.maximum(p[...,3:],1)*255,0,255).astype(np.uint8);T[yy_*ch_:yy_*ch_+p.shape[0],xx_*cw_:xx_*cw_+p.shape[1]]=np.dstack([c,(g*255).astype(np.uint8)])
                if z==0:at[i].append([b[0],b[1],q])
            ex_['mo']=[S.shape[0],cw_,ch_,pr];ex_['at']=at;S=np.vstack([S,T])
    Image.fromarray(cv2.cvtColor(S,cv2.COLOR_BGRA2RGBA)).save(d,quality=80,alpha_quality=80,method=5)
    X=lambda x:float(round((cx+(x/W-.5)*w)/1.95,4));Y=lambda y:float(round((cz+(.5-y/H)*h)/1.95,4));o6=6 if way=='P' else 12
    return[o6,o6//2,way,round(fps*(o6-1)/(n-1),2) if way!='L' else fps*o6/n,int(close),X(x0),Y(y1),X(x1),Y(y0),h2,None,None,None,{'n':N,'c':C,'r':r,'fps':round(fps*(1 if hard else 2),2),'b':1,**({'x':1} if hard else {}),**ex_}]
