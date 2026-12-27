import sys
N=sys.argv[1];sys.argv=['x',N]
f='props2.py' if N=='dove' else 'props3.py';s=open(f).read();s=s[:s.index("if cam:camera(*cam)") if N=='dove' else s.index("which=w\nif cam:camera(*cam)")];exec(s)
F=[o for o in bpy.data.objects if o.name.split('.')[0]=='f' and o.type=='MESH'][:42];W=[(F[:21],-1),(F[21:42],1)];S=[o.matrix_world.copy() for o in F]
camera(*cam);light();S_=bpy.context.scene;S_.render.resolution_x=640;S_.render.resolution_y=640;S_.camera.data.ortho_scale*=1.25
for i in range(8):
    u=i/8*2*math.pi;a=62-58*math.cos(u)
    for L,sd in W:
        for o in L:
            c=Vector((0,.10*sd,.06));o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(math.radians(-sd*a),4,'X')@Matrix.Rotation(math.radians(10*math.sin(u)),4,'Y')@Matrix.Translation(-c)@S[F.index(o)]
    render('/home/claude/b3d/frames/%s_fly_%02d.png'%(N,i),10)
print('frames 8')
