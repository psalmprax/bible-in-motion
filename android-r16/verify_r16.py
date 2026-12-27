"""Verify every packaged asset, complete scene catalogue, and all prior text assets."""
from pathlib import Path
import zipfile,hashlib,json,sys,subprocess,re
apk,staged,source=map(Path,sys.argv[1:4])
previous=Path(sys.argv[4]) if len(sys.argv)>4 else None
def sha(b):return hashlib.sha256(b).hexdigest()
def inv(root):return {p.relative_to(root).as_posix():{'size':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(root.rglob('*')) if p.is_file()}
def zipinv(z):return {x[len('assets/web/'):]:{'size':z.getinfo(x).file_size,'sha256':sha(z.read(x))} for x in z.namelist() if x.startswith('assets/web/') and not x.endswith('/')}
before=inv(source);expected=inv(staged)
prior_receipt=None
if previous is not None:
    prior=inv(previous);prior_missing=set(prior)-set(before);prior_changed=sorted(k for k in set(prior)&set(before) if prior[k]!=before[k])
    assert not prior_missing,prior_missing
    assert all(k in ("index.html","moments.html","moments.json") for k in prior_changed),prior_changed
    prior_receipt={"prior_source_files":len(prior),"prior_source_files_preserved":len(prior)-len(prior_changed),"prior_changed_route_files":prior_changed}
added=set(expected)-set(before);missing=set(before)-set(expected)
changed=[p for p in set(before)&set(expected) if before[p]!=expected[p]]
assert not missing,missing
assert sorted(changed)==['app.js','index.html'],changed
assert added=={'native-host.css','native-host.js','native-book-index.json','native-film-index.json'},added
assert all(x in expected and before[x]==expected[x] for x in before if x.startswith(('text/','i18n/','films/')))
# Independently count source routes from generated 544 plus original bespoke
# and prior extras. These are catalogue identities, not a visual quality score.
moments=json.loads((staged/'moments.json').read_text())
keys=[f'{s[0]}-{s[1]}-{s[2]}' for s in moments['shots']]
html=(staged/'index.html').read_text()
route_groups={}
for name in ['FILMS','CREATION_FILMS','R14_FILMS']:
    m=re.search(r'const '+name+r'=(\[.*?\]);',html)
    assert m, name
    # Execute only a single array literal via Node; not application logic.
    literal=m.group(1)
    entries=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify('+literal+'))'],text=True))
    route_groups[name]=[e[0] for e in entries]
    keys.extend(route_groups[name])
assert len(moments['shots'])==544, len(moments['shots'])
assert len(route_groups['FILMS'])==13
assert len(route_groups['CREATION_FILMS'])==5 and len(route_groups['R14_FILMS'])==3
assert len(keys)==565 and len(set(keys))==565
images={kind:[k for k in expected if k.startswith('cinema-r16/'+kind+'/') and Path(k).suffix.lower() in {'.webp','.jpg','.jpeg','.png'}] for kind in ('plates','bespoke','motion')}
assert len(images['plates'])==34 and len(images['bespoke'])==13 and len(images['motion'])==16, {k:len(v) for k,v in images.items()}
actor_map=json.loads((staged/'cinema-r16/actor-flow-overlay.json').read_text())
assert len(actor_map)==16 and {v['file'] for v in actor_map.values()}==set(images['motion'])
assert all(expected[k]['size']>100 for keys_ in images.values() for k in keys_)
with zipfile.ZipFile(apk) as z:
 assert z.testzip() is None
 web=zipinv(z);assert web==expected
 assert len(web)==len(z.namelist())-len([n for n in z.namelist() if not n.startswith('assets/web/')])
 dex=z.read('classes.dex')
 assert dex.startswith(b'dex\n')
 for cl in ['NativeActivity','NativeBible','NativeFilms','MainActivity','ExportProvider','FileBridge','VoiceBridge']:
    assert f'Lorg/psalmprax/bibleinmotion/{cl};'.encode() in dex
 for cl in ['Landroid/media/MediaPlayer;','Landroid/widget/ScrollView;','Landroid/widget/SeekBar;','Landroid/speech/tts/TextToSpeech;']:
    assert cl.encode() in dex
 for f in ['genesis-creation-r15.mp4','genesis-land-r14-matte.mp4','genesis-land-r14.mp4']:
    assert z.getinfo('assets/web/films/'+f).compress_type==zipfile.ZIP_STORED
 sig=Path('signature-r16.txt').read_text();badging=Path('apk-badging-r16.txt').read_text()
 assert 'APK Signature Scheme v2): true' in sig and 'APK Signature Scheme v3): true' in sig
 assert "name='org.psalmprax.bibleinmotion.r16'" in badging
 assert "launchable-activity: name='org.psalmprax.bibleinmotion.NativeActivity'" in badging
 assert "android.permission.INTERNET" not in badging
 assert "uses-permission: name='android.permission.RECORD_AUDIO'" in badging
 media=[]
 for m in json.loads((staged/'native-film-index.json').read_text()):
    film=staged/'films'/f"{m['id']}.mp4"
    report=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(film)]))
    video=next(ss for ss in report['streams'] if ss['codec_type']=='video')
    assert video['codec_name']=='h264' and video['pix_fmt']=='yuv420p'
    subprocess.run(['ffmpeg','-hide_banner','-v','error','-threads','2','-i',str(film),'-f','null','-'],check=True)
    media.append({'id':m['id'],'kind':m['kind'],'width':int(video['width']),'height':int(video['height']),'duration':float(report['format']['duration']),'frames':video.get('nb_frames'),'frame_rate':video['avg_frame_rate'],'stream_count':len(report['streams']),'uncompressed_apk_entry':True,'decode_complete':True})
 receipt={'apk':apk.name,'size_bytes':apk.stat().st_size,'sha256':sha(apk.read_bytes()),
          'packaged_assets_verified':len(web),'frozen_source_assets':len(before),'frozen_source_assets_preserved':len(before)-len(changed),
          'host_modified_source_files':sorted(changed),'host_added_files':sorted(added),
          'catalogue':{'generated_original':len(moments['shots']),'bespoke_original':len(route_groups['FILMS']),'prior_extras':len(route_groups['CREATION_FILMS'])+len(route_groups['R14_FILMS']),'unique_routes':len(set(keys))},
          'prior_source':prior_receipt,'scene_image_counts':{k:len(v) for k,v in images.items()},'actor_motion_overlay_entries':len(actor_map),'scene_image_sha256':{k:expected[k]['sha256'] for files in images.values() for k in files},'CRC':'pass','DEX_bytes':len(dex),'DEX_sha256':sha(dex),'signature_v2_v3':'pass','launch_activity':'org.psalmprax.bibleinmotion.NativeActivity','permission':'optional RECORD_AUDIO (existing recording room only)','films':media,'platform_testing':'No connected physical Android/KVM/emulator; static native executable, host JVM data/cue tests, desktop browser entry and full film decode only. Renderer visual evidence separate.'}
Path('apk-r16-verification.json').write_text(json.dumps(receipt,indent=2))
Path('apk-r16-asset-inventory.json').write_text(json.dumps(web,indent=2))
Path('apk-r16-route-inventory.json').write_text(json.dumps(keys,indent=2))
print(json.dumps({k:v for k,v in receipt.items() if k!='scene_image_sha256'},indent=2))
