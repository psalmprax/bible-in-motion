"""Conservative *engineering* gates for a selected offline cloth study.
Passing is not artistic approval or an automatic scene replacement.
"""
import argparse,json,math
from pathlib import Path

def assess(proxy,transfer):
    p=proxy;t=transfer;checks={
      'all_proxy_frames_present':p['frame_count']==len(p['rows']),
      'ray_parity_confirmation':t.get('ray_parity_enabled',False) and t.get('ambiguous_ray_votes_total',math.inf)==0,
      'all_transfer_frames_checked':t['frames']==len(t['rows'])==t.get('collision_frames',0)==p['frame_count'],
      'proxy_has_motion':.005<=p['max_free_rms_m']<=.1,
      'proxy_guides_stable':p['max_pin_deviance_m']<=.001,
      'proxy_avoid_deep_free_body_intersection':p['candidate_deep_intersections_sum']==0,
      'highres_avoid_deep_free_body_intersection':t['candidate_intersection_sum']==0,
      'upper_no_new_deep_intersections':t.get('upper_candidate_intersection_sum',math.inf)<=t.get('upper_control_intersection_sum',0),
      'highres_guides_stable':t['max_pinned_displacement_m']<=.001,
      'highres_no_deep_floor_penetration':t['min_z']>=-.003,
      'highres_relative_edge_distortion_bounded':t['max_p95_edge_stretch']<=1.05 and t['max_p99_edge_stretch']<=1.15,
      'bind_max_distance_m_under_1cm':t['max_bind_distance_m']<=.01,
      'identity_and_translation_controls':t['zero_transfer_exact'] and t['translation_test'],
    }
    return {'status':'PASS_OFFLINE_ENGINEERING_ONLY' if all(checks.values()) else 'REJECT_OR_INVESTIGATE','checks':checks,'limitations':['Thresholds chosen for this engineering study, not industry standards.','Nearest-surface signed distance is a proxy, not exhaustive mesh intersection or self-collision proof.','Shot-specific simulation, visual inspection, accessibility and performance remain required.']}
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('proxy',type=Path);p.add_argument('transfer',type=Path);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=assess(json.loads(a.proxy.read_text()),json.loads(a.transfer.read_text()));a.out.write_text(json.dumps(d,indent=2)+'\n');print(d['status'],d['checks'])
