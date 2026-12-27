import sys,json,math,pathlib
from mathutils import Vector
import bpy
sys.path.insert(0,str(pathlib.Path(__file__).parent));from eye_focus import capture_eye_reference,focus_eyes
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE');ref=capture_eye_reference(rig)
head=rig.pose.bones['head'];head0=head.matrix.copy();eyes={s:rig.matrix_world@rig.pose.bones['eye.'+s].matrix for s in ref};mid=(eyes['L'].translation+eyes['R'].translation)/2;rows=[]
for d in [(-.18,-1.2,.12),(.25,-1.6,.04),(0,-.8,-.08),(3,-1,0)]:
 target=mid+Vector(d);limits=focus_eyes(rig,ref,target);err={};rotation={}
 for s in ref:
  W=rig.matrix_world@rig.pose.bones['eye.'+s].matrix;direction=(W.to_3x3()@Vector((0,1,0))).normalized();desired=(target-W.translation).normalized();err[s]=math.degrees(direction.angle(desired));rotation[s]=math.degrees(direction.angle((eyes[s].to_3x3()@Vector((0,1,0))).normalized()))
 rows.append({'target_offset':d,'clamped':limits,'angular_target_error_degrees':err,'rotation_degrees':rotation});assert all(rotation[s]<24.01 for s in ref);assert all(err[s]<.05 for s in ref if not limits[s]);assert all(err[s]>1 for s in ref if limits[s]);assert max(abs(head.matrix[i][j]-head0[i][j]) for i in range(4) for j in range(4))<1e-6
report={'status':'PASS','rows':rows,'limitations':['one restored male rig','direction-only, not eyelid collision, pupil accommodation or eye rendering']};out=pathlib.Path(sys.argv[sys.argv.index('--')+1]);out.write_text(json.dumps(report,indent=2)+'\n');print(report)
