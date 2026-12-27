import copy,json,pathlib,shutil,sys,tempfile,unittest
ROOT=pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r10/qa'))
from scene_gate import build_catalog,build_studies,inspect_review,safe_file,sha_file,probe_video,WEIGHTS

class SceneGate(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  cls.catalog=build_catalog(ROOT)
  cls.by={r['scene_id']:r for r in cls.catalog['scenes']}
 def test_exact_557_deterministic(self):
  self.assertEqual(self.catalog,json.loads((ROOT/'research/r10/qa/scene-catalog.json').read_text()))
  self.assertEqual(len(self.by),557)
  self.assertEqual(self.catalog['counts'],{'bespoke':13,'composite':544})
  self.assertTrue(all(r['production_route']=='existing' for r in self.by.values()))
  self.assertEqual(len({r['metadata_sha256'] for r in self.by.values()}),557)
 def test_studies_distinct_research_only(self):
  manifest=build_studies(ROOT,self.catalog)
  self.assertEqual(manifest,json.loads((ROOT/'research/r10/qa/study-manifest.json').read_text()))
  self.assertEqual(len(manifest['records']),9)
  self.assertTrue(all(not r['exact_scene_render'] and r['status']=='RESEARCH_NOT_APPROVED' for r in manifest['records']))
  self.assertEqual({r['existing_scene_id'] for r in manifest['records']},{'noah',None})
  self.assertEqual(sum(r['kind']=='video' for r in manifest['records']),4)
  rows={r['study_id']:r for r in manifest['records']}
  self.assertEqual(rows['noah-r9-motion']['related_still_id'],'noah-r9-still')
  self.assertEqual(rows['eden-v7-motion']['related_still_id'],'eden-v6-still')
  self.assertTrue(rows['noah-r10-still']['receipt_media_hash_verified'])
  self.assertEqual(rows['noah-r10-motion']['related_still_id'],'noah-r10-still')
  self.assertEqual(rows['eden-r10-cascade-motion']['related_still_id'],'eden-r10-cascade-still')
 def temp_catalog(self):
  d=tempfile.TemporaryDirectory();root=pathlib.Path(d.name)
  for rel in ('real-view/moments.json','research/r4/scene-review.csv'):
   f=root/rel;f.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/rel,f)
  return d,root
 def test_metadata_change_only_exact_dependents(self):
  d,root=self.temp_catalog()
  with d:
   f=root/'real-view/moments.json';m=json.loads(f.read_text());m['plates']['garden_eve']['hy']+=.01;f.write_text(json.dumps(m))
   found=build_catalog(root)
   changed={r['scene_id'] for r in found['scenes'] if r['metadata_sha256']!=self.by[r['scene_id']]['metadata_sha256']}
   expected={f'{s[0]}-{s[1]}-{s[2]}' for s in m['shots'] if s[3]=='garden_eve'}
   self.assertEqual(changed,expected);self.assertGreater(len(changed),0);self.assertNotIn('noah',changed)
 def test_duplicate_scene_refused(self):
  d,root=self.temp_catalog()
  with d:
   f=root/'real-view/moments.json';m=json.loads(f.read_text());m['shots'][1]=copy.deepcopy(m['shots'][0]);f.write_text(json.dumps(m))
   with self.assertRaises(ValueError):build_catalog(root)
 def test_bad_review_refused(self):
  d,root=self.temp_catalog()
  with d:
   f=root/'research/r4/scene-review.csv';f.write_text(f.read_text().replace('Genesis 1:26','Genesis 2:99',1))
   with self.assertRaises(ValueError):build_catalog(root)
 def make_review(self,root):
  # Synthetic schema fixture only, not a real media/artist certificate.
  f=root/'fixture.mp4';shutil.copyfile(ROOT/'research/r9/noah/Noah-R9-motion-credited.mp4',f)
  p=root/'attestation.txt';p.write_text('fictional attestation fixture')
  scene=self.by['noah'];d=sha_file(f)
  e={'scene_id':'noah','scene_metadata_sha256':scene['metadata_sha256'],'media_sha256':d,'status':'ATTESTED_PASS','note':'synthetic schema fixture','path':p.name,'sha256':sha_file(p)}
  return {'scene_id':'noah','scene_metadata_sha256':scene['metadata_sha256'],'media':{'path':f.name,'sha256':d,'decoded':probe_video(f)},'exact_scene_render':True,'reviewer':'synthetic test reviewer','reviewer_approval_attested':True,'scores':dict.fromkeys(WEIGHTS,9.5),'gate_evidence':{g:copy.deepcopy(e) for g in scene['required_gates']}}
 def test_review_schema_complete_never_approved(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);out=inspect_review(self.catalog,self.make_review(root),root)
   self.assertEqual(out['status'],'REVIEW_PACKAGE_COMPLETE_AUTHENTICATION_REQUIRED')
   self.assertFalse(out['reviewer_authentication_verified'])
   self.assertEqual(out['production_route'],'existing')
 def test_review_stale_media_and_cross_scene_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);r=self.make_review(root);r['media']['sha256']='0'*64;r['scene_id']='gen-1-26'
   out=inspect_review(self.catalog,r,root)
   self.assertIn('media_hash_or_format',out['errors']);self.assertIn('scene_metadata_changed',out['errors']);self.assertIn('required_gate_set_mismatch',out['errors'])
 def test_fake_mp4_rejected_even_when_hash_is_valid(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);r=self.make_review(root);p=root/r['media']['path'];p.write_bytes(b'not a video');digest=sha_file(p);r['media']['sha256']=digest
   for e in r['gate_evidence'].values():e['media_sha256']=digest
   self.assertIn('actual_video_decode_failed',inspect_review(self.catalog,r,root)['errors'])
 def test_review_score_threshold_no_averaging_away_defect(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);r=self.make_review(root);r['scores'].update(dict.fromkeys(WEIGHTS,10));r['scores']['motion']=8.9
   out=inspect_review(self.catalog,r,root)
   self.assertIn('dimension_below_9',out['errors']);self.assertNotIn('weighted_below_9_5',out['errors'])
   r['scores']=dict.fromkeys(WEIGHTS,9.4);self.assertIn('weighted_below_9_5',inspect_review(self.catalog,r,root)['errors'])
   r['scores']['delivery']=float('nan');self.assertIn('invalid_scores',inspect_review(self.catalog,r,root)['errors'])
 def test_gate_receipt_mutation_or_unattested_blocks(self):
  with tempfile.TemporaryDirectory() as d:
   root=pathlib.Path(d);r=self.make_review(root);(root/'attestation.txt').write_text('changed')
   out=inspect_review(self.catalog,r,root);self.assertEqual(sum(s.startswith('gate:') for s in out['errors']),len(self.by['noah']['required_gates']))
   r=self.make_review(root);r['reviewer_approval_attested']=False;r['exact_scene_render']=False
   out=inspect_review(self.catalog,r,root);self.assertIn('reviewer_approval_missing',out['errors']);self.assertIn('not_exact_scene',out['errors'])
 def test_safe_paths_reject_escape_and_symlink(self):
  with tempfile.TemporaryDirectory() as d,tempfile.TemporaryDirectory() as outside:
   root=pathlib.Path(d);external=pathlib.Path(outside)/'outside.mp4';external.write_text('test')
   (root/'escape.mp4').symlink_to(external)
   for path in ('../outside.mp4','./escape.mp4','/tmp/outside.mp4','https://outside.invalid/a.mp4','escape.mp4'):
    with self.subTest(path=path):
     with self.assertRaises((ValueError,OSError)):safe_file(root,path)

if __name__=='__main__':unittest.main()
