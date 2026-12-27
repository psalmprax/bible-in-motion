# R6 Genesis cinematic: actual 3D research prototype

R6 replaces the R5 foreground of coarse leaves and straight trees with a multi-layered, recursively branched oak woodland, individual grass blades, fine articulated fern leaflets, anisotropically textured bark, true participating-medium mist, muted dawn rim light and the original source rig's asymmetrical hand/neck posing.

The restored source rig is from the existing project/R4 research work. The tree architecture is based on the user's own repository `source/rv/places.py::tree`, adapted to use a denser small-scale canopy, visible roots, detailed material variation and realistic spacing. No external images, models, generative video or soundtrack are used. The eight newly restored MakeHuman expression morph targets are verified upstream CC0 assets; see `expression/MANIFEST.json` and `expression/UPSTREAM-LICENSE.txt`. R6 uses the original rig's face target mechanism with the expression-shape mesh applied before hair and facial detail creation. These targets are not newly invented morph data.

## Reproduce

From repository root using the bundled R4 rig and dependencies:

```bash
blender -b --factory-startup --python research/r6/genesis/eden_r6.py -- research/r6/genesis/hero 540 720 96 1 24 24
```

The shot uses one actual camera, mesh geometry, bones, depth-of-field and a volume; no painted still animation or zoom masquerading as 3D.

## Propagation: production recipe

1. **Scene layout:** stage actors before foliage. Reserve a camera/actor sight corridor and render a low-cost occlusion pass first. The first R6 test uncovered real branch occlusion; moving trees behind the actor fixed it. Reuse 3 source tree meshes across 12 placements rather than duplicate all leaf geometry.
2. **Vegetation:** use small, thin leaf geometry with translucency, layered plant scales, curved branching, root transitions and detailed bark. Do not scatter large isolated foliage cards in the air as in R5.
3. **Light:** warm back/rim, soft cool fill, controlled atmospheric scattering, AgX filmic transform, camera focus at eyes. Keep the primary action visibly high-contrast. Lower density after high haze prototype.
4. **Actor:** create expressions from verified compatible morph targets; freeze expressions before face/hair geometry construction. Use natural asymmetry and an action-related pose; use source rig helpers rather than unnaturally spread arms. Preserve grounded character measurements for wide shots (use the separate tested foot-lock research helper for planted phases).
5. **Preview discipline:** render final high-sample still first; review actual pixels including eye focus, skin, hands, clothing contact and actor occlusion. Only after visual approval, render all motion frames and run decode/count checks.
6. **Production gate:** do not replace web scenes until animation has been exported/tested through the real browser pipeline, independently visually reviewed, checked for contact and deformation, and evaluated against existing scenes. This study is offline.

## Limitations

This is a genuine 3D render and meaningful design-development study, not verified photorealistic movie VFX. Current limitations include reconstructed character topology/robe, facial skin and hair quality, lack of full cloth simulation and lip sync, no live-action texture capture, no GPU denoising, no physically captured actor performance, and no integration into current web entrypoint. Rendered motion (if delivered) is low-resolution CPU preview.

## Optional photogrammetry-material branch

The downloadable Poly Haven scans in `pbr/` are separate from the first hero. Six 1K JPG diffuse/roughness/displacement maps (forest floor and Jolcham Oak Bark 01) were downloaded from official API URLs, verified against official byte lengths/MD5, pinned also by SHA256, and sourced under Poly Haven's CC0 license: https://polyhaven.com/license. See `pbr/MANIFEST.json`. The reusable `scanned_materials.py` uses triplanar box projection and height-map bump. To try the variant:

```bash
blender -b --factory-startup --python research/r6/genesis/eden_r6.py -- research/r6/genesis/scans-test 360 480 36 1 24 24 scans
```
