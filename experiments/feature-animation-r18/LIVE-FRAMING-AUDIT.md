# Bible-in-Motion close-shot staging candidate

Exact parent: PR #2, 59b5c0078f7cea7d3844c7b4c140994ac7526bd8; renderer blob 242bb93ac19210fe78e21508af4d5655ca371fa5.
The renderer previously positioned an authored cut-waist close actor bottom at 85% of the frame (90% bare), visibly creating a floating torso. The correction moves eligible waist crops below the frame and uses a restrained camera enlargement, preserving the whole lateral actor extent. It admits a close shot only when the entire authored zoom trajectory retains side margin, stays in the upper half, and limits top displacement; wide groups, low crop silhouettes, pilot modes and full-body shots retain the previous path. No new or altered actor, background, narration, title, scene timing or music assets.

544 composite routes: 365 close-actor scenes in 45 atlas families; catalogue geometry eligibility is viewport-specific:
- 390×844: 164 standard; 207 bare;
- 430×764: 251 standard; 308 bare;
- 1000×700: 350 standard; 360 bare.

Those are deterministic renderer surface sizes, not claims about the application viewport or device performance.
204 matched original/candidate frames across 17 held-out actor-family routes, 3 widths, 2 bare modes and 2 times. 114 eligible frame exits verified, 90 unchanged controls bit-identical. Includes calm and animated frame tests. Actual source castOf, loadShot, sampleMotion, blendPose and CinemaR16 drawComposite functions executed with genuine existing atlas and plate assets through native Skia Canvas2D. No new Chromium or Android rendering claim.

Four second silent motion comparison: original vs reframed Cain and Elijah, 48 frames, 780×806, 12 fps; no audio stream. The camera/framing issue is visibly resolved for eligible examples. The original character meshes/textures remain synthetic and the pre-rendered Genesis movie files are unchanged. This is not a Disney-quality or 9.9 claim.

Patch applies cleanly to the exact parent renderer source. Browser/Android and subjective user-side assessment are still required before promotion. No repository edits/push were made.

## Existing movie audit (not changed)
Silent extracted frame contact sheet documents the three actual video files: R15 Genesis Creation (540×960, 24 fps, 39 sec), R14 coastline matte (540×960, 24 fps, 5 sec), early R14 coastline model (360×640, 15 fps, 2 sec). The R15 atmospheric plates are attractive but predominantly matte imagery and distant humans; R14 matte uses a repeated coastline composition, and the early rough 3D terrain is visibly low detail. A feature-animation production quality target requires coherent modeled/rigged characters, shot-to-shot continuity, layered world geometry and camera blocking, physically styled lighting/materials, and full-sequence render/review; this renderer reframing alone cannot meet that target.
