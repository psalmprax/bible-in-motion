import numpy as np,cv2,os,sys,json
from packall import enc,rd,rgb,one
C,Rr,N=6,4,24;FL=40.
for k in sys.argv[1:]:
    d=f'out3/{k}/';o=f'w3/{k}/';os.makedirs(o,exist_ok=True);T=json.load(open(d+'meta.json'));sz=0
    def save(n,a,q):
        global sz;cv2.imwrite(o+n,a,[cv2.IMWRITE_WEBP_QUALITY,q]);sz+=os.path.getsize(o+n)
    if k=='bush':x,y,h,z=T['fire'][0];T['fire']=[[x+dx,y-dy,h*s,z+dz] for dx,dy,s,dz in((0,.012,1.,.0),(-.085,.04,.62,-.2),(.09,.035,.66,-.2),(.035,-.004,.55,-.35),(-.04,.10,.60,.1),(.06,.11,.52,.1))]
    if k=='den':T['shaft']=[[.56,-.05],[.385,.69]]
    if k=='jonah':T['fog']=[[.002,.045,.075],.038]
    c=rd(d+'bg.exr');a=rgb(c);save('bg.webp',enc(a[...,:3])[...,::-1],96);z=one(c,'Depth');ob=one(c,'Object Index');z=z[...,0] if z.ndim==3 else z;ob=ob[...,0] if ob.ndim==3 else ob
    n=N+6 if T['sea'] else N;im=[];zs=None
    for i in range(n):
        q=rd(d+f'f{i:02d}.exr');im.append(np.nan_to_num(rgb(q).astype(np.float32)))
        if i==0:zs=one(q,'Depth');zs=zs[...,0] if zs.ndim==3 else zs
        if k=='jonah':
            zz=one(q,'Depth');zz=zz[...,0] if zz.ndim==3 else zz;h,w=zz.shape;b=T['box'];Y=(b[2]+(b[3]-b[2])*(np.arange(h)+.5)/h)[:,None];f=1-np.exp(-np.minimum(zz,60)*T['fog'][1]);K=np.array(T['fog'][0])*(.35+1.9*(1-Y)[...,None]**1.6);A=im[-1][...,3:];im[-1][...,:3]=im[-1][...,:3]*(1-f[...,None])+K*f[...,None]*A
    if T['sea']:
        # the sea's end is blended into its beginning
        for j in range(6):t=(j+1)/7;t=t*t*(3-2*t);im[j]=im[N+j]*(1-t)+im[j]*t
        im=im[:N]
    h,w=im[0].shape[:2];w,h=w//4*4,h//4*4;im=[cv2.resize(x,(w,h),interpolation=cv2.INTER_AREA) for x in im];zn=float(min(np.percentile(z,1),np.percentile(zs[zs<1e8],2) if (zs<1e8).any() else 99))
    sk=(z>1e8).astype(np.float32);D=np.clip(zn/np.maximum(z,1e-3),0,1);aux=np.stack([sk,np.where(ob==1,1.,np.where(ob==2,.5,0.)),D],-1).astype(np.float32);aux[...,2]=cv2.GaussianBlur(aux[...,2],(0,0),1.5);save('aux.webp',(cv2.resize(aux,(360,640),interpolation=cv2.INTER_AREA)*255).round().astype(np.uint8),96);T['zn']=zn
    if os.path.exists(d+'glow.exr'):save('glow.webp',enc(rgb(rd(d+'glow.exr'))[...,:3])[...,::-1],93);T['glow']=1
    mz=np.clip(zn/np.maximum(cv2.resize(zs,(w//2,h//2),interpolation=cv2.INTER_NEAREST),1e-3),0,1);save('mz.webp',(mz*255).round().astype(np.uint8),95)
    g=lambda x:cv2.cvtColor(enc(x[...,:3]+.22*(1-np.clip(x[...,3:],0,1))),cv2.COLOR_RGB2GRAY);dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM);G=[g(x) for x in im];at=np.zeros((h*Rr,w*C,4),np.float32);ft=np.zeros((h//2*Rr,w//2*C,3),np.uint8);mx=0
    for i,x in enumerate(im):
        r,cc=i//C,i%C;at[r*h:r*h+h,cc*w:cc*w+w]=x;f=dis.calc(G[i],G[(i+1)%N],None);f=cv2.GaussianBlur(f,(0,0),2.);mx=max(mx,np.percentile(np.abs(f),99.9));s=np.clip(f/FL,-1,1);e=np.sign(s)*np.sqrt(np.abs(s))*.5+.5;e=cv2.resize(e,(w//2,h//2),interpolation=cv2.INTER_AREA);ft[r*h//2:(r+1)*h//2,cc*w//2:(cc+1)*w//2,2]=(e[...,0]*255).round();ft[r*h//2:(r+1)*h//2,cc*w//2:(cc+1)*w//2,1]=(e[...,1]*255).round()
    save('fig.webp',enc(at[...,:3])[...,::-1],90);save('figa.webp',(np.clip(at[...,3],0,1)*255).round().astype(np.uint8),90);save('flow.webp',ft,95);T['fw'],T['fh']=w,h;T['kb']=sz//1024;json.dump(T,open(o+'meta.json','w'));print(k,sz//1024,'KB atlas',at.shape[:2],'zn %.2f flow %.1f'%(zn,mx))
