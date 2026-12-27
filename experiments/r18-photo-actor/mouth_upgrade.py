"""Use original generated same-identity second mouth key; preserve original timing/patch alpha."""
from transfer import *
def main():
 source,frames,fi=load()
 path=P/'h_sayyoung-photo.webp'
 old=np.asarray(Image.open(path).convert('RGBA'));out=old.copy()
 h,w=frames.shape[1:3]
 c=np.asarray(Image.open(P/'generated-key.png').convert('RGBA').resize((w,h),Image.Resampling.LANCZOS)).astype(np.float32)
 o=np.asarray(Image.open(P/'generated-open.png').convert('RGBA').resize((w,h),Image.Resampling.LANCZOS)).astype(np.float32)
 coords=grid(h,w); tps=RBFInterpolator(points[:,:2]/800,points[:,2:]/800,smoothing=.000002,kernel='thin_plate_spline')
 uv=np.empty_like(coords)
 for y in range(0,h,64): uv[y:y+64]=tps(coords[y:y+64].reshape(-1,2)/800).reshape(-1,w,2)*800
 # Only lip/mouth central region, avoid regenerated hair/face/cloth differences.
 rx,ry,cx,cy=27,23,332,161
 r=np.sqrt(((coords[:,:,0]-cx)/rx)**2+((coords[:,:,1]-cy)/ry)**2)
 m=np.clip((1-r)/.25,0,1)
 d=(o[:,:,:3]-c[:,:,:3])*m[:,:,None]
 delta=warp(d,uv);maps=np.load(P/'source-flow.npz')['maps']
 my,mw,mh,pr=fi['mo'];report=[]
 for i,entries in enumerate(fi['at']):
  fx=i%fi['c']*w;fy=i//fi['c']*h
  wd=warp(delta,maps[i])
  for ax,ay,q in entries:
   base=out[fy+ay:fy+ay+mh,fx+ax:fx+ax+mw,:3].astype(np.float32)
   d=wd[ay:ay+mh,ax:ax+mw]
   # no new pixels outside original mouth state stencil. Closed one equals base.
   for z in range(2):
    k=q+z;xx=k%pr*mw;yy=my+(k//pr)*mh
    p=out[yy:yy+mh,xx:xx+mw]
    p[:,:,:3]=np.round(np.clip(base+(d if z else 0),0,255)).astype(np.uint8)
   ox=(q+1)%pr*mw;oy=my+((q+1)//pr)*mh;alpha=out[oy:oy+mh,ox:ox+mw,3]
   report.append({'frame':i,'open_delta_mae':float(np.abs(d).mean()),'delta_support':int(np.sum(np.max(np.abs(d),axis=2)>5)),'delta_visible_support':int(np.sum((np.max(np.abs(d),axis=2)>5)&(alpha>127)))})
 assert np.array_equal(old[:my],out[:my]);assert np.array_equal(old[:,:,3],out[:,:,3])
 Image.fromarray(out).save(P/'h_sayyoung-photo-mouth.webp',lossless=True,method=4)
 (P/'mouth-receipt.json').write_text(json.dumps({'body_and_dye_pages_unchanged':True,'exact_alpha':True,'source_edited_region':[cx,cy,rx,ry],'frames':report,'mean_patch_delta':float(np.mean([r['open_delta_mae'] for r in report]))},indent=2))
 print('mapped delta visibility',min(x['delta_visible_support']/max(1,x['delta_support']) for x in report))
 # explicit reference+rendered patch compare, active actual frame at key.
 i=11;ax,ay,q=fi['at'][i][0];fx=i%fi['c']*w;fy=i//fi['c']*h
 panel=Image.new('RGB',(mw*3*3,mh*3),(38,58,66))
 for j,(atlas,z) in enumerate([(old,1),(out,0),(out,1)]):
  k=q+z;xx=k%pr*mw;yy=my+k//pr*mh; im=Image.fromarray(atlas[yy:yy+mh,xx:xx+mw]);panel.paste(im.resize((mw*3,mh*3)),(j*mw*3,0),im.getchannel('A').resize((mw*3,mh*3)))
 panel.save(P/'mouth-state-comparison.jpg',quality=95)
if __name__=='__main__':main()
