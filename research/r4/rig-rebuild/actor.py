"""actors: one of five dressed bodies, given a face, hair, beard, colours, and able to move and show feeling"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from hum import *
import hum,gzip,glob,numpy as np
from mathutils import noise as mns
TG=str(Path(__file__).resolve().parent.parent/'deps/mpfb2/src/mpfb/data/targets')+'/';_D={}
def delta(n):
    if n in _D:return _D[n]
    p=TG+n+'.target.gz'
    if not os.path.exists(p):p=TG+'expression/units/caucasian/'+n+'.target.gz'
    I=[];X=[]
    for l in gzip.open(p,'rt'):
        if l[0]=='#' or not l.strip():continue
        i,x,y,z=l.split();I.append(int(i));X.append((float(x)*.1,-float(z)*.1,float(y)*.1))
    _D[n]=(np.array(I),np.array(X,np.float32).reshape(-1,3));return _D[n]
def both(d):
    return both_(d)
def both_(d):
    o={}
    for k,w in d.items():
        if k[:2]=='E:':o['eyes/l-eye-'+k[2:]]=w;o['eyes/r-eye-'+k[2:]]=w
        elif k[:2]=='C:':o['cheek/l-cheek-'+k[2:]]=w;o['cheek/r-cheek-'+k[2:]]=w
        elif k[:2]=='B:':o['eyebrows-left-'+k[2:]]=w;o['eyebrows-right-'+k[2:]]=w
        elif k[:2]=='L:':o['eye-left-'+k[2:]]=w;o['eye-right-'+k[2:]]=w
        else:o[k]=w
    return o
# feelings, as mixes of small muscle moves
FEEL={'calm':{},'smile':{'mouth-corner-puller':.75,'L:slit':.25,'B:up':.1},'joy':{'mouth-corner-puller':1.,'mouth-open':.25,'L:slit':.4,'B:up':.35},'sad':{'mouth-depression':.7,'B:inner-up':1.,'L:slit':.35,'B:down':.2},'grief':{'mouth-depression-retraction':.8,'mouth-open':.25,'B:inner-up':1.,'L:closure':.55,'B:down':.35},'angry':{'B:down':1.,'mouth-compression':.7,'nose-compression':.5,'L:slit':.45},'rage':{'B:down':1.,'mouth-open':.55,'nose-compression':.8,'L:slit':.3,'mouth-upward-retraction':.5},'fear':{'B:up':1.,'B:inner-up':.6,'L:opened-up':1.,'mouth-open':.45,'mouth-retraction':.4},'awe':{'B:up':.9,'L:opened-up':.6,'mouth-open':.35},'stern':{'B:down':.6,'mouth-compression':.35},'pray':{'L:closure':1.,'B:inner-up':.4},'plead':{'B:inner-up':1.,'L:opened-up':.2,'mouth-open':.12},'cold':{'B:down':.35,'L:slit':.5,'mouth-compression':.3},'talk':{}}
HUES=dict(linen=(.66,.58,.45),white=(.86,.83,.76),brown=(.26,.17,.10),dark=(.12,.085,.06),ochre=(.52,.34,.13),rust=(.42,.15,.07),red=(.34,.035,.03),blue=(.06,.13,.34),teal=(.05,.22,.24),green=(.12,.20,.09),purple=(.20,.045,.25),grey=(.33,.31,.28),sand=(.56,.44,.29),gold=(.62,.42,.12),black=(.045,.038,.034),pink=(.58,.34,.30),sky=(.30,.42,.55),wine=(.24,.03,.07),olive=(.27,.25,.12),cream=(.76,.68,.54))
SKIN={'fair':(.40,.235,.145),'olive':(.37,.205,.118),'tan':(.31,.162,.090),'dark':(.16,.078,.043),'deep':(.120,.060,.036)}
def eyemat():
    if 'EYE' in bpy.data.materials:return bpy.data.materials['EYE']
    m=bpy.data.materials.new('EYE');m.use_nodes=True;m['rv']=1;t=m.node_tree;b=_pr2(m);L=t.links.new;a=t.nodes.new('ShaderNodeAttribute');a.attribute_name='iris';r=t.nodes.new('ShaderNodeValToRGB');E=r.color_ramp.elements;E[0].position=0;E[0].color=(.004,.003,.003,1);E[1].position=1;E[1].color=(.50,.46,.42,1)
    for p,c in((.20,(.004,.003,.003)),(.27,(.04,.018,.008)),(.46,(.075,.036,.014)),(.55,(.010,.006,.004)),(.62,(.52,.48,.44))):e=E.new(p);e.color=(*c,1)
    L(a.outputs['Fac'],r.inputs[0]);L(r.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.12;b.inputs['Specular IOR Level'].default_value=.28;return m
_pr2=lambda m:next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def skinmat(c,age=0.,fem=False):
    m=bpy.data.materials.new('SKIN');m.use_nodes=True;m['rv']=1;t=m.node_tree;b=_pr2(m);L=t.links.new;tc=t.nodes.new('ShaderNodeTexCoord');N_=lambda ty,**k:t.nodes.new(ty)
    def nz(s,d=8,r=.6):n=N_('ShaderNodeTexNoise');n.inputs['Scale'].default_value=s;n.inputs['Detail'].default_value=d;n.inputs['Roughness'].default_value=r;L(tc.outputs['Object'],n.inputs[0]);return n.outputs[0]
    def rg(x,a,b_,c_=0,d=1):q=N_('ShaderNodeMapRange');[setattr(q.inputs[i],'default_value',v) for i,v in((1,a),(2,b_),(3,c_),(4,d))];L(x,q.inputs[0]);return q.outputs[0]
    def mx(f,a,b_):
        q=N_('ShaderNodeMix');q.data_type='RGBA';L(f,q.inputs[0])
        for i,v in((6,a),(7,b_)):
            if hasattr(v,'node'):L(v,q.inputs[i])
            else:q.inputs[i].default_value=(*v,1)
        return q.outputs[2]
    a=lambda n:(lambda q:(setattr(q,'attribute_name',n),q.outputs['Fac'])[1])(N_('ShaderNodeAttribute'))
    col=mx(rg(nz(16),.35,.7),tuple(v*.72 for v in c),tuple(v*1.12 for v in c));col=mx(rg(nz(95,4),.55,.8,0,.35),col,tuple(v*.55 for v in c));col=mx(a('blush'),col,(min(1,c[0]*1.25),c[1]*.74,c[2]*.70));col=mx(a('lips'),col,(c[0]*(1.05 if fem else .85),c[1]*.52,c[2]*.55));col=mx(a('beardsh'),col,tuple(v*.35 for v in c));col=mx(a('lid'),col,tuple(v*.42 for v in c))
    L(col,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.46;b.inputs['Specular IOR Level'].default_value=.42;b.inputs['Subsurface Weight'].default_value=.22;b.inputs['Subsurface Radius'].default_value=(.012,.0045,.0022);b.inputs['Subsurface Scale'].default_value=1
    bp=N_('ShaderNodeBump');bp.inputs['Strength'].default_value=.3+age*.5;bp.inputs['Distance'].default_value=.0022;L(nz(130,6),bp.inputs['Height']);L(bp.outputs[0],b.inputs['Normal']);return m
def strandmat(col,ro=.42):
    m=bpy.data.materials.new('strand');m.use_nodes=True;m['rv']=1;t=m.node_tree;t.nodes.clear();e=t.nodes.new('ShaderNodeBsdfHairPrincipled');e.parametrization='COLOR';e.inputs['Color'].default_value=(*col,1);e.inputs['Roughness'].default_value=ro;e.inputs['Radial Roughness'].default_value=.45;o=t.nodes.new('ShaderNodeOutputMaterial');t.links.new(e.outputs[0],o.inputs[0]);return m
def strands(name,S,rad,m,tip=.3):
    n,K=S.shape[:2];h=bpy.data.hair_curves.new(name);h.add_curves([K]*n);h.position_data.foreach_set('vector',S.astype(np.float32).ravel());a=h.attributes.get('radius')or h.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',np.tile(np.linspace(rad,rad*tip,K),n).astype(np.float32));h.materials.append(m);o=bpy.data.objects.new(name,h);bpy.context.scene.collection.objects.link(o);return o
def scat(V,T,NN,n,rg,mask):
    T=T[mask[T].all(1)]
    if not len(T):return np.zeros((0,3)),np.zeros((0,3))
    A,B,C=V[T[:,0]],V[T[:,1]],V[T[:,2]];ar=np.linalg.norm(np.cross(B-A,C-A),axis=1);i=rg.choice(len(T),n,p=ar/ar.sum());r=rg.random((n,3));r/=r.sum(1,keepdims=True);return A[i]*r[:,:1]+B[i]*r[:,1:2]+C[i]*r[:,2:],NN[T[i,0]]
NW=(.91,.95);HS=(1.19,1.11,1.13)  # bodies a little slimmer, heads a little larger: x, up, depth
class Actor:
    def __init__(s,base,face={},hair=None,beard=None,brow=(.018,.011,.007),skin='olive',cols={},sc=1.,age=0.,seed=1,extra=(),hide=()):
        with bpy.data.libraries.load(str(Path(__file__).resolve().parent/'rigs3'/(base+'.blend'))) as (a,b):b.objects=list(a.objects)
        s.base=base;s.O={};s.r=None;C_=bpy.context.scene.collection;s.root=bpy.data.objects.new('act',None);C_.objects.link(s.root);s.fem=base=='lady'
        for o in b.objects:
            C_.objects.link(o);k=o.name.split('.')[0]
            if o.type=='ARMATURE':s.r=o
            else:s.O[k]=o
        for o in s.O.values():
            for m in o.modifiers:
                if m.type=='ARMATURE':m.object=s.r;m.show_viewport=m.show_render=True
        for o in list(s.O.values())+[s.r]:M=o.matrix_world.copy();o.parent=s.root;o.matrix_world=M
        for k_,o in s.O.items():
            if k_ in('robe','sc','veil','cloak','tunic','sheet') or (o.data.materials and o.data.materials[0] and o.data.materials[0].name.split('.')[0] in('robe','sc','veil','cloak')):
                d_=o.data;E=np.empty(len(d_.edges)*2,np.int64);d_.edges.foreach_get('vertices',E);E=E.reshape(-1,2);d_.calc_loop_triangles();le=np.empty(len(d_.loops),np.int64);d_.loops.foreach_get('edge_index',le);bd=E[np.bincount(le,minlength=len(E))==1]
                if len(bd):
                    P_=np.empty(len(d_.vertices)*3,np.float32);d_.vertices.foreach_get('co',P_);P_=P_.reshape(-1,3);ids=np.unique(bd);dg_=np.bincount(bd.ravel(),minlength=len(P_)).astype(np.float32)
                    # neighbours just inside follow along, so the cloth does not fold at the rim
                    al=np.concatenate([E,E[:,::-1]]);da=np.bincount(al[:,0],minlength=len(P_)).astype(np.float32);ring_=np.unique(al[np.isin(al[:,0],ids)][:,1]);ring_=ring_[~np.isin(ring_,ids)]
                    for _ in range(26):
                        S_=np.zeros_like(P_);np.add.at(S_,bd[:,0],P_[bd[:,1]]);np.add.at(S_,bd[:,1],P_[bd[:,0]]);P_[ids]=P_[ids]*.35+.65*S_[ids]/dg_[ids][:,None]
                    for _ in range(4):
                        S_=np.zeros_like(P_);np.add.at(S_,al[:,0],P_[al[:,1]]);P_[ring_]=P_[ring_]*.5+.5*S_[ring_]/da[ring_][:,None]
                    d_.vertices.foreach_set('co',P_.ravel());d_.update()
        if 'band' in s.O:
            # the cord lies on the outside of the scarf, close to it all the way round
            d_=s.O['band'].data;P_=np.empty(len(d_.vertices)*3,np.float32);d_.vertices.foreach_get('co',P_);P_=P_.reshape(-1,3);c_=P_.mean(0);Q=[]
            for k_ in('sheet','body'):
                if k_ in s.O:q_=np.empty(len(s.O[k_].data.vertices)*3,np.float32);s.O[k_].data.vertices.foreach_get('co',q_);Q.append(q_.reshape(-1,3))
            ang=lambda p:np.arctan2(p[:,1]-c_[1],p[:,0]-c_[0]);rad=lambda p:np.hypot(p[:,0]-c_[0],p[:,1]-c_[1]);nb=48;bi_=lambda p:((ang(p)/(2*math.pi)+1)%1*nb).astype(int)%nb
            b_=bi_(P_);zc=np.array([P_[b_==i,2].mean() if (b_==i).any() else c_[2] for i in range(nb)]);rc=np.array([(rad(P_[b_==i]).max()+rad(P_[b_==i]).min())/2 if (b_==i).any() else np.nan for i in range(nb)]);rc=np.where(np.isnan(rc),np.nanmean(rc),rc);Rs=np.zeros(nb)
            for q_ in Q:
                j_=bi_(q_);o_=(np.abs(q_[:,2]-zc[j_])<.016)&(rad(q_)<.17)
                for i in range(nb):
                    r_=rad(q_[o_&(j_==i)])
                    if len(r_):Rs[i]=max(Rs[i],np.percentile(r_,70))
            m_=Rs>=.05;Rs=np.where(m_,np.minimum(Rs,np.median(Rs[m_])*1.13),Rs)
            Rs=np.where(Rs<.05,rc,Rs);T3=np.concatenate([Rs,Rs,Rs]);T3=np.max([np.roll(T3,k) for k in(-1,0,1)],0)
            for _ in range(5):T3=np.maximum(T3*.0+(np.roll(T3,1)+2*T3+np.roll(T3,-1))/4,np.concatenate([Rs]*3)*.995)
            Rs=T3[nb:2*nb]+.0015;x_=(ang(P_)/(2*math.pi)+1)%1*nb-.5;i0=np.floor(x_).astype(int);f_=x_-i0;L_=lambda A:A[i0%nb]*(1-f_)+A[(i0+1)%nb]*f_
            rn=L_(Rs)+(rad(P_)-L_(rc))*.8;k_=rn/np.maximum(rad(P_),1e-4);P_[:,:2]=c_[:2]+(P_[:,:2]-c_[:2])*k_[:,None];d_.vertices.foreach_set('co',P_.ravel());d_.update()
        s.root.scale=(sc*NW[0],sc*NW[1],sc);s.sc=sc;s.rest=[];B=s.O['body'];me=B.data;s.n=len(me.vertices);bi=np.empty(s.n,np.int32);me.attributes['bi'].data.foreach_get('value',bi);s.ix=np.full(30000,-1);s.ix[bi]=np.arange(s.n);V=np.empty(s.n*3,np.float32);me.vertices.foreach_get('co',V);s.V=V.reshape(-1,3)
        ez=s.bone('eye.L').z;top=s.V[:,2].max()
        face={'E:height2-incr':.45,**face}
        for t,w in both(face).items():
            i,x=delta(t);j=s.ix[i];k=(j>=0);k&=s.V[np.maximum(j,0),2]>ez-.22;s.V[j[k]]+=x[k]*w
        s.eyes={}
        for q in 'LR':
            e=s.O['eye'+q];ei=np.empty(len(e.data.vertices),np.int32);e.data.attributes['bi'].data.foreach_get('value',ei);v=np.empty(len(ei)*3,np.float32);e.data.vertices.foreach_get('co',v);v=v.reshape(-1,3);mm=np.full(30000,-1);mm[ei]=np.arange(len(ei))
            for t,w in both(face).items():i,x=delta(t);j=mm[i];k=j>=0;v[j[k]]+=x[k]*w
            c=v.mean(0);d=v-c;R_=np.linalg.norm(d,axis=1).max();f=np.array([0,-1.,0]);ang=np.arccos(np.clip((d@f)/np.maximum(np.linalg.norm(d,axis=1),1e-6),-1,1));a=e.data.attributes.new('iris','FLOAT','POINT');a.data.foreach_set('value',np.clip(ang/1.0,0,1).astype(np.float32));e.data.vertices.foreach_set('co',(c+d*1.0).ravel());e.data.update();e.data.materials.clear();e.data.materials.append(eyemat());x=e.modifiers.new('s','SUBSURF');x.levels=x.render_levels=2;s.eyes[q]=c;s.er=R_
        s.head=(s.eyes['L']+s.eyes['R'])/2;H=s.head;P=s.V-H;ax=np.abs(P[:,0]);sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)
        nm={g.name:g.index for g in B.vertex_groups};lipg=[nm[k] for k in nm if k.startswith('oris')];lw=np.zeros(s.n);lid=np.zeros(s.n)
        for v in me.vertices:
            for g in v.groups:
                if g.group in lipg:lw[v.index]+=g.weight
        fr=P[:,1]<.03;s.mz=(P[(lw>.6)&fr][:,2].mean() if ((lw>.6)&fr).any() else -.075);s.my=P[(lw>.6)&fr][:,1].min();lip=np.exp(-((P[:,2]-s.mz)/.0085)**2-((ax)/.021)**2)*(P[:,1]<s.my+.022);at=lambda n,v:me.attributes.new(n,'FLOAT','POINT').data.foreach_set('value',v.astype(np.float32))
        at('lips',np.clip(lip*1.3,0,.85));at('blush',np.clip(np.exp(-((ax-.043)/.018)**2-((P[:,2]+.036)/.018)**2)*.55+np.exp(-(ax/.012)**2-((P[:,2]+.040)/.013)**2)*.5,0,.6)*(P[:,1]<.02))
        for q in 'LR':d=np.linalg.norm(s.V-s.eyes[q],axis=1);lid=np.maximum(lid,sm(d,s.er*1.42,s.er*1.02)*.8)
        at('lid',lid);me.calc_loop_triangles();T=np.empty(len(me.loop_triangles)*3,np.int32);me.loop_triangles.foreach_get('vertices',T);T=T.reshape(-1,3);me.vertices.foreach_set('co',s.V.ravel());me.update();NN=np.empty(s.n*3,np.float32);me.vertices.foreach_get('normal',NN);NN=NN.reshape(-1,3);rg=np.random.default_rng(seed);s.st=[]
        chin=P[(ax<.02)&(P[:,1]<-.0)&(P[:,2]<s.mz)&(P[:,2]>s.mz-.075)&(NN[:,1]<-.3)][:,2].min();s.chin=chin;bs=np.zeros(s.n)
        if beard:
            L,dens,col=beard[:3];cu=beard[3] if len(beard)>3 else .5
            mo=(P[:,2]<s.mz+.0205)&(P[:,2]>s.mz+.0075)&(ax<.034)&(P[:,1]<s.my+.03);jl=(P[:,2]<s.mz-.010)&(P[:,2]>chin-.022)&(P[:,1]<.050)&(NN[:,2]<.6);side=(ax>.040)&(P[:,2]<s.mz+.030-np.clip((.075-ax),0,.05)*.5+np.clip(P[:,1]-.0,0,.06)*.9)&(P[:,2]>chin-.01)&(P[:,1]<.062)&(P[:,1]>-.05);lipz=(np.abs(P[:,2]-s.mz)<.0075)&(ax<.024);M1=(mo)&~lipz;M2=(jl|side|((ax>.0245)&(ax<.050)&(np.abs(P[:,2]-s.mz+.002)<.017)&(P[:,1]<.0)))&~lipz;bs=(M1|M2)*.55
            for mk,LL,n_,bn in((M2,L,int(9000*dens),'head'),(M1,min(L*.4,.0088),int(900*dens),'head')):
                p,q=scat(s.V,T,NN,n_,rg,mk)
                if not len(p):continue
                K=9;x=p-q*.002;W=[x];ll=LL*rg.uniform(.65,1.1,len(p))*(1+.5*np.clip((-(p-H)[:,1]-.03)/.05,0,1))*np.where((np.abs((p-H)[:,0])>.0245)&(np.abs((p-H)[:,2]-s.mz)<.020),.38,1);cl=np.array([mns.noise_vector(Vector(v)*55)[:] for v in p]);d=q*.75+np.array([0,-.10,-.55]);ph=cl[:,0]*9
                if mk is M1:d=q*.12+np.stack([np.sign(p[:,0]-H[0])*.9,0*ph-.02,0*ph-.62],1)
                for k in range(1,K):
                    d=d/np.linalg.norm(d,axis=1,keepdims=True);d=d*.70+np.array([0,-.04,-1.])*.30+cl*.10;w=cu*.36*np.stack([np.sin(ph+k*1.0),np.cos(ph+k*1.0)*.6,0*ph],1);x=x+(d+w)*(ll/K)[:,None];y=x-H;in_=(y[:,2]>chin)&(np.linalg.norm(y/np.array([.074,.105,.12]),axis=1)<.96);x[in_]+=q[in_]*.004
                    if mk is M1:x[:,1]=np.maximum(x[:,1],p[:,1]-.0030)
                    W.append(x.copy())
                s.fix(strands('beard',np.stack(W,1),.00062,strandmat(col,.5)),bn)
        at('beardsh',bs)
        if brow:
            for sd,q in((1,'L'),(-1,'R')):
                e=s.eyes[q]-H;n_=330;u=rg.random(n_);bx=e[0]+sd*(-.020+.046*u);bz=e[2]+.0215+.0065*np.sin(u*2.4)-.004*u+rg.normal(0,.0015,n_)*(1.2-.6*u);I=np.where((NN[:,1]<-.2)&(P[:,2]>.004)&(P[:,2]<.05)&(ax<.07))[0];from_=s.V[I]-H;j=[int(np.argmin((from_[:,0]-a)**2+(from_[:,2]-b)**2)) for a,b in zip(bx,bz)];y=from_[j][:,1];p=np.stack([bx,y-.0012,bz],1)+H;d=np.stack([sd*np.full(n_,.9),np.full(n_,-.18),.55-1.0*u],1);d/=np.linalg.norm(d,axis=1,keepdims=True);l=rg.uniform(.007,.011,n_);s.fix(strands('brow',np.stack([p+d*(l*k/3)[:,None]-np.array([0,.0004,0])*k for k in range(4)],1),.00025,strandmat(brow,.5)),'head')
                # lashes along the upper lid
                a=np.linspace(-1.05,1.05,46);c=s.eyes[q];p=np.stack([c[0]+np.sin(a)*s.er*1.03,c[1]-np.cos(a)*s.er*1.03,c[2]+.0045*np.cos(a)+.0008],1);d=np.stack([np.sin(a)*.6,-np.cos(a),0*a+.45],1);s.fix(strands('lash',np.stack([p+d*.0024*k for k in range(4)],1),.00030,strandmat((.008,.006,.005),.4)),'head')
        if hair:
            L,n_,cu,col=hair[:4];par=hair[4] if len(hair)>4 else .0;back=hair[5] if len(hair)>5 else 0
            hl=.052+.010*np.cos(ax/.03);mk=((P[:,2]>hl)&(P[:,1]<.02))|((P[:,1]>=.02)&(P[:,2]>-.062+.0*ax)&(ax<.2))|((ax>.062)&(P[:,2]>-.004)&(P[:,1]>-.012)&(P[:,1]<.03));mk&=P[:,2]>-.075
            if base in('head','lady') and 'sheet' not in hide:mk&=(P[:,2]<.082)&(P[:,1]<.05);L=min(L,.034)
            p,q=scat(s.V,T,NN,n_,rg,mk);K=14;cr=H+np.array([par*.02,.055,.115]);rd=p-cr;rd-=q*(rd*q).sum(1)[:,None];rd/=np.maximum(np.linalg.norm(rd,axis=1,keepdims=True),1e-6);fr_=np.clip((-(p-H)[:,1]+.02)/.07,0,1)[:,None];rd=rd*(1-.75*fr_)+fr_*np.stack([np.sign(p[:,0]-H[0]-par*.02)*.85,0*p[:,0]+.55,0*p[:,0]-.1],1);cl=np.array([mns.noise_vector(Vector(v)*24)[:] for v in p]);ph=np.arctan2(cl[:,1],cl[:,0])*2+cl[:,2]*3;x=p-q*.002;W=[x.copy()];d=rd+q*(.32 if L<.08 else .22);ll=L*rg.uniform(.75,1.1,len(p));kc=H+np.array([0,.050,.028])
            for k in range(1,K):
                t=k/K;d=d/np.linalg.norm(d,axis=1,keepdims=True);d=d*.76+np.array([0,.06+back,-1.])*.24+cl*.07;w=cu*.36*np.stack([np.sin(ph+t*11),np.cos(ph+t*11),0*ph],1)*min(1,t*2.2);x=x+(d+w)*(ll/K)[:,None];y=x-kc;rr=np.linalg.norm(y/np.array([.088,.108,.112]),axis=1);x=np.where((rr<1)[:,None],kc+y/np.maximum(rr,1e-3)[:,None],x)
                y=x-H;f_=(y[:,1]<.030)&(np.abs(y[:,0])<.098)&(y[:,2]<(.066 if L>.15 else .050))&(y[:,2]>-.24);sg=np.sign(y[f_,0]-par*.02);x[f_,0]+=(sg*np.maximum(.080,np.abs(y[f_,0]))-y[f_,0])*.45;x[f_,1]+=np.minimum(.016,.034-y[f_,1]);y=x-H;l_=y[:,2]<.02;x[l_,0]-=(np.sign(y[l_,0])*np.maximum(np.abs(y[l_,0])-.100,0))*.7;W.append(x.copy())
            s.fix(strands('hairs',np.stack(W,1),.00085,strandmat(col,.42)),'head')
        s.skin=skinmat(SKIN[skin] if isinstance(skin,str) else skin,age,s.fem);me.materials.clear();me.materials.append(s.skin);x=B.modifiers.new('s','SUBSURF');x.levels=x.render_levels=1;me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
        for k,o in s.O.items():
            for i,m in enumerate(o.data.materials):
                n=m.name.split('.')[0] if m else ''
                if n in('robe','sc','veil','cloak','band','lea') and n not in cols and 0:pass
                if n in cols:
                    c=cols[n];o.data.materials[i]=c if not isinstance(c,(str,tuple)) else mat(n,HUES[c] if isinstance(c,str) else c,.95,tuple(v*.62 for v in (HUES[c] if isinstance(c,str) else c)),.45,45)
            if k in hide:o.hide_render=True
        for q in s.r.pose.bones:q.rotation_mode='QUATERNION'
        for f,a in extra:s.attach(f,a)
        s.F0=s.feet();s.face('calm')
    def bone(s,b,t=0):p=s.r.data.bones[b];return p.head_local.lerp(p.tail_local,t).copy()
    def feet(s):bpy.context.view_layer.update();return min((s.r.pose.bones[b].tail).z for b in('foot.L','foot.R'))
    def fix(s,o,bn):o.parent=s.r;o.parent_type='BONE';o.parent_bone=bn;bpy.context.view_layer.update();o.matrix_world=s.root.matrix_world.copy();s.st.append(o)
    def attach(s,file,names):
        """a crown, a headdress: borrowed from the first cast, set on this head"""
        with bpy.data.libraries.load('/home/claude/b3d/rigs/%s.blend'%file) as (a,b):b.objects=[n for n in a.objects if n.split('.')[0] in names or n in('body',)]
        ref=next(o for o in b.objects if o.name.split('.')[0]=='body');z0=max(v.co.z for v in ref.data.vertices);y0=np.mean([v.co.y for v in ref.data.vertices if v.co.z>z0-.05]);hz=s.V[:,2].max();hy=s.V[s.V[:,2]>hz-.05][:,1].mean()
        for o in b.objects:
            if o is ref:continue
            o.modifiers.clear();bpy.context.scene.collection.objects.link(o);o.data.transform(Matrix.Translation((0,hy-y0,hz-z0-(-.002 if s.fem else .012))));o.matrix_world=Matrix.Identity(4);s.fix(o,'head')
    def face(s,f,mouth=0.,blink=0.,more={}):
        """a feeling, how far the mouth is open for speech, a blink"""
        V=s.V.copy();w={}
        for n,a in (f.items() if isinstance(f,dict) else ((f,1.),)):
            for k,v in both(FEEL[n]).items():w[k]=w.get(k,0)+v*a
        for k,v in both(more).items():w[k]=w.get(k,0)+v
        w['mouth-open']=min(1.1,w.get('mouth-open',0)+mouth)
        for q in('eye-left-closure','eye-right-closure'):w[q]=min(1,w.get(q,0)+blink)
        for t,a in w.items():
            if abs(a)>.01:i,x=delta(t);j=s.ix[i];k=j>=0;V[j[k]]+=x[k]*a
        s.O['body'].data.vertices.foreach_set('co',V.ravel());s.O['body'].data.update()
    def zero(s):
        for p in s.r.pose.bones:p.matrix_basis.identity()
        s.r.pose.bones['head'].scale=HS
        bpy.context.view_layer.update()
    def R(s,b,ax,d):
        if abs(d)>.05:rot_l(s.r,b,ax,d)
    def at(s,x,y,yaw,dz=0,pitch=0,roll=0):s.root.matrix_world=Matrix.Translation((x,y,dz*s.sc))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pitch),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Diagonal((s.sc*NW[0],s.sc*NW[1],s.sc,1))
    def hand(s,q='R'):bpy.context.view_layer.update();return s.r.matrix_world@s.r.pose.bones['finger3-1.'+q].head
def rot_l(r,bone,axis,deg):
    """turn a bone about one of the figure's own axes, through its head"""
    pb=r.pose.bones[bone];bpy.context.view_layer.update();h=pb.head.copy();pb.matrix=Matrix.Translation(h)@Matrix.Rotation(math.radians(deg),4,axis)@Matrix.Translation(-h)@pb.matrix;bpy.context.view_layer.update()

def stripes(c1,c2,k=40,ax='Z',name='sc',warp=.4):
    """woven bands of colour"""
    m=mat(name,c1,.9);m['rv']=1;t=m.node_tree;L=t.links.new;b=_pr2(m);tc=t.nodes.new('ShaderNodeTexCoord');w=t.nodes.new('ShaderNodeTexWave');w.bands_direction=ax;w.inputs['Scale'].default_value=k/6.283;w.inputs['Distortion'].default_value=warp;w.inputs['Detail'].default_value=2;L(tc.outputs['Object'],w.inputs['Vector']);r=t.nodes.new('ShaderNodeValToRGB');r.color_ramp.interpolation='CONSTANT' if len(c2)>3 or not isinstance(c2[0],float) else 'EASE';C_=[c1]+([c2] if isinstance(c2[0],float) else list(c2));E=r.color_ramp.elements
    while len(E)<len(C_):E.new(.5)
    for i,(e,c) in enumerate(zip(E,C_)):e.position=i/len(C_);e.color=(*c,1)
    r.color_ramp.interpolation='CONSTANT';L(w.outputs[1],r.inputs[0]);n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=60;L(tc.outputs['Object'],n.inputs[0]);mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.05;L(n.outputs[0],mr.inputs[0]);x=t.nodes.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L(r.outputs[0],x.inputs[6]);cb=t.nodes.new('ShaderNodeCombineColor');[L(mr.outputs[0],cb.inputs[i]) for i in range(3)];L(cb.outputs[0],x.inputs[7]);L(x.outputs[2],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.9;b.inputs['Sheen Weight'].default_value=.2;return m
def coat():
    """the coat of many colours"""
    return stripes((.42,.05,.04),((.60,.36,.08),(.08,.20,.36),(.70,.62,.46),(.14,.26,.10),(.36,.06,.24),(.62,.24,.06)),22,'X','robe',3.2)
def goldmat(n='gold'):
    m=mat(n,(.80,.52,.16),.28);_pr2(m).inputs['Metallic'].default_value=.9;return m
