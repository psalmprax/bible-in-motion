"""Generate reproducible analytical field checks for R10, separate from visual judgments."""
import argparse,hashlib,json,math
from pathlib import Path
from terrain_field import *
p=argparse.ArgumentParser();p.add_argument('--out',type=Path,required=True);a=p.parse_args()
edge=[];center_depth=[];deltas=[];foam_deltas=[];fields=[]
for j in range(1501):
 y=-11+39*j/1500;c=center(y)
 center_depth.append(water_level(y,c)-bank(c,y))
 for side in (-1,1):
  x=c+side*(width(y)+.65);edge.append(bank(x,y)-water_level(y,x))
for j in range(61):
 y=-3+j*22/60;c=center(y)
 for k in range(-24,25):
  x=c+k*.12;v=cover_field(x,y);fields.append(v);deltas.append(max(abs(m-n) for m,n in zip(v,cover_field(x+.001,y))));foam_deltas.append(abs(foam_field(x,y,.8)-foam_field(x,y,0.)))
f={'status':'ANALYTICAL_SAMPLED_CHECKS','terrain_source_sha256':hashlib.sha256((Path(__file__).parent/'terrain_field.py').read_bytes()).hexdigest(),'lateral_edges_sampled':len(edge),'minimum_edge_ground_above_water_m':min(edge),'largest_declared_wave_m':.021+.008+.0075,'minimum_sampled_center_depth_m':min(center_depth),'continuous_material_samples':len(fields),'max_change_over_1mm':max(deltas),'foam_changes_above_point01_percent':100*sum(v>.01 for v in foam_deltas)/len(foam_deltas),'limitations':'Samples world-metre analytic field, no fluid simulation, actual render still required. No artistic score.'}
assert min(edge)>f['largest_declared_wave_m']+.025 and max(deltas)<.015
a.out.write_text(json.dumps(f,indent=2)+'\n');print(f)
