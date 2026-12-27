import cv2,glob,os,numpy as np,sys
sys.argv=['x'];src=open('/home/claude/rv/pack.py').read();ns={};exec(src[:src.index("def windows")],ns)
from PIL import Image
for f in glob.glob('/home/claude/rv/pl/t_*_d.png'):
    n=os.path.basename(f)[2:-6];d=f'/home/claude/rv/app/pl/{n}.webp'
    if os.path.exists(f'/home/claude/rv/pl/{n}_d.png'):continue
    c=cv2.imread(f[:-6]+'.png',-1)
    if c.shape[0]!=346:continue
    l=cv2.imread(f[:-6]+'_n.png',-1);z=cv2.imread(f,-1);u=lambda x,i=cv2.INTER_CUBIC:cv2.resize(x,(960,692),interpolation=i)
    Image.fromarray(cv2.cvtColor(np.dstack([u(ns['bleed'](c[...,:3],c[...,3])),u(c[...,3])]),cv2.COLOR_BGRA2RGBA)).save(d,quality=80);Image.fromarray(cv2.cvtColor(u(l[...,:3]),cv2.COLOR_BGR2RGB)).save(d.replace('.webp','_l.webp'),quality=80);q=z[...,2]*(z[...,3]>127);Image.fromarray(q).save(d.replace('.webp','_d.webp'),quality=70);print(n)
