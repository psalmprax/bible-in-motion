"""Actual-receipt positive plus independently mutated data negative controls."""
import unittest,json,copy
from pathlib import Path
from r10_motion_gate import validate_rows
R=Path(__file__).parent/'r10-motion/native-motion-receipt.json'
class GateTests(unittest.TestCase):
 def setUp(self):self.receipt=json.loads(R.read_text())
 def test_actual(self):self.assertGreater(validate_rows(self.receipt)['maximum_mm'],1)
 def test_duplicated_geometry(self):
  d=copy.deepcopy(self.receipt);d['frames'][1]['head_eval_sha256']=d['frames'][0]['head_eval_sha256']
  with self.assertRaises(ValueError):validate_rows(d)
 def test_clearance_negative(self):
  d=copy.deepcopy(self.receipt);d['frames'][3]['evaluated_thick_subdiv_hood_min_signed_near_clearance_mm']=-.2
  with self.assertRaises(ValueError):validate_rows(d)
 def test_nan_clearance(self):
  d=copy.deepcopy(self.receipt);d['frames'][3]['post_pose_min_signed_near_clearance_mm']=float('nan')
  with self.assertRaises(ValueError):validate_rows(d)
 def test_camera_only(self):
  d=copy.deepcopy(self.receipt)
  for r in d['frames']:r['max_from_first_mm']=0;r['max_previous_mm']=0
  with self.assertRaises(ValueError):validate_rows(d)
 def test_disabled_source(self):
  d=copy.deepcopy(self.receipt);d['source_scripts_executed']=True
  with self.assertRaises(ValueError):validate_rows(d)
if __name__=='__main__':unittest.main()
