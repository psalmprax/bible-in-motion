from PIL import Image;import sys
n=sys.argv[1:];c=4;r=-(-len(n)//c);o=Image.new('RGB',(512*c,512*r),(130,150,170))
for i,x in enumerate(n):
    try:a=Image.open(x+'.png').convert('RGBA').resize((512,512));o.paste(a,(i%c*512,i//c*512),a)
    except Exception as e:print(x,e)
o.save('p.png')
