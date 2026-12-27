import numpy as np,cv2,glob,os,sys,json,OpenEXR
G=1/2.6;M=8.;N=16;C=4
rng=np.random.default_rng(1)
def enc(a):a=np.clip(np.nan_to_num(a.astype(np.float32)),0,M)/M;a=a**G*255;return np.clip(a+rng.uniform(-.5,.5,a.shape),0,255).round().astype(np.uint8)
def rd(p):return {k:v.pixels for q in OpenEXR.File(p).parts for k,v in q.channels.items() if 'Noisy' not in k}
def rgb(c,pre=''):
    for k in c:
        if k.endswith('Combined') or k in('RGBA','RGB') or k.endswith('Combined.RGBA'):
            if c[k].ndim==3:return c[k]
    q=[next(k for k in c if k==x or k.endswith('.'+x) and 'Combined' in k) for x in'RGB'];a=[k for k in c if k=='A' or k.endswith('.A') and 'Combined' in k];return np.stack([c[k] for k in q+a[:1]],-1)
one=lambda c,s:next((c[k] for k in c if s in k),None)
for k in (sys.argv[1:] if __name__=="__main__" else []):
    d=f'out/{k}/';o=f'w2/{k}/';os.makedirs(o,exist_ok=True);T=json.load(open(d+'meta.json'));sz=0;ax=lambda x:round(.5+(x-.5)*(1920/1080)/(720/1280),4)
    if not T.get('px'):
        T['fire']=[[ax(f[0])]+f[1:] for f in T['fire']]
        if 'shaft' in T:T['shaft']=[[ax(a),b] for a,b in T['shaft']]
        if 'dust' in T:T['dust'][0]=ax(T['dust'][0])
    if k=='bush':
        x,y,h,z=T['fire'][0];T['fire']=[[x+dx,y-dy,h*s,z+dz] for dx,dy,s,dz in((0,.012,1.,.0),(-.085,.04,.62,-.2),(.09,.035,.66,-.2),(.035,-.004,.55,-.35),(-.04,.10,.60,.1),(.06,.11,.52,.1))]
    if k=='den':T['shaft']=[[.56,-.05],[.385,.69]]
    if k=='jonah':T['fog']=[[.002,.045,.075],.038]
    def save(n,a,q):
        global sz;cv2.imwrite(o+n,a,[cv2.IMWRITE_WEBP_QUALITY,q]);sz+=os.path.getsize(o+n)
    c=rd(d+'bg.exr');a=rgb(c);save('bg.webp',enc(a[...,:3])[...,::-1],97);z=one(c,'Depth');z=one(c,'.Z') if z is None else z;z=z[...,0] if z.ndim==3 else z;ob=one(c,'Object Index');ob=one(c,'IndexOB') if ob is None else ob;ob=ob[...,0] if ob.ndim==3 else ob;zn=float(np.percentile(z,1));sk=(z>1e8).astype(np.float32);D=np.clip(zn/np.maximum(z,1e-3),0,1);aux=np.stack([sk,np.clip(ob,0,1),D],-1).astype(np.float32)
    aux[...,2]=cv2.GaussianBlur(aux[...,2],(0,0),1.5);save('aux.webp',(cv2.resize(aux,(360,640),interpolation=cv2.INTER_AREA)*255).round().astype(np.uint8),96);T['zn']=zn
    if os.path.exists(d+'glow.exr'):save('glow.webp',enc(rgb(rd(d+'glow.exr'))[...,:3])[...,::-1],92);T['glow']=1
    if 'box' in T:
        im=[rgb(rd(d+f'f{i:02d}.exr')).astype(np.float32) for i in range(N)];h,w=im[0].shape[:2];w,h=w//2*2,h//2*2;at=np.zeros((h*4,w*C,4),np.float32)
        for i,x in enumerate(im):at[i//C*h:i//C*h+h,i%C*w:i%C*w+w]=cv2.resize(x,(w,h))
        save('fig.webp',enc(at[...,:3])[...,::-1],91);save('figa.webp',(np.clip(at[...,3],0,1)*255).round().astype(np.uint8),92);T['fw'],T['fh']=w,h
    T['kb']=sz//1024;json.dump(T,open(o+'meta.json','w'));print(k,sz//1024,'KB zn %.2f'%zn,'water %.2f sky %.2f'%(aux[...,1].mean(),aux[...,0].mean()),list(c)[:6])
