import sys,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r10/landscape'))
from motion_checks import verify_native_motion
class CascadeMotionTests(unittest.TestCase):
 def setUp(self):
  p=ROOT/'research/r10/landscape/cascade-motion'
  self.r=json.loads((p/'receipt.json').read_text());self.d=json.loads((p/'motion-receipt.json').read_text())
 def test_actual_evidence(self):self.assertEqual(verify_native_motion(self.r,self.d)['unique_foam_fields'],8)
 def test_duplicated_foam(self):
  self.r['frames'][1]['foam_field_sha256']=self.r['frames'][0]['foam_field_sha256']
  with self.assertRaises(ValueError):verify_native_motion(self.r,self.d)
 def test_all_camera_poses_same(self):
  self.r['frames'][1]['camera']=self.r['frames'][0]['camera']
  with self.assertRaises(ValueError):verify_native_motion(self.r,self.d)
 def test_post_transform_required(self):
  self.r['sampled_rock_support']['post_transform_recomputed']=False
  with self.assertRaises(ValueError):verify_native_motion(self.r,self.d)
