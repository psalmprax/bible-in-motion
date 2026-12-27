import copy,sys,json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r10/landscape'))
from rock_support_checks import verify_support
class RockSupportTests(unittest.TestCase):
 def setUp(self):
  self.r=json.loads((ROOT/'research/r10/landscape/candidate-v3/receipt.json').read_text())
 def test_actual_support(self):
  self.assertEqual(verify_support(self.r)['rocks_checked'],229)
 def test_omitted_rock(self):
  self.r['sampled_rock_support']['rows'].pop()
  with self.assertRaises(ValueError):verify_support(self.r)
 def test_unsupported_rock(self):
  self.r['sampled_rock_support']['rows'][0]['final_min_gap_m']=.03
  with self.assertRaises(ValueError):verify_support(self.r)
 def test_nonfinite(self):
  self.r['sampled_rock_support']['rows'][0]['lowering_m']=float('nan')
  with self.assertRaises(ValueError):verify_support(self.r)
