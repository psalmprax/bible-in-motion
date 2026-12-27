import sys,pathlib,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(pathlib.Path(__file__).parent));from cloth_transfer import interior_votes
verts=[(x,y,z) for x in (-1,1) for y in (-1,1) for z in (-1,1)];faces=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];tree=BVHTree.FromPolygons([Vector(x) for x in verts],faces);tests=[((0,0,0),True),((.99,0,0),True),((1.01,0,0),False),((3,.1,-.2),False),((.2,.3,-1.05),False),((-.95,.95,.95),True)]
rows=[]
for point,expected in tests:
 votes=interior_votes(point,tree);assert votes==[expected]*3;rows.append({'point':point,'inside_expected':expected,'votes':votes})
print(json.dumps({'status':'PASS','rows':rows},indent=2));p=pathlib.Path(sys.argv[sys.argv.index('--')+1]);p.write_text(json.dumps({'status':'PASS','rows':rows},indent=2)+'\n')
