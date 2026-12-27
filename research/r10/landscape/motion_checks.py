"""Pure data gate supplementing R9 actual image and FFmpeg verification."""
import re
from rock_support_checks import verify_support
def verify_native_motion(r,decode):
    n=len(r['frames'])
    if n<2 or r['fps']<=0:raise ValueError('missing sampled native motion')
    if decode.get('status')!='PASS_DECODE' or decode.get('rendered_frames')!=n or decode.get('decoded_frames')!=n or decode.get('fps')!=r['fps'] or decode.get('audio_streams')!=0:raise ValueError('native decode mismatch')
    if abs(decode.get('duration_seconds',0)-n/r['fps'])>1e-8:raise ValueError('wrong duration')
    for key in ('water_surface_sha256','foam_field_sha256','png_sha256'):
        hashes=[v.get(key) for v in r['frames']]
        if len(set(hashes))!=n or any(not isinstance(x,str) or not re.fullmatch('[a-f0-9]{64}',x) for x in hashes):raise ValueError('absent/duplicate '+key)
    if len({tuple(v['camera']) for v in r['frames']})!=n:raise ValueError('duplicate optical camera poses')
    support=verify_support(r)
    if not support['post_transform_recomputed']:raise ValueError('rock transforms not recomputed')
    return {'status':'PASS_R10_NATIVE_FOAM_AND_GEOMETRY','frames':n,'fps':r['fps'],'unique_foam_fields':n,'unique_water_geometry':n,'unique_camera_poses':n,'sampled_support':support,'scope':'Technical native sampled render, no fluid dynamical or artistic quality proof.'}
