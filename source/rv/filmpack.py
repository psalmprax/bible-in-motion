"""filmpack.py: the 13 films: a.webp = place, depth, glow; b.webp = figures, their outlines and movement. Adds the rectangles to moments.json"""
import json,os
from PIL import Image
A='/home/claude/rv/app/';J=json.load(open(A+'moments.json'))
for k,m in J.items():
    if not(isinstance(m,dict) and 'fx' in m and os.path.isdir(A+k)):continue
    I={n:Image.open(A+k+'/'+n+'.webp').convert('RGB') for n in('bg','aux','glow','mz','fig','figa','flow') if os.path.exists(A+k+'/'+n+'.webp')};at={}
    for f,L in(('a',('bg','aux','glow','mz')),('b',('fig','figa','flow'))):
        L=[n for n in L if n in I]
        if not L:continue
        y=0
        for n in L:at[n]=[f,0,y,*I[n].size];y+=I[n].height+8
        S=Image.new('RGB',(max(I[n].width for n in L),y))
        for n in L:S.paste(I[n],(0,at[n][2]))
        d=A+k+'/'+f+'.webp'
        if not os.path.exists(d):S.save(d,quality=90 if f=='a' else 86,method=6)
    m['at']=at
json.dump(J,open(A+'moments.json','w'),separators=(',',':'),ensure_ascii=False);print('films packed',sum(os.path.getsize(A+k+'/'+f+'.webp') for k in J for f in 'ab' if os.path.exists(A+str(k)+'/'+f+'.webp'))//1024,'KB')
