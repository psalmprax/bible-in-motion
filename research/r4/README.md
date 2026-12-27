# Bible-in-Motion R4 source restoration & cinematic prototypes
This is a private research package, **not an app replacement**. Keep R2 as default. The verified 3D rig provides a starting point for individualized characters and performances; it is not a finished production asset. The 557-row review is in scene-review.csv.

## Reproduce the actual renders
Requires Blender 4.3.2 (CPU Cycles works; OpenImageDenoise unavailable on tested build). From this package root:
```sh
blender -b --factory-startup --python renderer/noah_cinematic.py -- "$PWD/out-noah" 96 540 960 1
blender -b --factory-startup --python renderer/noah_cinematic.py -- "$PWD/out-motion" 20 270 480 36 .0416666667
(cd rig-rebuild && blender -b --factory-startup --python cast3.py -- man)
blender -b rig-rebuild/rigs3/man.blend --python rig-rebuild/verify_rig.py -- "$PWD/rig-receipt.json"
blender -b --factory-startup --python rig-rebuild/portrait_rebuilt.py -- "$PWD/out-portrait.png"
```
The rig reconstruction takes longer than the rendered frame because the original user source simulates cloth and weights. The package includes a verified rig file for direct inspection. The path portability edits were compile-checked, the actual rig build and renders ran against equivalent absolute-path adapters; a full fresh rebuild on another machine was not performed. Other user source routes with legacy hardcoded dependencies still require migration.

CC0 MakeHuman and MPFB selected dependencies were pinned to GitHub commits and bundled with receipts. The texture photos came from the user's archive, which credits MakeHuman CC0 skin assets. No audio or video-model dependencies.

Optional sky studies used these verified public Poly Haven CC0 assets; the EXRs are intentionally not bundled:
- https://dl.polyhaven.org/file/ph-assets/HDRIs/exr/4k/kloppenheim_07_puresky_4k.exr SHA256 0d92be1018104c457a444e54e06bb4c86403d0ba1d21668b15a3cf941b5dc743.
- https://dl.polyhaven.org/file/ph-assets/HDRIs/exr/2k/kloppenheim_06_puresky_2k.exr SHA256 5c294abec27d49c33f784182bf1e92f4a1a4b4895b51cdbac50b07dde47de063.
To try a downloaded HDRI, pass it after the interval as the seventh script argument. The current review selected the procedural sky for this storm rather than promoting either softer photographed sky. No final art-quality claim.

## Evidence
- All 557 R2 thumbnails reviewed; prior complete render receipts were shipped in R2/R3. scene-review.csv, scene-review-summary.json cover every entry.
- rig-receipt.json is an independent skeletal pose response check on the restored file.
- renders-v2/noah-0000.png is the initial 720x1280 scene geometry study, and renders-v3/v4 are deliberately rejected alternate skies.
- portraits/source-rig-portrait-v2.png is the reconstructed source rig with the project's more detailed skin/hair/beard/linen material methods.
- The previous two scratch portraits were rejected because they failed visual quality; included for reproducibility of the negative results, not proposed final characters.

Motion verification: 36 distinct actual Cycles renders at 24 fps (1.5 s, 270×480, 20 samples), no generated/interpolated frames, no audio. `Noah-R4-3D-motion-study.mp4` demonstrates time-driven ocean/boat/camera geometry. It is intentionally low resolution and visibly noisy because the CPU build lacks OIDN; **not** a production cinematic clip. Motion receipt in motion-receipt.json.
