import sys
from PIL import Image
n=sys.argv[2:];a=[Image.open(f'p_{k}.png').convert('RGB') for k in n];o=Image.new('RGB',(324*6,576*-(-len(n)//6)))
for i,m in enumerate(a):o.paste(m.resize((324,576)),(i%6*324,i//6*576))
o.save(sys.argv[1])
