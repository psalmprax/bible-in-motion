"""Research-only, exact scene and media evidence contracts. Never modifies production."""
from __future__ import annotations
import argparse, csv, hashlib, json, re, subprocess
from collections import Counter
from decimal import Decimal
from pathlib import Path, PurePosixPath
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'r6'))
from production_plan import BASE_GATES, SPECIAL

STUDIES={
 'eden-v6-still':{'title':'Eden river — composition V6','reference':'Genesis 2:10','existing_scene_id':None,'kind':'image','path':'research/r9/landscape/candidate-v6/denoised.png','resolution':[640,360],'receipt':'research/r9/landscape/candidate-v6/review.json','hash_key':'image_sha256','note':'Establishing environment study, separate render from V7 motion. No matching existing scene.'},
 'eden-v7-motion':{'title':'Eden river — motion V7','reference':'Genesis 2:10','existing_scene_id':None,'kind':'video','path':'research/r9/landscape/motion-v7/Eden-R9-motion.mp4','resolution':[480,270],'receipt':'research/r9/landscape/motion-v7/motion-receipt.json','hash_key':'sha256','fps':8,'duration_seconds':1.5,'frames':12,'audio_stream_count':0,'related_still_id':'eden-v6-still','note':'Silent actual rendered water and camera motion; not a production replacement.'},
 'noah-r9-still':{'title':'Noah — native action portrait','reference':'Genesis 7:18 context','existing_scene_id':'noah','kind':'image','path':'research/r9/noah/Noah-R9-action-credited.jpg','resolution':None,'receipt':'research/r9/noah/action-receipt.json','hash_key':None,'note':'Licensed Einar Rig (CC-BY) Blender Foundation | studio.blender.org. Credited portrait, distinct from motion study and exact original ark scene. Prior render receipt documents the uncredited source PNG, not this derivative JPEG.'},
 'noah-r9-motion':{'title':'Noah — facial action study','reference':'Genesis 7:18 context','existing_scene_id':'noah','kind':'video','path':'research/r9/noah/Noah-R9-motion-credited.mp4','resolution':[540,780],'receipt':'research/r9/noah/motion-receipt.json','hash_key':'credited_video_sha256','fps':12,'duration_seconds':1.0,'frames':12,'audio_stream_count':0,'related_still_id':'noah-r9-still','note':'Licensed Einar Rig (CC-BY) Blender Foundation | studio.blender.org. Silent credited upscale of native 270×360 frames; not exact original ark scene.'}}
STUDIES.update({
 'eden-r10-still':{'title':'Eden river — R10 cascade study','reference':'Genesis 2:10','existing_scene_id':None,'kind':'image','path':'research/r10/landscape/candidate-v1/denoised.png','resolution':[640,360],'receipt':'research/r10/landscape/candidate-v1/review.json','hash_key':'image_sha256','note':'Actual R10 native layered wet-shore and water geometry; independent artistic approval not established.'},
 'noah-r10-still':{'title':'Noah — R10 storm vigil','reference':'Genesis 7:18 context','existing_scene_id':'noah','kind':'image','path':'research/r10/noah/Noah-R10-storm-vigil-credited.jpg','resolution':None,'receipt':'research/r10/noah/credited-hero-receipt.json','hash_key':'credited_sha256','note':'Einar Rig (CC-BY) Blender Foundation | studio.blender.org. A credited R10 native character still, not original ark footage.'}
})

STUDIES['noah-r10-motion']={'title':'Noah — R10 native head and gaze action','reference':'Genesis 7:18 context','existing_scene_id':'noah','kind':'video','path':'research/r10/noah/Noah-R10-native-motion-credited.mp4','resolution':[640,896],'receipt':'research/r10/noah/r10-motion-receipt.json','hash_key':'credited_video_sha256','fps':10,'duration_seconds':1.0,'frames':10,'audio_stream_count':0,'related_still_id':'noah-r10-still','note':'Einar Rig (CC-BY) Blender Foundation | studio.blender.org. Actual 320×416 native FK/gaze frames, credited display upscale, all local post-pose evaluated hood clearance gates passed; not a full scene.'}

STUDIES.update({
 'eden-r10-cascade-still':{'title':'Eden — R10 grounded cascade','reference':'Genesis 2:10','existing_scene_id':None,'kind':'image','path':'research/r10/landscape/candidate-v3/denoised.png','resolution':[640,360],'receipt':'research/r10/landscape/candidate-v3/review.json','hash_key':'image_sha256','note':'Grounded waterfall rock study, 229 sampled stones; not independent artistic approval.'},
 'eden-r10-cascade-motion':{'title':'Eden — R10 native cascade motion','reference':'Genesis 2:10','existing_scene_id':None,'kind':'video','path':'research/r10/landscape/cascade-motion/Eden-R10-cascade-motion.mp4','resolution':[480,270],'receipt':'research/r10/landscape/cascade-motion/motion-receipt.json','hash_key':'sha256','fps':8,'duration_seconds':1.0,'frames':8,'audio_stream_count':0,'related_still_id':'eden-r10-cascade-still','note':'Actual distinct water geometry, camera and advected foam fields, re-evaluated sampled rock support; silent test, not fluid simulation.'}
})

WEIGHTS={'story':20,'materials':18,'modeling':18,'motion':20,'continuity':14,'delivery':10}
HEX=re.compile(r'^[a-f0-9]{64}$')
def sha_bytes(b):return hashlib.sha256(b).hexdigest()
def sha_file(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
    return h.hexdigest()
def canonical_digest(value):
    return sha_bytes(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
def safe_file(root,rel):
    if not isinstance(rel,str) or not re.fullmatch(r'(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_.-]+',rel):
        raise ValueError('invalid relative path')
    path=PurePosixPath(rel)
    if path.is_absolute() or any(p in {'.','..'} for p in rel.split('/')):raise ValueError('path escape')
    root=root.resolve();f=root.joinpath(*path.parts).resolve(strict=True)
    if not f.is_file() or not f.is_relative_to(root):raise ValueError('asset escaped root or missing')
    return f
def read_json(p):return json.loads(p.read_text(),parse_constant=lambda k:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
def probe_video(path):
    """Bounded actual local decode. No metadata-only promotion. Keep inputs local and small."""
    if path.stat().st_size>32*1024*1024:raise ValueError('review media exceeds bounded preview size')
    with path.open('rb') as f:
        header=f.read(12)
    if len(header)<12 or header[4:8]!=b'ftyp':raise ValueError('not an MP4 file header')
    args=['ffprobe','-v','error','-protocol_whitelist','file','-f','mov','-show_entries','stream=codec_type,width,height,r_frame_rate,nb_frames,duration:format=duration','-of','json',str(path)]
    try:
        p=subprocess.run(args,capture_output=True,check=True,timeout=10)
        data=json.loads(p.stdout)
        video=[s for s in data['streams'] if s['codec_type']=='video']
        audio=[s for s in data['streams'] if s['codec_type']=='audio']
        if len(video)!=1 or len(audio)>1:raise ValueError('unsupported stream layout')
        v=video[0];w,h=int(v['width']),int(v['height']);n,d=map(int,v['r_frame_rate'].split('/'));fps=n/d
        duration=float(data['format']['duration'])
        if not (0<w<=1920 and 0<h<=1920 and 0<fps<=60 and 0<duration<=60):raise ValueError('unsupported bounded video dimensions/timing')
        # Count actually decoded frames with one decoder thread and no audio output.
        cmd=['ffmpeg','-hide_banner','-v','error','-xerror','-threads','1','-protocol_whitelist','file','-f','mov','-i',str(path),'-map','0:v:0','-an','-sn','-dn','-threads','1','-f','null','-','-progress','pipe:1','-nostats']
        d=subprocess.run(cmd,capture_output=True,check=True,timeout=30)
        frame_lines=[int(line.split('=',1)[1]) for line in d.stdout.decode().splitlines() if line.startswith('frame=')]
        frame_count=frame_lines[-1] if frame_lines else 0
        if not frame_count or frame_count>3600:raise ValueError('invalid decoded frame count')
        return {'resolution':[w,h],'duration_seconds':duration,'fps':fps,'decoded_frames':frame_count,'audio_stream_count':len(audio)}
    except (OSError,subprocess.SubprocessError,KeyError,IndexError,TypeError,ZeroDivisionError) as e:
        raise ValueError('bounded video decode failed') from e

def build_catalog(root):
    root=root.resolve();mp=root/'real-view/moments.json';rp=root/'research/r4/scene-review.csv'
    m=read_json(mp)
    reviews=list(csv.DictReader(rp.read_text().splitlines()));review={r['scene']:r for r in reviews}
    if len(reviews)!=557 or len(review)!=557:raise ValueError('scene review count or duplicate ID')
    shots={}
    for s in m['shots']:
        if len(s)!=10:raise ValueError('invalid composite metadata')
        key=f'{s[0]}-{s[1]}-{s[2]}'
        if key in shots or s[0] not in m['books'] or s[3] not in m['plates'] or s[4] not in m['hd']:
            raise ValueError(f'unknown or duplicate shot: {key}')
        shots[key]=s
    bespoke=set(m)-{'books','plates','hd','shots','groundSupport'}
    if len(shots)!=544 or len(bespoke)!=13 or set(shots)&bespoke or set(review)!=set(shots)|bespoke:
        raise ValueError('scene ID mismatch')
    rows=[]
    for ident,r in sorted(review.items()):
        cat=r['category']
        if cat not in SPECIAL:raise ValueError(f'unknown category: {cat}')
        if ident in shots:
            s=shots[ident];actor,location=s[4],s[3]
            reference=f"{m['books'][s[0]]} {s[1]}:{s[2]}"
            if r['reference']!=reference or r['actor']!=actor or r['location']!=location:
                raise ValueError(f'review drift: {ident}')
            baseline_metadata={'route':'composite','shot':s,'actor_metadata':m['hd'][actor], 'location_metadata':m['plates'][location],
                'ground_support':m.get('groundSupport',{}).get(actor)}
        else:
            baseline_metadata={'route':'bespoke','scene':m[ident]};reference=r['reference']
        required=BASE_GATES+SPECIAL[cat]
        metadata={'scene_id':ident,'reference':reference,'category':cat,'baseline':baseline_metadata,'required_gates':required}
        rows.append({'scene_id':ident,'reference':reference,'category':cat,'route':baseline_metadata['route'],'metadata_sha256':canonical_digest(metadata),'required_gates':required,'production_route':'existing'})
    return {'version':1,'policy':'Research only. Metadata fingerprint binds each exact scene and its referenced baseline metadata; it is not a render hash or human approval.',
      'source_sha256':{'moments.json':sha_file(mp),'scene-review.csv':sha_file(rp)},
      'counts':dict(sorted(Counter(r['route'] for r in rows).items())),'scenes':rows}
def build_studies(root,catalog=None):
    catalog=catalog or build_catalog(root);index={r['scene_id']:r for r in catalog['scenes']}
    rows=[]
    for ident,s in STUDIES.items():
        f=safe_file(root,s['path']);receipt=safe_file(root,s['receipt']);record=read_json(receipt)
        digest=sha_file(f)
        if s['hash_key'] and record.get(s['hash_key'])!=digest:raise ValueError(f'receipt media digest mismatch: {ident}')
        res=s['resolution']
        if s['kind']=='image':
            from PIL import Image
            with Image.open(f) as im:actual=list(im.size);im.verify()
            if res and res!=actual:raise ValueError(f'image dimension mismatch: {ident}')
            res=actual
        else:
            if ident in ('eden-v7-motion','eden-r10-cascade-motion'):
                valid=(record['status']=='PASS_DECODE' and record['resolution']==res and record['rendered_frames']==record['decoded_frames']==s['frames'] and record['fps']==s['fps'] and record['duration_seconds']==s['duration_seconds'] and record['audio_streams']==0)
            elif ident=='noah-r10-motion':
                valid=(record['credited_delivery_size']==res and record['frame_count']==s['frames'] and record['fps']==s['fps'] and record['duration_seconds']==s['duration_seconds'] and record['audio_stream_count']==0 and record['status']=='PASS_ACTUAL_NATIVE_RENDER_FK_GAZE_HEAD_GEOMETRY_PER_FRAME_LOCAL_HOOD_CLEARANCE_VIDEO_DECODE' and record['distinct_raw_frames']==record['distinct_denoised_frames']==s['frames'] and record['min_evaluated_thick_subdiv_hood_clearance_mm']>=1.5)
            else:
                valid=(record['credited_delivery_size']==res and record['frame_count']==s['frames'] and record['fps']==s['fps'] and record['duration_seconds']==s['duration_seconds'] and record['audio_stream_count']==0 and record['status']=='PASS_ACTUAL_RENDER_MOTION_FACE_GEOMETRY_AND_VIDEO_DECODE')
            if not valid:raise ValueError(f'receipt metadata mismatch: {ident}')
            decoded=probe_video(f)
            if decoded!={'resolution':res,'duration_seconds':s['duration_seconds'],'fps':s['fps'],'decoded_frames':s['frames'],'audio_stream_count':s['audio_stream_count']}:
                raise ValueError(f'actual media decode disagrees with receipt: {ident}')
        row={k:v for k,v in s.items() if k not in ('hash_key','receipt')}
        row.update(study_id=ident,resolution=res,sha256=digest,bytes=f.stat().st_size,receipt_media_hash_verified=bool(s['hash_key']),receipt={'path':s['receipt'],'sha256':sha_file(receipt)},scene_metadata_sha256=index[s['existing_scene_id']]['metadata_sha256'] if s['existing_scene_id'] else None,status='RESEARCH_NOT_APPROVED',exact_scene_render=False)
        rows.append(row)
    by_study={r['study_id']:r for r in rows}
    for r in rows:
        if r['kind']=='video':
            rel=by_study.get(r.get('related_still_id'))
            if not rel or rel['kind']!='image' or rel['existing_scene_id']!=r['existing_scene_id'] or rel['reference']!=r['reference']:
                raise ValueError(f'independent exact related still missing: {r["study_id"]}')
    return {'version':1,'status':'RESEARCH_NOT_APPROVED','records':rows}
def inspect_review(catalog,review,root):
    """Check completeness, not reviewer identity authenticity or approval. Always existing route."""
    errors=[];index={r['scene_id']:r for r in catalog['scenes']}
    if not isinstance(review,dict):return {'status':'REVIEW_INCOMPLETE','errors':['review_schema'],'production_route':'existing'}
    scene=index.get(review.get('scene_id')) if isinstance(review.get('scene_id'),str) else None
    if not scene:errors.append('unknown_scene')
    elif scene['metadata_sha256']!=review.get('scene_metadata_sha256'):errors.append('scene_metadata_changed')
    media=review.get('media')
    if not isinstance(media,dict):errors.append('missing_media');media={}
    digest=media.get('sha256');media_path=media.get('path'); decoded=None
    try:
        if not isinstance(digest,str) or not HEX.fullmatch(digest) or not media_path.lower().endswith('.mp4') or sha_file(safe_file(root,media_path))!=digest:
            raise ValueError('invalid full-shot MP4')
    except (OSError,ValueError,TypeError,AttributeError):errors.append('media_hash_or_format')
    else:
        try:
            decoded=probe_video(safe_file(root,media_path))
            if media.get('decoded')!=decoded:errors.append('media_metadata_mismatch')
        except ValueError:errors.append('actual_video_decode_failed')
    if review.get('exact_scene_render') is not True:errors.append('not_exact_scene')
    if not isinstance(review.get('reviewer'),str) or not review['reviewer'].strip():errors.append('reviewer_missing')
    if review.get('reviewer_approval_attested') is not True:errors.append('reviewer_approval_missing')
    evidence=review.get('gate_evidence')
    if not isinstance(evidence,dict):evidence={}
    if scene:
        if set(evidence)!=set(scene['required_gates']):errors.append('required_gate_set_mismatch')
        for gate in scene['required_gates']:
            e=evidence.get(gate)
            try:
                if not isinstance(e,dict) or e.get('scene_id')!=scene['scene_id'] or e.get('scene_metadata_sha256')!=scene['metadata_sha256'] or e.get('media_sha256')!=digest or e.get('status')!='ATTESTED_PASS' or not isinstance(e.get('note'),str) or not e['note'].strip() or not HEX.fullmatch(e.get('sha256','')) or sha_file(safe_file(root,e['path']))!=e['sha256']:
                    raise ValueError('stale or incomplete evidence')
            except (OSError,ValueError,TypeError,KeyError):errors.append('gate:'+gate)
    scores=review.get('scores');weighted=None
    try:
        if not isinstance(scores,dict) or set(scores)!=set(WEIGHTS):raise ValueError('score dimensions')
        parsed={}
        for key,v in scores.items():
            if isinstance(v,bool) or not isinstance(v,(int,float,str)) or not re.fullmatch(r'(?:[0-9]|10)(?:\.\d{1,2})?',str(v)):raise ValueError('invalid score')
            d=Decimal(str(v))
            if not 0<=d<=10:raise ValueError('invalid score')
            parsed[key]=d
        weighted=sum(parsed[k]*WEIGHTS[k] for k in WEIGHTS)/100
        if any(v<9 for v in parsed.values()):errors.append('dimension_below_9')
        if weighted<Decimal('9.5'):errors.append('weighted_below_9_5')
    except (ValueError,ArithmeticError):errors.append('invalid_scores')
    return {'status':'REVIEW_PACKAGE_COMPLETE_AUTHENTICATION_REQUIRED' if not errors else 'REVIEW_INCOMPLETE',
            'weighted_score_attested':str(weighted) if weighted is not None else None,'errors':errors,
            'reviewer_authentication_verified':False,'production_route':'existing'}

def main():
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--output',type=Path,required=True);p.add_argument('--review',type=Path,help='optional candidate evidence JSON; never approves or changes any scene');a=p.parse_args()
    c=build_catalog(a.root);s=build_studies(a.root,c);a.output.mkdir(parents=True,exist_ok=True)
    (a.output/'scene-catalog.json').write_text(json.dumps(c,indent=2,ensure_ascii=False)+'\n')
    (a.output/'study-manifest.json').write_text(json.dumps(s,indent=2,ensure_ascii=False)+'\n')
    if a.review:
        result=inspect_review(c,read_json(a.review),a.root)
        (a.output/'review-readiness.json').write_text(json.dumps(result,indent=2)+'\n')
        print(json.dumps(result))
    else:print(json.dumps({'scenes':len(c['scenes']),'counts':c['counts'],'research_studies':len(s['records']),'exact_shot_admitted':0,'production_route':'existing'}))
if __name__=='__main__':main()
