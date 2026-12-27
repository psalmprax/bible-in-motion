import json,pathlib,sys,unittest
ROOT=pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r9/landscape'))
from shot_adaptation import generate,ALL_DIRECTIONS
class R9ShotAdaptation(unittest.TestCase):
 def test_source_scene_bindings_and_no_promotion(self):
  compiled=generate(ROOT)
  self.assertEqual(compiled,json.loads((ROOT/'research/r9/landscape/shot-adaptation.json').read_text()))
  self.assertEqual(compiled['source_candidate_count'],73)
  self.assertEqual(compiled["storyboards_proposed"],73)
  self.assertEqual(compiled['approved_replacements'],0)
  self.assertEqual(len({r['scene_id'] for r in compiled['rows']}),73)
  for r in compiled['rows']:
   self.assertEqual(r['production_route'],'existing')
   self.assertEqual(r['gate_evidence'],{})
   self.assertEqual(bool(r['shot_proposal']),r['scene_id'] in ALL_DIRECTIONS)
 def test_distinct_requirements_and_context(self):
  rows={r['scene_id']:r for r in generate(ROOT)['rows']}
  self.assertIn('synagogue',rows['mrk-1-22']['story_gate'])
  self.assertIn('Jerusalem',rows['ezk-5-5']['story_gate'])
  self.assertIn('tomb',rows['luk-24-4']['story_gate'])
  self.assertNotEqual(rows['mat-19-4']['shot_proposal'],rows['mrk-10-6']['shot_proposal'])
  self.assertEqual(rows["gen-4-1"]["state"],"storyboard_proposed")
