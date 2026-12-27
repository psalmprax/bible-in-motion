"""Deterministic shot work orders with explicit quality gates. No automatic artistic promotion."""
import argparse, csv, json, collections, re
from pathlib import Path
BASE_GATES=['source_and_asset_rights_verified','scripture_specific_storyboard_approved','camera_composition_and_identity_continuity_reviewed','lighting_and_materials_reviewed','motion_and_temporal_artifacts_reviewed','decoded_video_and_device_playback_verified','independent_artistic_review_approved']
SPECIAL={
 'full-body/group':['ground_contact_and_weight_transfer','cloth_and_hair_dynamics','scene_geometry_and_actor_occlusion'],
 'close-dialogue':['face_skin_eyes_and_teeth','eyeline_expression_and_blink','speech_timing_or_intentional_silence'],
 'generic-speech':['specific_identity_and_gesture','face_skin_eyes_and_teeth','eyeline_expression_and_blink','speech_timing_or_intentional_silence'],
 'narrative-action':['story_specific_blocking','ground_contact_and_weight_transfer','action_anticipation_reaction'],
 'ocean':['water_surface_and_body_contact','waves_and_foam_continuity'],
 'ocean-character':['water_surface_and_body_contact','waves_and_foam_continuity','character_weight_and_motion'],
 'fire-acting':['fire_light_interaction','volumetric_fire_and_smoke','scene_specific_actor_reaction'],
 'fluid-crowd':['water_surface_and_body_contact','coordinated_crowd_blocking'],
 'destruction-crowd':['rubble_dynamics_and_contact','coordinated_crowd_blocking'],
 'animal-acting':['animal_anatomy_and_gait','character_animal_interaction'],
 'underwater':['buoyancy_and_underwater_motion','water_volume_and_light'],
 'character-action':['story_specific_blocking','ground_contact_and_weight_transfer','action_anticipation_reaction'],
 'character-intimate':['face_skin_eyes_and_teeth','eyeline_expression_and_blink','respectful_narrative_blocking']}

def generate(root):
 m=json.loads((root/'real-view/moments.json').read_text()); review={r['scene']:r for r in csv.DictReader((root/'research/r4/scene-review.csv').read_text().splitlines())};shots={f'{s[0]}-{s[1]}-{s[2]}':s for s in m['shots']};out=[];work=collections.defaultdict(list)
 assert len(shots)==544 and len(review)==557;assert set(review)-set(shots)==set(m)-{'books','plates','hd','shots','groundSupport'}
 for id,r in review.items():
  row=shots.get(id);cat=r['category'];assert cat in SPECIAL,cat;actor=row[4] if row else None;location=row[3] if row else None
  assert not row or actor in m['hd'] and location in m['plates'];dep=([f'actor:{actor}',f'location:{location}'] if row else [f'bespoke:{id}']);
  for v in dep:work[v].append(id)
  gates=BASE_GATES+SPECIAL[cat]
  out.append({'id':id,'reference':r['reference'],'story_excerpt':row[8] if row else None,'priority':r['priority'],'category':cat,'baseline':{'route':'composite' if row else 'bespoke','actor':actor,'location':location},'shared_dependencies':dep,'required_gates':gates,'gate_evidence':{g:None for g in gates},'candidate_status':'research_only' if id=='gen-1-26' else 'not_rendered','ground_support_experiment':actor in m.get('groundSupport',{}),'production_route':'existing'})
 return {'schema_version':1,'policy':'Keep verified existing scene by default; each replacement needs exact-scene render, distinct narrative blocking, rights and independent visual approval. Reusable assets never imply scene-level approval.','counts':{'scenes':len(out),'shared_asset_families':len(work),'priorities':dict(collections.Counter(x['priority'] for x in out)),'ground_support_candidate_scenes':sum(x['ground_support_experiment'] for x in out),'approved_replacements':0},'dependency_index':dict(sorted(work.items())),'scenes':out}
def affected_scenes(plan, changed_assets):
    """Reopen all exact dependents, with deduplicated reasons; never auto-admit."""
    index=plan['dependency_index'];unknown=set(changed_assets)-set(index)
    if unknown:raise ValueError('unknown assets: '+', '.join(sorted(unknown)))
    affected={}
    for asset in sorted(set(changed_assets)):
        for scene in index[asset]:affected.setdefault(scene,[]).append(asset)
    by_id={s['id']:s for s in plan['scenes']}
    return [{'id':id,'reference':by_id[id]['reference'],'priority':by_id[id]['priority'],'reasons':affected[id],'action':'rerender_and_recheck','production_route':'existing'} for id in sorted(affected,key=lambda id:(by_id[id]['priority'],id))]

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True);p.add_argument('--changed-asset',action='append',default=[]);a=p.parse_args();d=generate(a.root);result=affected_scenes(d,a.changed_asset) if a.changed_asset else d;a.out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n');print({'affected_scenes':len(result)} if a.changed_asset else d['counts'])
