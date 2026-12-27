import math,unittest
from terrain_field import *
class TerrainFieldTests(unittest.TestCase):
 def test_ranges_and_channel(self):
  for j in range(151):
   y=-8+j*.21
   c=center(y)
   self.assertLess(bank(c,y),water_level(y,c)-.30)
   for i in range(-16,17):
    x=c+i*.24
    self.assertTrue(all(0<=v<=1 for v in cover_field(x,y)))
    self.assertTrue(math.isfinite(bank(x,y)))
    self.assertTrue(0<=foam_field(x,y,.4)<=.92)
   self.assertGreater(bank(c+width(y)+1.4,y),water_level(y,c+width(y)+1.4)+.1)
 def test_blending_continuity(self):
  # tiny differences cannot flip whole materials.
  for y in range(-3,19):
   c=center(y)
   for k in range(-12,13):
    x=c+k*.2
    self.assertLess(abs(bank(x+.001,y)-bank(x,y)),.015)
    self.assertLess(max(abs(a-b) for a,b in zip(cover_field(x+.001,y),cover_field(x,y))),.015)
 def test_water_mesh_edges_buried_under_bank(self):
  # All sampled lateral mesh edges remain below ground even at worst wave amplitude.
  # This is an analytical sampled bound, not a closed-volume fluid check.
  largest_wave=.021+.008+.0075
  for i in range(1501):
   y=-11+39*i/1500;c=center(y)
   for side in (-1,1):
    x=c+side*(width(y)+.65)
    self.assertGreater(bank(x,y)-water_level(y,x),largest_wave+.025)
 def test_foam_time(self):
  samples=[(x/7,5.4+j/22) for x in range(-8,9) for j in range(30)]
  changes=sum(abs(foam_field(x,y,.8)-foam_field(x,y,0.))>.01 for x,y in samples)
  self.assertGreater(changes,len(samples)//2)
  self.assertLess(foam_field(0.,-2.,0.),.001)
if __name__=='__main__':unittest.main()
