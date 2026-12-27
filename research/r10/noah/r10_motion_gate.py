"""Pure data admission gate for a native R10 motion evidence receipt."""
import math,re
def validate_rows(receipt,n=10,fps=10):
 rows=receipt['frames']
 if len(rows)!=n or receipt['fps']!=fps or receipt['source_scripts_executed']:raise ValueError('frame count, duration or source execution')
 if [r['frame'] for r in rows]!=list(range(n)):raise ValueError('frame order')
 if len({r['head_eval_sha256'] for r in rows})!=n or any(not re.fullmatch('[a-f0-9]{64}',r['head_eval_sha256']) for r in rows):raise ValueError('head geometry evidence absent or duplicated')
 if len({r['yaw_degrees'] for r in rows})!=n or len({tuple(r['eye_target_translation_m']) for r in rows})!=n:raise ValueError('native pose request not distinct')
 clear=[r['post_pose_min_signed_near_clearance_mm'] for r in rows];sub=[r['evaluated_thick_subdiv_hood_min_signed_near_clearance_mm'] for r in rows]
 if not all(math.isfinite(x) and x>=3.8 for x in clear) or not all(r['post_pose_actual_head_hood_near_vertices']>0 for r in rows):raise ValueError('base hood local clearance')
 if not all(math.isfinite(x) and x>=1.5 for x in sub) or not all(r['evaluated_thick_subdiv_hood_near_vertices']>0 and r['evaluated_thick_subdiv_hood_vertices']>=r['evaluated_thick_subdiv_hood_near_vertices'] for r in rows):raise ValueError('evaluated hood local clearance')
 prev=[r['max_previous_mm'] for r in rows];mx=max(r['max_from_first_mm'] for r in rows)
 if not math.isfinite(mx) or mx<=1 or not all(math.isfinite(x) and x>=0 for x in prev) or sum(x>.10 for x in prev)<n//2:raise ValueError('insufficient actual head displacement')
 axis={q:sum(r['previous_pupil_axis_changes_deg'][q] for r in rows) for q in 'LR'}
 if not all(math.isfinite(x) and x>.5 for x in axis.values()):raise ValueError('insufficient evaluated pupil axis change')
 return {'minimum_base_mm':min(clear),'minimum_evaluated_mm':min(sub),'maximum_mm':mx,'axis_deg':axis,'moving_frames':sum(x>.1 for x in prev)}
