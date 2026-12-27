import sys
from PIL import Image
n=sys.argv[2:];c=8;o=Image.new('RGB',(c*250,-(-len(n)//c)*250),(110,125,110))
for i,k in enumerate(n):
    im=Image.open(f'site/art/{k}.webp').convert('RGBA').crop((0,0,512,512)).resize((250,250));o.paste(im,(i%c*250,i//c*250),im)
o.save(sys.argv[1])
