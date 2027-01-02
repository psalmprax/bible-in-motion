"""Semantic motion director: local deformations in world coordinates before camera.
Rigid pixels outside the feathered component masks are mathematically invariant.
No 3D fluid dynamics, skeleton, or physical material claim.
"""
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,map_coordinates,distance_transform_edt
from render_day5 import smooth
class LagoonMotion:
    def __init__(self,plate):
        self.plate=plate.convert('RGB')
        self.p=np.asarray(self.plate,dtype=np.float32)
        h,w=self.p.shape[:2]
        self.y,self.x=np.mgrid[:h,:w].astype(np.float32)
        self.w,self.h=w,h
        def region(polys,edge=2):
            im=Image.new('L',(w,h));d=ImageDraw.Draw(im)
            for poly in polys:d.polygon([(round(a*w),round(b*h)) for a,b in poly],fill=255)
            m=np.asarray(im,dtype=np.float32)/255
            # Feather strictly inside the region so static neighbors are untouched.
            return gaussian_filter(m,edge)*m
        r,g,b=self.p.transpose(2,0,1)
        water=region([[(0,.567),(.44,.558),(.93,.563),(1,.58),(1,.705),(.87,.675),(.82,.687),(.68,.675),(.64,.716),(.92,.762),(.89,.82),(.69,.88),(.53,.922),(.37,.84),(.23,.76),(.13,.68),(0,.638)]])
        water*=smooth((b-r-5)/35)*smooth((g-r-2)/24)
        fall=region([[(.108,.458),(.171,.465),(.166,.532),(.146,.553),(.103,.536)],[(.178,.475),(.239,.487),(.267,.552),(.234,.568),(.19,.542)]],1.6)
        # Only bright near-neutral stream pixels, excluding warm rocks and vegetation.
        fall*=smooth((np.minimum(g,b)-110)/65)*smooth((b-r+18)/45)
        clouds=region([[(0,0),(.17,0),(.21,.16),(.30,.34),(.24,.43),(0,.47)],
                       [(.92,.29),(1,.27),(1,.52),(.75,.51),(.61,.47),(.75,.42)],
                       [(.30,.435),(.63,.424),(.86,.504),(.47,.505),(.28,.479)]],3)
        clouds*=smooth((r-b+3)/48)*smooth((g-105)/75)
        # Displace cloud texture only well inside the silhouette; otherwise
        # resampling near a protected sky boundary causes a doubled outline.
        cloud_interior=distance_transform_edt(clouds>.30)
        clouds*=smooth((cloud_interior-3)/10).astype(np.float32)
        leaves=region([[(0,.628),(.13,.59),(.21,.67),(.29,.83),(.25,.97),(0,1)],
                      [(.86,.717),(1,.69),(1,.85),(.90,.82)]],2)
        leaves*=smooth((g-r+3)/31)*smooth((g-b-3)/43)
        leaves*=smooth((.99-self.y/h)/.14)
        self.masks=dict(water=water,waterfall=fall,cloud=clouds,foliage=leaves)
        self.union=np.maximum.reduce(list(self.masks.values()))
    def world(self,t,active=None):
        keys=set(self.masks if active is None else active)
        if not keys<=self.masks.keys():raise ValueError('unknown motion component')
        y,x=self.y,self.x;h,w=self.h,self.w
        phase=2*np.pi*t
        dx=np.zeros_like(x);dy=np.zeros_like(y);illum=np.zeros_like(x)
        if 'water' in keys:
            m=self.masks['water'];a=1.1+4*smooth((y/h-.57)/.28)
            dx+=m*a*np.sin(y*.08+x*.01-2.8*t)+m*.8*np.sin(y*.2+3.1*t)
            dy+=m*1.1*np.sin(x*.035-y*.07+2.1*t)
            illum+=m*(.015*np.sin(x*.023+y*.12-3*t)+.010*np.sin(y*.23-x*.017+2.2*t))
        if 'waterfall' in keys:
            m=self.masks['waterfall']
            dx+=m*.8*np.sin(x*.13+y*.22+phase*.9)
            # Directional downstream transport; variation is phase-wrapped
            # with a small spatially coherent displacement and luminance streak.
            dy+=m*(3.8*np.sin(y*.10-phase*1.7)+1.4*np.sin(y*.23-phase*2.5))
            illum+=m*(.038*np.sin(y*.19-phase*2.2+x*.05)+.016*np.sin(y*.42-phase*3.1))
        if 'cloud' in keys:
            m=self.masks['cloud'];dx+=m*(.65*t+.8*np.sin(y*.008+t*.8));dy+=m*.6*np.sin(x*.006+t*.6)
        if 'foliage' in keys:
            m=self.masks['foliage'];dx+=m*(2.3*np.sin(phase*.30+y*.014)+1.3*np.sin(phase*.64+x*.021));dy+=m*1.4*np.sin(phase*.38+x*.014)
        # Exactly restore all pixels with zero deformation and zero lighting change.
        c=np.stack([map_coordinates(self.p[:,:,i],[y+dy,x+dx],order=1,mode='nearest',prefilter=False) for i in range(3)],2)
        c*=1+illum[:,:,None]
        still=(dx==0)&(dy==0)&(illum==0)
        c[still]=self.p[still]
        return np.uint8(np.clip(c,0,255))
    def camera(self,t,width,height):
        k=float(smooth(t/5));z=1.09-.075*k
        h=self.h/z;w=h*width/height
        cx=np.clip(self.w*(.485+.025*k),w/2,self.w-w/2);cy=np.clip(self.h*(.485+.025*k),h/2,self.h-h/2)
        return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
    def frame(self,t,width,height):
        bbox=self.camera(t,width,height)
        im=Image.fromarray(self.world(t)).transform((width,height),Image.Transform.EXTENT,bbox,Image.Resampling.BICUBIC).convert('RGBA')
        m=np.asarray(Image.fromarray(np.uint8(self.masks['water']*255)).transform((width,height),Image.Transform.EXTENT,bbox,Image.Resampling.BILINEAR),dtype=np.float32)/255
        return im,m
    def verify(self):
        static=self.union==0
        assert static.mean()>.35
        samples=[0.,.9,1.8,2.7,3.6,4.5]
        base=np.asarray(self.plate)
        report={'static_pixels':int(static.sum()),'total_pixels':int(static.size),'max_static_error':0,'components':{}}
        for t in samples:
            a=self.world(t);report['max_static_error']=max(report['max_static_error'],int(np.abs(a[static].astype(int)-base[static].astype(int)).max()))
        assert report['max_static_error']==0
        for key,m in self.masks.items():
            support=m>0
            pairs=[]
            for t in samples[1:]:
                a=self.world(t,active=[key]);b=self.world(samples[0],active=[key])
                diff=np.any(a!=b,axis=2)
                assert not np.any(diff&~support)
                pairs.append(int((diff&support).sum()))
            assert min(pairs)>0,(key,pairs)
            report['components'][key]={'support_pixels':int(support.sum()),'changed_pixels_at_samples':pairs,'outside_mask_changed':0}
        return report
