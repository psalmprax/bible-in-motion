import importlib.util,json,pathlib,sys,unittest
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'research/r6'))
from contact_shadows import intervals
from production_plan import generate,affected_scenes
class CinematicProductionTests(unittest.TestCase):
 def test_two_supports_and_fallback(self):
  a=np.zeros((100,100),np.uint8);a[91:99,20:27]=255;a[91:99,70:80]=255
  self.assertEqual(intervals(a,-.05,.95),[[.235,.07],[.75,.1]])
  self.assertIsNone(intervals(a,.05,.95));self.assertIsNone(intervals(np.zeros_like(a),-.05,.95));self.assertIsNone(intervals(np.full_like(a,255),-.05,.95))
 def test_every_scene_and_dependencies(self):
  plan=generate(ROOT);self.assertEqual(plan['counts']['scenes'],557);self.assertEqual(plan['counts']['approved_replacements'],0);self.assertEqual(plan['counts']['ground_support_candidate_scenes'],128)
  for shot in plan['scenes']:
   self.assertEqual(shot['production_route'],'existing');self.assertEqual(set(shot['required_gates']),set(shot['gate_evidence']));self.assertTrue(all(v is None for v in shot['gate_evidence'].values()))
   for dep in shot['shared_dependencies']:self.assertIn(shot['id'],plan['dependency_index'][dep])
  self.assertEqual(plan,json.loads((ROOT/'research/r6/production-plan.json').read_text()))
 def test_asset_change_fanout(self):
  p=generate(ROOT);assets=['actor:adam','location:garden_eve'];rows=affected_scenes(p,assets);expected=set().union(*(set(p['dependency_index'][x]) for x in assets));self.assertEqual({r['id'] for r in rows},expected);self.assertEqual(len(rows),len(expected));self.assertTrue(all(r['action']=='rerender_and_recheck' for r in rows));self.assertEqual(set(next(r for r in rows if r['id']=='gen-1-26')['reasons']),set(assets));self.assertRaises(ValueError,affected_scenes,p,['actor:missing'])
if __name__=='__main__':unittest.main()
