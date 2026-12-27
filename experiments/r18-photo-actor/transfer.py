from flow_validate import *
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import distance_transform_edt
# target source atlas reference pixel landmarks -> generated photographic key pose on resized canvas
# hair/face/hand/robe silhouette points, belt, staff axis, both ankles and cape.
points=np.array([
# crown, temple, hair, eye, nose, lips, jaw and beard
[340,11,330,13],[285,40,287,43],[270,95,269,102],[272,161,271,164],[284,209,279,210],[302,228,303,223],[389,45,391,45],[413,90,423,99],[431,148,432,148],[419,200,430,200],[402,220,404,217],[381,233,381,215],
[335,229,333,212],
# neck / shoulders / collar / sleeve perimeter
[284,236,288,232],[286,259,283,255],[337,275,339,274],[398,255,398,259],[411,229,416,233],
[239,249,238,246],[177,304,175,303],[154,350,137,350],[101,398,92,401],[99,439,90,449],[129,507,119,504],[162,536,151,537],[195,504,188,509],[229,470,222,482],
[430,249,434,245],[472,265,475,264],[505,309,509,309],[521,389,519,388],[556,435,563,432],[551,499,553,506],[537,536,538,539],[508,521,507,527],[473,468,472,483],
# left hand: fingers, palm, wrist and elbow
[51,211,49,205],[46,230,43,222],[34,227,35,221],[27,245,23,244],[25,267,20,270],[32,299,28,305],[51,315,47,322],[75,278,75,279],[95,236,94,236],[88,242,84,245],[77,260,76,258],[61,249,60,247],[45,289,41,288],[57,309,53,313],[78,332,79,336],[112,369,116,372],[151,411,147,418],
# right hand and forearm
[528,219,530,217],[535,241,542,239],[542,260,548,254],[550,280,556,281],[554,303,559,307],[540,329,550,340],[520,322,526,335],[497,244,502,246],[506,264,509,265],[520,284,522,289],[530,308,541,315],[510,361,516,364],[486,399,496,409],[500,436,502,449],
# robe waist and cropped lower silhouette
[230,536,219,538],[238,547,230,550],[357,544,358,546],[488,547,485,549],[494,555,491,557],[232,569,219,570],[217,659,194,659],[522,659,523,659],[348,659,348,659],
[0,0,0,0],[591,0,591,0],[0,659,0,659],[591,659,591,659]
],np.float64)
# Preserve local facial feature geometry as a similarity block, not irregular stretch of lips.
points=np.vstack((points,np.array([[x,y,x-2,y-3] for x in [300,318,336,354,372] for y in [90,110,130,150,170,190]])))
def align_key(frames):
    f=frames[11]; h,w=f.shape[:2]; g=np.asarray(Image.open(P/'generated-key.png').convert('RGBA').resize((w,h),Image.Resampling.LANCZOS))
    coords=grid(h,w); tps=RBFInterpolator(points[:,:2]/800,points[:,2:]/800,smoothing=0.000002,kernel='thin_plate_spline')
    uv=np.empty_like(coords)
    for y in range(0,h,64): uv[y:y+64]=tps(coords[y:y+64].reshape(-1,2)/800).reshape(-1,w,2)*800
    out=warp(g,uv); mask=f[:,:,3]>127; cm=out[:,:,3]>127; unalign=g[:,:,3]>127
    # edge extension only within measured support distance. Keep all original authored alpha, not generated variation.
    dist,idx=distance_transform_edt(~(out[:,:,3]>200),return_indices=True)
    colors=out[:,:,:3].copy();sel=out[:,:,3]<200; colors[sel]=colors[idx[0][sel],idx[1][sel]]
    # original edge color where no photo coverage. Soften only mask confidence, preserve reference silhouette exactly.
    wt=np.clip((12-dist)/9,0,1)[:,:,None]
    col=np.round(colors*wt+f[:,:,:3]*(1-wt)).astype(np.uint8)
    base=np.dstack([col,f[:,:,3]])
    iou=lambda a,b: float((a&b).sum()/(a|b).sum())
    report={'unaligned_iou':iou(mask,unalign),'aligned_iou':iou(mask,cm),'support_within_3px':float((dist[mask]<=3).mean()),'support_within_12px':float((dist[mask]<=12).mean()),'landmark_counts':len(points),'max_landmark_residual_px':float(abs(tps(points[:,:2]/800)*800-points[:,2:]).max())}
    report['region_alignment']={}
    for name,(x0,y0,x1,y1) in {'left_hand':(0,198,116,345),'right_hand':(488,205,592,345),'face':(278,70,409,230)}.items():
        a=mask[y0:y1,x0:x1];b=cm[y0:y1,x0:x1];c=dist[y0:y1,x0:x1];report['region_alignment'][name]={'iou':iou(a,b),'support_3px':float((c[a]<=3).mean()),'support_12px':float((c[a]<=12).mean())}
    return base,report
def build():
    source,frames,fi=load(); base,report=align_key(frames); maps=np.load(P/'source-flow.npz')['maps']
    out=source.copy(); w=frames.shape[2]; h=frames.shape[1]; checks=[]
    for i,f in enumerate(frames):
        m=maps[i]; wb=warp(base,m); wr=warp(frames[11],m)
        # use current authored low-frequency shading/body motion residual, bounded to avoid reintroducing cartoon features.
        delta=cv.GaussianBlur(f[:,:,:3].astype(np.float32)-wr[:,:,:3].astype(np.float32),(0,0),2.5)
        # stability/admission measured per frame
        d,idx=distance_transform_edt(wb[:,:,3]<195,return_indices=True)
        col=wb[:,:,:3].copy();sel=wb[:,:,3]<195;col[sel]=col[idx[0][sel],idx[1][sel]]
        conf=np.clip((12-d)/8,0,1)[:,:,None]
        new=np.round(np.clip((col.astype(np.float32)+np.clip(delta,-30,30)*.60)*conf+f[:,:,:3]*(1-conf),0,255)).astype(np.uint8)
        frame=np.dstack([new,f[:,:,3]])
        # Replace no alpha; original dye-mask/mouth pages will be copied or upgraded separately.
        x=i%fi['c']*w;y=i//fi['c']*h
        out[y:y+h,x:x+w]=frame
        checks.append({'frame':i,'unsupported_alpha_pixels':int(np.sum((f[:,:,3]>127)&(d>12))),'alpha_equal':bool(np.array_equal(frame[:,:,3],f[:,:,3]))})
        if i in (0,11,22):Image.fromarray(frame).save(P/f'new-{i}.png')
    # Preserve authored mouth open/closed state delta on new photographic base. Original mouth patch alpha and anchors untouched.
    my,mw,mh,pr=fi['mo']
    for i,entries in enumerate(fi['at']):
        fx=(i%fi['c'])*w; fy=(i//fi['c'])*h
        for ax,ay,q in entries:
            b=out[fy+ay:fy+ay+mh,fx+ax:fx+ax+mw,:3].astype(np.float32)
            old=source[fy+ay:fy+ay+mh,fx+ax:fx+ax+mw,:3].astype(np.float32)
            for z in range(2):
                k=q+z; xx=k%pr*mw; yy=my+(k//pr)*mh
                p=source[yy:yy+mh,xx:xx+mw]
                # Keep exact original shape and authored relative oral deformation, not old cartoon rectangular patch.
                residual=p[:,:,:3].astype(np.float32)-old
                pnew=np.clip(b+residual,0,255).astype(np.uint8)
                out[yy:yy+mh,xx:xx+mw,:3]=pnew
    Image.fromarray(out).save(P/'h_sayyoung-photo.webp',lossless=True,method=4)
    report['frames']=checks;report['atlas_alpha_equal']=bool(np.array_equal(source[:,:,3],out[:,:,3]));report['dye_pages_identical']=bool(np.array_equal(source[fi['my']:my],out[fi['my']:my]));report['mouth_alpha_equal']=bool(np.array_equal(source[my:,:,3],out[my:,:,3]))
    report['all_frame_alpha_equal']=all(x['alpha_equal'] for x in checks)
    (P/'transfer-report.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items() if k!='frames'},indent=2))
if __name__=='__main__':build()
