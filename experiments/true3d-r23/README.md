# Bible-in-Motion R23 genuine 3D research increment
The R22 color pass was rejected. This increment changes the actual 3D set and camera composition. The original 31-bone native dove rig is reused rather than making 2D layers; new cliff, foliage, river/ocean, clouds, and camera are built in Blender. Existing R20 2.5D remains a visual reference only; no raster backdrop in the scene.

## Reproduction
1. Run Blender 4.3 with build_r23.py (full scene and existing R21 dove rig).
2. Run lagoon_r23.py from Eden-R23-Depth-of-Dawn.blend.
3. Run final_art_r23.py from Eden-R23-Lagoon.blend.
4. Run cinematic_r23.py from Eden-R23-Final-3D.blend.
5. Run camera_finish.py from Eden-R23-Cinematic-3D.blend.
6. Run verify_r23.py on Eden-R23-Flight-Final.blend. Render using render_r23.py, frames 1–48 at 24 fps. Encode with encode_r23.sh.

The rejected alternate composition and open-ocean Golden Hour design are kept as research alternatives; the latter uses spectral ocean geometry and spatial cloud density volumes. Still renders are clearly separate from the animated lagoon pilot.

## Scope
One two-second fully 3D pilot, not a reconstruction of 557 scenes. Camera/rig, planted foliage roots, and sampled water mesh displacement checks are recorded. No full fluid simulation, studio-grade asset library, feather grooming, production denoiser or off-device GPU rendering demonstrated. No audio.
