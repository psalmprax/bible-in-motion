from PIL import Image
for n,f in(('m2',['ps1','ps2','ps4','ps5','ps6','jo1','jo3']),('m3',['ge9','ge12','ge25','ge27','ge21','jo4','jo17'])):
  o=Image.new('RGB',(390*7,520))
  for i,x in enumerate(f):o.paste(Image.open(f's_{x}_390.png').crop((0,0,390,520)),(i*390,0))
  o.save(n+'.png')
