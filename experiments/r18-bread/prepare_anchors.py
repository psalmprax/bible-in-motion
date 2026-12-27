from PIL import Image
from pathlib import Path
p=Path(__file__).parent
im=Image.open(p/'generated-three.png');w,h=im.size
for j,i in enumerate((0,5,22)):
    im.crop((round(w*j/3),0,round(w*(j+1)/3),h)).resize((448,868)).save(p/f'anchor-{i:02}.png')
