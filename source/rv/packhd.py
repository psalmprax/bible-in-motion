"""packhd.py: acted scenes -> one sheet each (two rows of colour, one row of light) and hd.js"""
import cv2,numpy as np,glob,os,sys,json
from PIL import Image
sys.path.insert(0,'/home/claude/rv');from pack_bleed import bleed
import ast,re,math
src=open('/home/claude/rv/scenes3.py').read();Z={}
GONE={'walkwater','stormcalm','noahark'}
src+=open('/home/claude/rv/hq/water.py').read()
for m in re.finditer(r"@scene\((.*?)\)\ndef (\w+)\(\):",src):Z[m[2]]=eval('('+m[1]+')')
for g in GONE:Z.pop(g,None)
B='/home/claude/rv/';O=B+'app/art/';J=B+'app/hd.json';D=json.load(open(J)) if os.path.exists(J) else {}
for g in GONE:D.pop(g,None);os.path.exists(O+'h_'+g+'.webp') and os.remove(O+'h_'+g+'.webp')
for nm,(n,way,fps,close,(cx,cz,w,h)) in Z.items():
    F=[f'{B}fr3/{nm}_{i:02d}.png' for i in range(n)];d=O+'h_'+nm+'.webp'
    F4=[f.replace('/fr3/','/fr4/') for f in F];HQ=nm in('jwater','pfear','caught')
    if all(os.path.exists(f) and os.path.exists(f.replace('.png','_n.png')) for f in F4) and not os.path.exists(f'{B}fr4/{nm}.lock'):F=F4;HQ=True
    n5=12 if way=='P' and n==6 else n;F5=[f'{B}fr6/{nm}_{i:02d}_n.png' for i in range(n5)]
    if all(os.path.exists(f) for f in F5) and not os.path.exists(f'{B}fr6/{nm}.lock'):
        if os.path.exists(d) and nm in D and len(D[nm])>13 and D[nm][13].get('b') and os.path.getmtime(d)>max(os.path.getmtime(f) for f in F5+[x for x in[f'{B}fr7/{nm}.json'] if os.path.exists(x) and not os.path.exists(f'{B}fr7/{nm}.lock')]):continue
        import fine;D[nm]=fine.film(nm,F5,way,fps*(2 if n5!=n else 1),close,cx,cz,w,h,d);print(nm,'film',os.path.getsize(d)//1024,'KB',D[nm],flush=True);continue
    if not all(os.path.exists(f.replace('.png','_n.png')) for f in F):
        if '-q' not in sys.argv:print('wait',nm);continue
        continue
    if os.path.exists(d) and nm in D and os.path.getmtime(d)>max(os.path.getmtime(f) for f in F) and '--all' not in sys.argv:continue
    I=[cv2.imread(f,-1) for f in F];H,W=I[0].shape[:2];L=[cv2.imread(f.replace('.png','_n.png'),-1) for f in F];al=np.max([i[...,3] for i in I],0);ys,xs=np.where(al>10);x0,x1,y0,y1=max(0,xs.min()-7),min(W,xs.max()+8),max(0,ys.min()-7),min(H,ys.max()+8)
    if HQ:
        # collar: the dark inside of a neckline becomes cloth and skin
        for i,l in zip(I,L):
            g=i[...,:3].max(2);a=i[...,3];k=((g<26)&(a>240)).astype(np.uint8);n_,lb,st,_=cv2.connectedComponentsWithStats(k);mk=np.zeros_like(k)
            for q in range(1,n_):
                x_,y_,w_,h_,s_=st[q]
                if 14<s_<W*H*.0016 and s_>.22*w_*h_ and max(w_,h_)<W*.09:mk[lb==q]=1
            if mk.any():mk=cv2.dilate(mk,np.ones((5,5),np.uint8));i[...,:3]=cv2.inpaint(i[...,:3].copy(),mk,5,cv2.INPAINT_TELEA);m2=cv2.resize(mk,(l.shape[1],l.shape[0]),interpolation=cv2.INTER_NEAREST);l[...,:3]=cv2.inpaint(l[...,:3].copy(),m2,3,cv2.INPAINT_TELEA)
        for i in I:f=i[...,:3].astype(np.float32)/255;lu=f.mean(2,keepdims=True);i[...,:3]=np.clip(f*(1+1.05*np.exp(-lu*4.2))*255,0,255).astype(np.uint8)
    if close:y1=H
    cw,ch=x1-x0,y1-y0;k=min(1,math.sqrt(380e3/(cw*ch)) if 0 else 1,4096/(n//2)/cw);cw2=int(cw*k)//4*4;ch2=int(ch*k)//4*4;C=n//2;S=np.zeros((ch2*2+ch2//2,cw2*C,4),np.uint8);S[ch2*2:,:,3]=255
    for i,(c,l) in enumerate(zip(I,L)):
        a=c[...,3];p=bleed(c[...,:3],a)[y0:y1,x0:x1];a=np.clip((a[y0:y1,x0:x1].astype(int)-5)*255//245,0,255).astype(np.uint8);l=cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR);q=bleed(l[...,:3],np.minimum(l[...,3],c[...,3]))[y0:y1,x0:x1];r,o=divmod(i,C)
        S[r*ch2:r*ch2+ch2,o*cw2:o*cw2+cw2]=np.dstack([cv2.resize(p,(cw2,ch2),interpolation=cv2.INTER_AREA),cv2.resize(a,(cw2,ch2),interpolation=cv2.INTER_AREA)]);S[ch2*2:,i*cw2//2:i*cw2//2+cw2//2,:3]=cv2.resize(q,(cw2//2,ch2//2),interpolation=cv2.INTER_AREA)
    Image.fromarray(cv2.cvtColor(S,cv2.COLOR_BGRA2RGBA)).save(d,quality=84 if HQ else 74,alpha_quality=80,method=5)
    X=lambda x:round((cx+(x/W-.5)*w)/1.95,4);Y=lambda y:round((cz+(.5-y/H)*h)/1.95,4);D[nm]=[n,C,way,fps,int(close),X(x0),Y(y1),X(x1),Y(y0),ch2];print(nm,S.shape[:2],os.path.getsize(d)//1024,'KB',D[nm],flush=True)
json.dump(D,open(J,'w'));open(B+'app/hd.js','w').write("/* acted scenes: [frames, columns, way (P there and back, L round, O once), frames a second, close?, left, bottom, right, top (in body heights), cell height] */\nconst HDS="+json.dumps(D,separators=(',',':'))+";\n")
print(len(D),'acted scenes, %.1f MB'%(sum(os.path.getsize(f) for f in glob.glob(O+'h_*.webp'))/1e6))
