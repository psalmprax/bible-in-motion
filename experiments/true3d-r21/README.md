# R21 genuine Blender 3D flight study

User explicitly requested genuine 3D, rather than the previous 2.5D Genesis film.
This optional proof-of-concept is an actual animated Blender scene: geometry,
materials, modeled water, 27 evaluated stream/cascade meshes, rooted foliage,
scene lighting, a keyframed 3D camera, and independently imported native
dove skeleton. The editable compressed Blender file is
`Eden-Flight-R21-Final-Clearance.blend`. The source scripts build the environment,
append the rig, replace canopy outer surfaces with actual curved leaf geometry,
and correct the camera path. Original 557 scenes and R15 full film remain intact.

The 31-bone original dove rig contains 100 weighted meshes and 14,660 vertices;
the append test transforms 58,640 evaluated vertices across four placed samples
within 3.58e-7 world-space error. All 48 standalone animation frames are rendered
in Blender; no raster image textures or character cards. Shoulder/elbow/wrist
articulation and feathers visibly deform. Actual camera/geometry proofs are retained
in the receipts. In the combined environment, 119 rigid-object transforms and
670 rooted foliage positions are byte-identical across four sampled frames while
the 27 real water meshes change their evaluated vertex coordinates.

The scene is a stylized **genuine 3D research prototype**, not a feature-studio
quality claim. It is not a full 3D Genesis chapter, fluid-dynamics simulator,
complete human-character acting system, or 557-scene redesign. The previous
39-second R20 2.5D comparison film is preserved in the user evidence archive,
not substituted for this 3D proof. No sound or third-party movie assets.

Build path:
1. `blender -b -P build_dove_rig.py` (see IMPORT.md for rig contract).
2. `blender -b -P eden_stream_3d.py -- --still`.
3. `blender -b -P flight_scene.py -- --still`.
4. `blender -b -P refine_foliage_take.py`.
5. `blender -b Eden-Flight-R21-Final.blend -P fix_camera_clearance.py`.
6. Open the final compressed .blend, run `blender -b Eden-Flight-R21-Final-Clearance.blend -P render_clearance_take.py -a`.
The supplied genuine 3D character and final editable .blend are also directly reusable.

Final combined take: 48 distinct decoded frames from 48 individually rendered
Blender PNGs (360×640, 24fps, 2 seconds, silent), encoded H.264 with modest
spatiotemporal noise reduction only (no interpolated frames). The rejected
camera-overlap take was revised and the final all-frame projected sampled
vertex and body-ray clearance checks passed; minimum sampled frame margin
2.4358%. Actual output SHA256 8c6319b7c123698eaf83afaaf5f5bb5b3af12a83795a48b9a6003644e7e13e4a.
The film is included at `real-view/films/eden-flight-r21.mp4` and linked from the
existing Genesis film player via a distinct "3D flight study" link. All original
film IDs and 565 catalogue routes remain; the new study is separately accessible.
