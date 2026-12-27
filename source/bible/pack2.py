import cv2,numpy as np,json,os,sys
from PIL import Image
B='/home/claude/b3d/';M={'shepherd':'shep','elijah':'eli'}
N='tree flock shepherd animals table lamb carry elijah woman king soldiers soldier angel kneel teacher crowd family heal lying donkey camel lion horse chariot snake pair altar throne manger bush well scroll tablets wheat vine tent house cave temple city crosses tomb ship boat ark fish man dove calf goliath statue ladder basket tower covenant oxen lampstand bones harp pots loaves coins frogs pigs scales crown anchor potter stones net eagle deer wolf dragon horn sword jesus moses pharaoh priest paul peter joseph prophet abraham joshua david solomon babking persian herod mary queen ruth egypt babylon nineveh rome jerusalem ruins dav1 dav2 dav3 dav4 gol1 gol2 israel tombdoor rollstone kneelm kneelr'.split()
SPH={'tree','bush'};LEAF={'wheat','vine'};WOOL={'flock','lamb'};GLOW={'egypt','babylon','nineveh','rome','jerusalem','house','tent','city','temple','tomb'}
def paint(c):
    m=(c[...,3]>0).astype(np.uint8);rgb=cv2.inpaint(c[...,:3].copy(),1-m,5,cv2.INPAINT_TELEA);k=cv2.edgePreservingFilter(rgb,flags=1,sigma_s=5,sigma_r=.16);return cv2.addWeighted(k,1.5,cv2.GaussianBlur(k,(0,0),1.6),-.5,0)
D={};miss=[];tot=0
for n in N:
    f=B+M.get(n,n)
    if not os.path.exists(f+'.png') or (n!='pair' and not os.path.exists(f+'_n.png')):miss.append(n);continue
    c=cv2.imread(f+'.png',-1);al=c[...,3:].astype(np.float32)/255
    if n=='pair':
        h=cv2.GaussianBlur(al[...,0],(0,0),14);gx=cv2.Sobel(h,cv2.CV_32F,1,0)*9;gy=cv2.Sobel(h,cv2.CV_32F,0,1)*9;v=np.stack([np.full_like(gx,.7),gy,-gx],-1);v/=np.linalg.norm(v,axis=2,keepdims=True);d=(v*.5+.5)*255
    else:d=cv2.imread(f+'_n.png',-1)[...,:3].astype(np.float32)
    ys,xs=np.where(c[...,3]>12);x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=x1-x0,y1-y0;k=min(500/w,500/h)
    p=cv2.inpaint(c[...,:3].copy(),(c[...,3]==0).astype(np.uint8),5,cv2.INPAINT_TELEA) if n in SPH|LEAF else paint(c)
    if n in GLOW:b,g,r=[c[...,q].astype(int) for q in range(3)];p[(r>248)&(g>200)&(b<222)&(r-b>40)]=(112,206,255)
    s=7 if n in SPH else 3 if n in LEAF else 1.6 if n in WOOL else .8;nn=cv2.GaussianBlur(d*al,(0,0),s)/np.maximum(cv2.GaussianBlur(al[...,0],(0,0),s)[...,None],.02)
    if n in SPH:
        q=.36 if n=='tree' else .5;yy,xx=np.mgrid[0:512,0:512];u=(xx-(x0+x1)/2)/(w*.52);v=(y0+h*q-yy)/(h*(.42 if n=='tree' else .55));z=np.sqrt(np.clip(1-u*u-v*v,.05,1));sp=np.stack([z,v,u],-1);sp/=np.linalg.norm(sp,axis=2,keepdims=True);nn=np.where((yy<y0+h*(.72 if n=='tree' else 1.1))[...,None],nn*.45+(sp*.5+.5)*255*.55,nn)
    W,H=round(w*k),round(h*k);R=lambda z:cv2.resize(z[y0:y1,x0:x1],(W,H),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);X=(512-W)//2;Y=507-H
    O=np.zeros((512,1024,4),np.uint8);O[Y:Y+H,X:X+W,:3]=np.clip(R(p),0,255);O[Y:Y+H,X:X+W,3]=R(c[...,3]);O[:,512:,3]=255;O[:,512:,:3]=(255,128,128);nz=np.zeros((512,512,3),np.float32);nz[:]=(255,128,128);nz[Y:Y+H,X:X+W]=np.clip(R(nn),1,255);O[:,512:,:3]=nz
    Image.fromarray(cv2.cvtColor(O,cv2.COLOR_BGRA2RGBA)).save(f'site/art/{n}.webp',quality=74,alpha_quality=80,method=6);tot+=os.path.getsize(f'site/art/{n}.webp');D[n]=round(W/512,3)
print('packed',len(D),tot//1024,'KB','missing',miss);json.dump(D,open('dims.json','w'))
