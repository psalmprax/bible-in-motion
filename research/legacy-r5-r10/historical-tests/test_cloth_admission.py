import json,pathlib,sys,unittest,copy
ROOT=pathlib.Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'research/r7'));from cloth_admission import assess
class ClothAdmissionTests(unittest.TestCase):
 def setUp(self):
  self.p={'frame_count':2,'rows':[{},{}],'max_free_rms_m':.04,'max_pin_deviance_m':0.,'candidate_deep_intersections_sum':0}
  self.t={'frames':2,'rows':[{},{}],'collision_frames':2,'ray_parity_enabled':True,'ambiguous_ray_votes_total':0,'candidate_intersection_sum':0,'upper_candidate_intersection_sum':0,'upper_control_intersection_sum':0,'max_pinned_displacement_m':.0008,'min_z':.001,'max_p95_edge_stretch':1.04,'max_p99_edge_stretch':1.1,'max_bind_distance_m':.004,'zero_transfer_exact':True,'translation_test':True}
 def test_valid(self):self.assertEqual(assess(self.p,self.t)['status'],'PASS_OFFLINE_ENGINEERING_ONLY')
 def test_reject_incomplete_or_ambiguous(self):
  for key,val in {'collision_frames':1,'ambiguous_ray_votes_total':1,'candidate_intersection_sum':1,'upper_candidate_intersection_sum':1,'max_pinned_displacement_m':.01,'min_z':-.02,'max_p99_edge_stretch':1.16,'ray_parity_enabled':False}.items():
   t=dict(self.t);t[key]=val;self.assertEqual(assess(self.p,t)['status'],'REJECT_OR_INVESTIGATE',key)
 def test_reject_proxy(self):
  a=dict(self.p);a['candidate_deep_intersections_sum']=1;self.assertEqual(assess(a,self.t)['status'],'REJECT_OR_INVESTIGATE')
if __name__=='__main__':unittest.main()
