import numpy as np,cv2,glob,os,sys,json
G=1/2.6;M=6.
def enc(a):a=np.clip(a.astype(np.float32),0,M)/M;a=a**G*255;return np.clip(a+np.random.default_rng(1).uniform(-.5,.5,a.shape),0,255).round().astype(np.uint8)
os.makedirs('web',exist_ok=True);sz=0
def save(n,a,q):
    global sz;cv2.imwrite('web/'+n,a,[cv2.IMWRITE_WEBP_QUALITY,q]);sz+=os.path.getsize('web/'+n)
for k in('dawn','night'):
    save(f'bg_{k}.webp',enc(np.load(f'bake/bg_{k}.npy')[...,:3])[...,::-1],97);save(f'boat_{k}.webp',enc(np.load(f'bake/boat_{k}.npy')[...,:3])[...,::-1],95)
save('boat_a.webp',np.clip(np.load('bake/boat_dawn.npy')[...,3].astype(np.float32)*255,0,255).round().astype(np.uint8),90)
b=np.load('bake/bg_dawn.npy')[...,:3].astype(np.float32).mean(2);hy=float((np.argmax(np.abs(np.diff(np.median(b[550:700,:],axis=1))))+551)/1280);print('horizon',hy)
fs=sorted(glob.glob('bake/fig_env_*.npy'));n=len(fs);C=6
A=np.load(fs[0]);h,w=A.shape[:2];s=.80;fw,fh=int(w*s)//2*2,int(h*s)//2*2;R=-(-24//C)
for p in('env','sun'):
    at=np.zeros((fh*R,fw*C,4),np.uint8)
    for i in range(24):
        f=f'bake/fig_{p}_{min(i,n-1):02d}.npy'
        if not os.path.exists(f):continue
        a=np.load(f).astype(np.float32);a=cv2.resize(a,(fw,fh),interpolation=cv2.INTER_AREA);al=np.load(f.replace('_sun_','_env_')).astype(np.float32)[...,3];al=np.clip(cv2.resize(al,(fw,fh),interpolation=cv2.INTER_AREA),0,1)
        # colour stays premultiplied (as baked), so edges blend exactly like the original
        q=enc(a[...,:3]);y,x=i//C*fh,i%C*fw;at[y:y+fh,x:x+fw,:3]=q[...,::-1];at[y:y+fh,x:x+fw,3]=(al*255).round()
    save(f'fig_{p}.webp',at[...,:3],95)
    if p=='env':save('fig_a.webp',at[...,3],94)
json.dump(dict(fw=fw,fh=fh,C=C,R=R,box=[.03,.60,.20,.86],M=M,G=G,hy=hy,boat=[.36,.86,.22,.56]),open('web/meta.json','w'));print('frames',n,'atlas',at.shape,'MB %.2f'%(sz/1e6))
