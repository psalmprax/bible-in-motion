"""turn the baked pictures into what the phone loads: stills (colour | light), strips, places, skies"""
import cv2,numpy as np,json,os,sys,glob
from PIL import Image
B='/home/claude/rv/';O=B+'app/art/';os.makedirs(O,exist_ok=True);M={'shepherd':'shep','elijah':'eli'};CELL=768
N='tree flock shepherd animals table lamb carry elijah woman king soldiers soldier angel kneel teacher crowd family heal lying donkey camel lion horse chariot snake pair altar throne manger bush well scroll tablets wheat vine tent house cave temple city crosses tomb ship boat ark fish man dove calf goliath statue ladder basket tower covenant oxen lampstand bones harp pots loaves coins frogs pigs scales crown anchor potter stones net eagle deer wolf dragon horn sword jesus moses pharaoh priest paul peter joseph prophet abraham joshua david solomon babking persian herod mary queen ruth egypt babylon nineveh rome jerusalem ruins dav1 dav2 dav3 dav4 gol1 gol2 israel tombdoor rollstone kneelm kneelr'.split()
GLOW={'egypt','babylon','nineveh','rome','jerusalem','house','tent','city','temple','tomb','ruins'}
def bleed(c,a,n=10):
    """carry edge colours outward so small sizes never pick up black"""
    c=c.astype(np.float32);w=(a>40).astype(np.float32);C=c*w[...,None];o=C.copy();W=w.copy()
    H_,W_=a.shape
    for s in(1,2,4,8,16,32,64):
        h2,w2=max(2,H_//s),max(2,W_//s);b=cv2.resize(C,(w2,h2),interpolation=cv2.INTER_AREA);k=cv2.resize(w,(w2,h2),interpolation=cv2.INTER_AREA);b=cv2.GaussianBlur(b,(0,0),1.);k=cv2.GaussianBlur(k,(0,0),1.);b=cv2.resize(b,(W_,H_),interpolation=cv2.INTER_LINEAR);k=cv2.resize(k,(W_,H_),interpolation=cv2.INTER_LINEAR);m=(W<.5)&(k>4e-3);o[m]=b[m]/k[m][:,None];W[m]=1
    return np.clip(o,0,255).astype(np.uint8)
def windows(c):
    b,g,r=[c[...,q].astype(int) for q in range(3)];w=(r>246)&(g>190)&(g<238)&(b>100)&(b<206)&(r-b>48);return w
def new(src,dst):return '--all' in sys.argv or not os.path.exists(dst) or os.path.getmtime(dst)<os.path.getmtime(src)
S=CELL/512;miss=[]
for n in N:
    f=B+M.get(n,n);d=O+n+'.webp'
    if not os.path.exists(f+'_n.png') or not os.path.exists(f+'.png'):miss.append(n);continue
    if not new(f+'_n.png',d):continue
    c=cv2.imread(f+'.png',-1);l=cv2.imread(f+'_n.png',-1);ys,xs=np.where(c[...,3]>12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=x1-x0,y1-y0;k=min(500*S/w,500*S/h);W,H=round(w*k),round(h*k);X=(CELL-W)//2;Y=round(507*S)-H
    p=bleed(c[...,:3],c[...,3]);q=bleed(l[...,:3],l[...,3])
    if n in GLOW:m=cv2.dilate(windows(c).astype(np.uint8),np.ones((5,5),np.uint8))>0;p[m]=(112,206,255)
    R=lambda z:cv2.resize(z[y0:y1,x0:x1],(W,H),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);A=np.zeros((CELL,CELL*2,4),np.uint8);A[:,CELL:,3]=255;A[Y:Y+H,X:X+W,:3]=R(p);A[Y:Y+H,X:X+W,3]=np.clip((R(c[...,3]).astype(int)-6)*255//243,0,255);z=np.zeros((CELL,CELL,3),np.uint8);z[Y:Y+H,X:X+W]=R(q);z=bleed(z,(cv2.copyMakeBorder(R(c[...,3]),Y,CELL-Y-H,X,CELL-X-W,cv2.BORDER_CONSTANT)));A[:,CELL:,:3]=z;Image.fromarray(cv2.cvtColor(A,cv2.COLOR_BGRA2RGBA)).save(d,quality=80,alpha_quality=80,method=5)
R_={v:k for k,v in M.items()};CY={'chariot':8,'camel':8,'donkey':8,'lion':8,'horse':8,'flock':8,'lamb':8,'oxen':8,'deer':8,'wolf':8,'pigs':8,'dove':8,'eagle':8,'family':10,'soldiers':10,'israel':10};G={}
for f in sorted(glob.glob(B+'frames/*_*_??.png')):G.setdefault(os.path.basename(f)[:-7],[]).append(f)
jf=O+'../anims.json';D=json.load(open(jf)) if os.path.exists(jf) else {};want={'walk':(13,10),'run':(13,),'fall':(14,),'down':(10,),'sit':(8,),'raise':(10,),'sling':(14,),'fly':(8,)}
for a,fs in G.items():
    n,c=a.rsplit('_',1);out=R_.get(n,n);need=CY.get(n,10 if n=='crowd' else 13) if c=='walk' else want[c][0];d=f'{O}{out}_{c}.webp'
    if len(fs)<need or not os.path.exists(fs[-1].replace('.png','_n.png')) or not os.path.exists(B+n+'.png'):miss.append(a);continue
    if not new(fs[-1],d) and c in D.get(out,{}):continue
    st=cv2.imread(B+n+'.png',-1);s0=512/st.shape[0];ys,xs=np.where(st[...,3]>12);x0,x1,y0,y1=[v*s0 for v in(xs.min(),xs.max()+1,ys.min(),ys.max()+1)];w,h=x1-x0,y1-y0;k=min(500/w,500/h);W=w*k;ox=(512-W)/2
    sh=256 if c=='fall' else 64 if c in('sit','fly') else 0;qx=lambda p:((p-sh-x0)*k+ox)/512-.5;sv=64 if c in('fall','sit','fly') else 0;qy=lambda p:1-((p-sv-y1)*k+507)/512
    I=[cv2.imread(f,-1) for f in fs];L=[cv2.imread(f.replace('.png','_n.png'),-1) for f in fs];al=np.max([i[...,3] for i in I],0);ys,xs=np.where(al>12);X0,X1,Y0,Y1=max(0,xs.min()-3),min(al.shape[1],xs.max()+4),max(0,ys.min()-3),min(al.shape[0],ys.max()+4);rot=(X1-X0)>(Y1-Y0)*1.02;P=np.zeros((1024,1792,4),np.uint8);Q=np.zeros((512,896,3),np.uint8)
    for i,(p,q) in enumerate(zip(I,L)):
        e=np.dstack([bleed(p[...,:3],p[...,3]),p[...,3]])[Y0:Y1,X0:X1];z=bleed(q[...,:3],q[...,3])[Y0:Y1,X0:X1]
        if rot:e=e.transpose(1,0,2);z=z.transpose(1,0,2)
        r,o=divmod(i,7);e=cv2.resize(e,(256,512),interpolation=cv2.INTER_AREA);e[...,3]=np.clip((e[...,3].astype(int)-6)*255//243,0,255);P[r*512:r*512+512,o*256:o*256+256]=e;Q[r*256:r*256+256,o*128:o*128+128]=cv2.resize(z,(128,256),interpolation=cv2.INTER_AREA)
    Z=np.zeros((1536,1792,4),np.uint8);Z[:1024]=P;Z[1024:,:896,:3]=Q;Z[1024:,:,3]=255;Image.fromarray(cv2.cvtColor(Z,cv2.COLOR_BGRA2RGBA)).save(d,quality=64,alpha_quality=66,method=5)
    D.setdefault(out,{})[c]=[len(fs),round(qx(X0),4),round(qy(Y1),4),round(qx(X1),4),round(qy(Y0),4),int(rot),CY.get(n,10) if c in('walk','run','fly') else len(fs)]
json.dump(D,open(jf,'w'));open(O+'../anims.js','w').write("/* strips of frames: figure, clip, [frames, left, bottom, right, top, turned, frames in the walking loop] */\nconst ANIM="+json.dumps(D,separators=(',',':'))+";\n")
os.makedirs(B+'app/pl',exist_ok=True);pls=[]
for f in sorted(glob.glob(B+'pl/*_d.png')):
    n=os.path.basename(f)[:-6]
    if n.startswith('t_'):continue
    pls.append(n);d=f'{B}app/pl/{n}.webp'
    if not new(f,d):continue
    c=cv2.imread(B+f'pl/{n}.png',-1);l=cv2.imread(B+f'pl/{n}_n.png',-1);z=cv2.imread(f,-1);a=c[...,3];Z=np.zeros((1244+933,1728,4),np.uint8);Z[1244:,:,3]=255;Z[:1244]=np.dstack([bleed(c[...,:3],a),a]);Z[1244:,:1296,:3]=cv2.resize(bleed(l[...,:3],l[...,3]),(1296,933),interpolation=cv2.INTER_AREA)
    al=z[...,3];q=bleed(np.repeat(z[...,2:3],3,2),(al>200).astype(np.uint8)*255);Z[1244:1244+311,1296:,:3]=cv2.resize(q,(432,311),interpolation=cv2.INTER_AREA);Image.fromarray(cv2.cvtColor(Z,cv2.COLOR_BGRA2RGBA)).save(d,quality=78,alpha_quality=70,method=5)
for f in glob.glob(B+'pl/sky_*.png'):
    d=B+'app/pl/'+os.path.basename(f).replace('.png','.webp')
    if new(f,d):Image.fromarray(cv2.cvtColor(cv2.GaussianBlur(cv2.imread(f),(0,0),.6),cv2.COLOR_BGR2RGB)).save(d,quality=88,method=5)
s=lambda g:sum(os.path.getsize(x) for x in glob.glob(B+'app/'+g))/1e6
print('stills+strips %.1f MB, places %.1f MB (%d)'%(s('art/*'),s('pl/*'),len(pls)),'missing',len(miss),miss[:60])
