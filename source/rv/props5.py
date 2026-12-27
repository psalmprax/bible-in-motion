import sys
_t=open('props2.py').read();exec(_t[:_t.index("if which=='donkey':")])
w=which
if w in('tombdoor','rollstone'):
    a=_t.index("if which=='tomb':");b=_t.index("if which=='scroll':");c=_t[a:b].replace("if which=='tomb':","if 1:")
    if w=='tombdoor':
        i=c.index("    bpy.ops.mesh.primitive_cylinder_add");j=c.index("    box((-.15,.15,.18)");c=c[:i]+c[j:]
        exec(c)
        for q in bpy.data.objects:
            if q.name.startswith('glow'):pass
    else:
        d=ell('ds',(0,0,.72),(.72,.34,.72),stone,None,6);apply(d)
        for v in d.data.vertices:v.co.y=max(-.12,min(.12,v.co.y))
        rock(d,.10,.30,8,'CLOUDS');rock(d,.035,.07,3,'CLOUDS')
        for q,k in((.56,.016),(.16,.02)):bpy.ops.mesh.primitive_torus_add(major_radius=q,minor_radius=k,location=(0,-.125,.72),rotation=(math.pi/2,0,0),major_segments=64);bpy.context.object.data.materials.append(mat('gv',(.30,.24,.17),.95))
        cam=(0,.72,1.55)
if w=='israel':
    A=load('soldier');C2=lambda n,c:mat(n,c,.95,tuple(q*.62 for q in c),.45,45);mp={'robe':C2('b1',(.09,.15,.34)),'shd':C2('b2',(.26,.14,.06)),'cr':C2('b3',(.07,.14,.36))}
    for o in A:
        for i,m in enumerate(o.data.materials):
            for k in mp:
                if m and m.name.split('.')[0]==k:o.data.materials[i]=mp[k]
    for x,y,yaw in((-.95,.1,-35),(.05,-.25,-28),(1.0,.15,-40)):put(A,(x,y,0),yaw,1)
    cam=(.05,1.22,3.1)
camera(*cam);render(w+'.png',int(sys.argv[2]) if len(sys.argv)>2 else 32)
