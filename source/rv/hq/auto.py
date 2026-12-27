"""auto.py names... [-d]: the scenes of scenes3.py with the better figures. The directed poses are recorded first, then every actor is dressed for them."""
from hq import *
import scenes3 as S3,water,face3
F3=True;OLD=actor.Actor;MADE=[]
FINE=lambda c:tuple(max(.006,x*.72) for x in c)
def New(base,face={},hair=None,beard=None,brow=(.018,.011,.007),skin='olive',cols={},sc=1.,age=0.,seed=1,extra=(),hide=()):
    fem=base=='lady';f={'E:height2-incr':.10 if fem else 0.,**(old(.6*age,'female' if fem else 'male') if age>.05 else {}),**{k:v*.8 for k,v in face.items()}}
    if not fem and base!='lad':f.setdefault('nose/nose-hump-incr',.3);f.setdefault('C:inner-decr',.2)
    a=OLD(base,f,None,None,brow=None,skin=skin,cols=cols,sc=sc,age=age,seed=seed,extra=extra);B=a.O['body'];me=B.data;a.NN=np.empty(a.n*3,np.float32);me.vertices.foreach_get('normal',a.NN);a.NN=a.NN.reshape(-1,3);T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);a.T=T.reshape(-1,3);a.at_=lambda n,v:me.attributes[n].data.foreach_set('value',v.astype(np.float32));me.materials.clear();me.materials.append(skin2(SKIN[skin],age))
    for k,o in a.O.items():
        if k in('body','eyeL','eyeR'):continue
        if k in('robe','belt','tunic') or(base=='cloak' and k=='sheet'):o.hide_render=o.hide_viewport=True;continue
        P=np.empty(len(o.data.vertices)*3,np.float32);o.data.vertices.foreach_get('co',P);P=P.reshape(-1,3);Q=np.stack([P[:,0]+P[:,1]*.7,P[:,2],0*P[:,0]],1);t=o.data.attributes.get('flat') or o.data.attributes.new('flat','FLOAT_VECTOR','POINT');t.data.foreach_set('vector',Q.astype(np.float32).ravel())
        for i,m in enumerate(o.data.materials):
            n=m.name.split('.')[0] if m else '';c=cols.get(n)
            if n in('sc','veil') and isinstance(c,(str,tuple)):o.data.materials[i]=linen('scarf',HUES[c] if isinstance(c,str) else c,dirt=0)
    for x in B.modifiers:
        if x.type=='SUBSURF':x.levels=1;x.render_levels=2
    a.at_=getattr(a,'at_',None) or (lambda n,v:me.attributes[n].data.foreach_set('value',v.astype(np.float32)))
    if F3:face3.photo(a,SKIN[skin] if isinstance(skin,str) else skin,skin if isinstance(skin,str) else 'olive',age,fem);face3.eyes(a)
    if brow:brows(a,FINE(brow),thick=.8 if fem else 1.15)
    if beard:
        L,de,c=beard[:3];beard2(a,L*.92,int(24000*min(1.3,de)),FINE(c),wave=min(1.1,(beard[3] if len(beard)>3 else .5)*1.1),grey=.15 if max(c)>.2 else 0,seed=seed)
    if hair:
        L,_,cu,c=hair[:4];hairs(a,L*(1.12 if L>.1 else 1.05) if base not in('head','lady') else .06,36000,FINE(c),part=(-1)**seed*.45 if L<.2 else .1,wave=.45+.8*cu,seed=seed)
    if base=='head' and 'band' in a.O and 'sheet' in a.O:
        # the scarf is folded down over the brow, under the cord
        import armour
        bd=a.O['band'].data;q=np.empty(len(bd.vertices)*3,np.float32);bd.vertices.foreach_get('co',q);q=q.reshape(-1,3);c_=q.mean(0);A_=np.stack([q[:,0]-c_[0],q[:,1]-c_[1],np.ones(len(q))],1);pl=np.linalg.lstsq(A_,q[:,2],rcond=None)[0];zb=(a.V[:,0]-c_[0])*pl[0]+(a.V[:,1]-c_[1])*pl[1]+pl[2]
        ok=(a.V[:,2]>zb-.010)&(np.hypot(a.V[:,0]-c_[0],a.V[:,1]-c_[1])<.14);tr=a.T[ok[a.T].all(1)];us=np.unique(tr);mp={int(v):i for i,v in enumerate(us)};sm_=a.O['sheet'].data.materials[0]
        armour.piece(a,'cap',(a.V+a.NN*(.0065+.024*np.clip((a.V[:,2]-zb)/.055,0,1)**1.3)[:,None])[us],[tuple(mp[int(v)] for v in f) for f in tr],sm_,'head',.0,1)
    mouth(a);a.cfg=dict(cols=cols,base=base);MADE.append(a);return a
for m in(actor,act3,S3,sys.modules['hq']):m.Actor=New
S3.MADE_=MADE
def life(a,k,t,close):
    """what a living body never stops doing: breath, balance, small looks"""
    p=k*1.9;s1,s2,s3=math.sin(6.283*t*.95+p),math.sin(6.283*t*1.55+p*2.1+1),math.sin(6.283*t*.6+p*.7+2);g=1. if close else .8
    a.R('spine02','X',.9*s1*g);a.R('spine01','X',-.7*s1*g);a.R('spine04','Z',1.1*s3*g);a.R('neck01','X',1.3*s2*g);a.R('head','Z',2.3*s3*g);a.R('head','Y',1.5*s2*g);a.R('head','X',1.2*s1*g)
    for q,z in(('L',1),('R',-1)):
        a.R('clavicle.'+q,'Y',z*-.8*s1)
        for e in('eye.'+q,):
            if e in a.r.pose.bones:a.R(e,'Z',5*(1 if s2>.35 else -1 if s2<-.55 else 0))
def wrap(name,n,way,fps,close,box,fn0):
    if way=='P' and n==6:n=12;fps*=2
    def fn():
        f0=fn0();A=list(MADE)
        def f(t,i):
            f0(t,i)
            for k,a in enumerate(A):life(a,k,t,close)
        return f
    def b():
        MADE.clear();f=fn();A=list(MADE);REC={id(a):[] for a in A};T=[(i/n if way=='L' else i/(n-1)) for i in range(n)]
        for i,t in enumerate(T):
            f(t,i);bpy.context.view_layer.update()
            for a in A:REC[id(a)].append((a.root.matrix_world.copy(),{p.name:p.matrix_basis.copy() for p in a.r.pose.bones}))
        G=[]
        for a in A:
            R=REC[id(a)];c=a.cfg['cols'];rb=c.get('robe','linen');lea=c.get('lea');mx=isinstance(rb,(str,tuple))
            def ps(t,a=a,R=R):
                _,q=R[min(n-1,int(round(t*n)))%n] if way!='L' else R[int(round(t*n))%n]
                for p in a.r.pose.bones:p.matrix_basis=q[p.name]
                bpy.context.view_layer.update()
            ck=c.get('cloak','red') if a.cfg['base']=='cloak' else None
            G.append(dress(a,ps,(HUES[rb] if isinstance(rb,str) else rb) if mx else (.6,.5,.4),HUES[ck] if isinstance(ck,str) else ck,wind=(1.4,.6) if close else(2.0,.9),n=n,rec=R,tmat=None if mx else rb,belt=(.45,.29,.08) if lea else (.085,.045,.025),hem=.05,dirt=.12 if lea else .3))
        def g(t,i):
            f(t,i);bpy.context.view_layer.update()
            for h in G:h(i)
        return g
    return(n,way,fps,close,box,b)
if __name__=='__main__':
    d='-d' in sys.argv;N=[x for x in sys.argv[1:] if x[0]!='-'];act3.HQ=True;Z0=dict(S3.Z);S3.Z={k:wrap(k,*Z0[k]) for k in N}
    for k in N:
        try:act3.bake([k],d)
        except Exception as e:
            import traceback;traceback.print_exc();print('FAILED',k,flush=True)
