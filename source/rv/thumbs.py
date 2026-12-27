"""thumbs.py: one picture per acted story, taken from the real engine -> app/art/shelf.webp (6 across)"""
import subprocess
from PIL import Image
R='gen.2:23 gen.4:8 gen.22:7 gen.37:3 gen.45:14 exo.5:1 exo.7:10#1 rut.1:16 rut.2:8 1ki.18:36 est.5:2 est.7:2 dan.5:23 1sa.17:9 gen.8:20 luk.2:7 luk.10:34 jhn.20:12 jon.4:6 gen.7:11 gen.28:12 mrk.4:39 dan.6:22 mat.14:31#1 luk.19:5 luk.15:20#1 mat.26:26 luk.22:20 act.2:4 act.2:14'.split()
T=[]
for i in range(0,30,6):
    subprocess.run(['python3','shots.py',f'/tmp/th{i}.png','400x520',*R[i:i+6]],check=True,stdout=subprocess.DEVNULL)
    im=Image.open(f'/tmp/th{i}.png').convert('RGB');T+=[im.crop((k*400,0,k*400+400,520)) for k in range(6)]
S=Image.new('RGB',(6*240,5*180))
for i,t in enumerate(T):S.paste(t.crop((0,90,400,390)).resize((240,180),3),(i%6*240,i//6*180))
S.save('app/art/shelf.webp',quality=82,method=6)
