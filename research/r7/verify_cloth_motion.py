import sys,json,math,time,pathlib
import bpy,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0,str(pathlib.Path(__file__).parent));from cloth_motion import prepare_proxy
args=sys.argv[sys.argv.index('--')+1:];out=pathlib.Path(args[0]);frames=int(args[1]) if len(args)>1 else 36;ratio=float(args[2]) if len(args)>2 else .12;breeze=float(args[3]) if len(args)>3 else 1.;lock='plant' in args[4:];motion_scale=float(next((x.split('=',1)[1] for x in args[4:] if x.startswith('motion=')),'1'))
out.mkdir(parents=True,exist_ok=True);scene=bpy.context.scene;scene.frame_start=1;scene.frame_end=frames;scene.render.fps=24
rig=next(o for o in bpy.data.objects if o.type=='ARMATURE');body=bpy.data.objects['body'];garment=bpy.data.objects['robe'];rest=rig.pose.bones['root'].matrix.copy();root=rig.pose.bones['root'];root.rotation_mode='QUATERNION'
# Lower-body pose stays planted; animate a small weight shift of the root and actual wind as an independent disturbance.
for frame in range(1,frames+1):
    u=(frame-1)/max(1,frames-1);M=rest.copy();M.translation+=motion_scale*Vector((.030*math.sin(2*math.pi*u),.015*math.sin(2*math.pi*u),-.022*math.sin(math.pi*u)**2));root.matrix=M;root.keyframe_insert(data_path='location',frame=frame);root.keyframe_insert(data_path='rotation_quaternion',frame=frame)
scene.frame_set(1);bpy.context.view_layer.update()
if lock:
    sys.path.insert(0,str(pathlib.Path(__file__).parent.parent/'r6'));from foot_lock import plant_feet
    plant_feet(rig)
proxy,baseline,cloth,waist=prepare_proxy(garment,body,rig,ratio)
# Fabric responds to a mild wind gust, not random displacement. A plane provides flat floor support.
bpy.ops.object.effector_add(type='WIND',location=(0,-1.7,.45));wind=bpy.context.object;wind.name='R7 bounded breeze';wind.rotation_euler=Vector((.60,1,.10)).to_track_quat('Z','Y').to_euler();wind.field.flow=1;wind.field.noise=0
for frame in range(1,frames+1):
    u=(frame-1)/max(1,frames-1);wind.field.strength=breeze*(4+12*math.sin(math.pi*u)**2);wind.field.keyframe_insert(data_path='strength',frame=frame)
bpy.ops.mesh.primitive_plane_add(size=8,location=(0,0,-.004));floor=bpy.context.object;floor.name='R7 flat ground';floor.modifiers.new('Ground collision','COLLISION');floor.collision.thickness_outer=.003
# Keep floor out of the costume render; use its collision geometry only.
floor.hide_render=True
rest_v=np.array([v.co[:] for v in proxy.data.vertices]);free=np.where(rest_v[:,2]<waist-.2)[0];pinned=np.where(rest_v[:,2]>=waist-.055)[0];edges=np.array([e.vertices[:] for e in proxy.data.edges],dtype=np.int32);rest_len=np.linalg.norm(rest_v[edges[:,0]]-rest_v[edges[:,1]],axis=1);valid=rest_len>1e-5
assert len(free)>100 and len(pinned)>100

def evaluated(obj,dg):
    o=obj.evaluated_get(dg);mesh=o.to_mesh();a=np.array([tuple(o.matrix_world@v.co) for v in mesh.vertices]);faces=[tuple(p.vertices) for p in mesh.polygons];o.to_mesh_clear();return a,faces

def distances(a,bodypos,faces):
    tree=BVHTree.FromPolygons([Vector(x) for x in bodypos],faces,all_triangles=False);d=[]
    for v in a:
        q,n,i,r=tree.find_nearest(Vector(v));d.append((Vector(v)-q).dot(n) if q is not None else float('nan'))
    return np.array(d)
# Record complete positions for an independently inspectable mesh trajectory.
rows=[];baked=[];control=[];first=time.time()
for frame in range(1,frames+1):
    scene.frame_set(frame);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();a,_=evaluated(proxy,dg);b,_=evaluated(baseline,dg);B,F=evaluated(body,dg);assert a.shape==b.shape==rest_v.shape and np.isfinite(a).all();delta=np.linalg.norm(a-b,axis=1);stretch=np.linalg.norm(a[edges[:,0]]-a[edges[:,1]],axis=1)[valid]/rest_len[valid]
    da=distances(a[free],B,F);db=distances(b[free],B,F);rows.append({'frame':frame,'free_rms_m':float(np.sqrt(np.mean(delta[free]**2))),'free_max_m':float(delta[free].max()),'pinned_max_m':float(delta[pinned].max()),'edge_stretch_p95':float(np.quantile(stretch,.95)),'edge_stretch_max':float(stretch.max()),'max_edge_extension_m':float(np.max(np.maximum(0,(stretch-1)*rest_len[valid]))), 'edge_over_20pct_fraction':float(np.mean(stretch>1.2)),'candidate_deep_body_intersections':int(sum(da<-.006)),'control_deep_body_intersections':int(sum(db<-.006)),'candidate_min_z':float(a[:,2].min())});baked.append(a.astype(np.float32));control.append(b.astype(np.float32));print('FRAME',frame,rows[-1],flush=True)
np.savez_compressed(out/'cloth-trajectory.npz',candidate=np.stack(baked),control=np.stack(control),edges=edges,free=free,pinned=pinned,rest=rest_v)
report={'status':'MEASURED','source_vertices':len(garment.data.vertices),'proxy_vertices':len(proxy.data.vertices),'free_vertices':len(free),'pinned_vertices':len(pinned),'frame_count':frames,'wind_strength_scale':breeze,'planted_foot_lock':lock,'motion_scale':motion_scale,'fps':24,'runtime_s':time.time()-first,'max_free_rms_m':max(x['free_rms_m'] for x in rows),'max_pin_deviance_m':max(x['pinned_max_m'] for x in rows),'max_stretch_p95':max(x['edge_stretch_p95'] for x in rows),'max_edge_extension_m':max(x['max_edge_extension_m'] for x in rows),'max_edge_over_20pct_fraction':max(x['edge_over_20pct_fraction'] for x in rows),'control_deep_intersections_sum':sum(x['control_deep_body_intersections'] for x in rows),'candidate_deep_intersections_sum':sum(x['candidate_deep_body_intersections'] for x in rows),'min_candidate_z':min(x['candidate_min_z'] for x in rows),'rows':rows,'limitations':['signed nearest surface distance is a penetration proxy, not exhaustive collision proof','single restored male garment and authored motion','decimated proxy; high-res transfer separate','simulation is offline']}
(out/'receipt.json').write_text(json.dumps(report,indent=2)+'\n');print({k:v for k,v in report.items() if k!='rows'},flush=True)
# Save actual late-frame meshes for a true geometry comparison in an independent renderer.
for name,verts in [('candidate',baked[-2]),('baseline',control[-2])]:
    m=bpy.data.meshes.new(name);m.from_pydata(verts.tolist(),[],[list(p.vertices) for p in proxy.data.polygons]);m.update();o=bpy.data.objects.new('R7 '+name+' final sampled mesh',m);scene.collection.objects.link(o)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'cloth-study.blend'))
