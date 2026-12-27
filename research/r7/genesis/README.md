# Genesis R7: close cinematic character and render pipeline

R7 focuses on actual human feature geometry, physically informed gaze, a restrained expression, fine strand hair, cinematic lighting and guide-aware CPU denoising. It is an offline genuine Blender scene with the existing restored source rig, not a 2D AI image or a browser production deployment.

## Verified changes

- Each original 72-vertex eye replaced with a 6,240-vertex/6,144-face polar eyeball mesh (approximately 11.8 mm iris diameter), radial iris/limbal-ring material, sclera, subtle outer vascular variation and gentle corneal bulge/clear coat approximation.
- Binocular gaze from evaluated geometry (actual optical-axis poles in world coordinates) to one shared scene target, solved on original skeletal eye bones. Per-eye angular residual retained in `hero/gaze_geometry.json`.
- Ten upstream MakeHuman CC0 expression targets independently checked against exact original Git blob ids; source manifest and license preserved. Restricted eyebrow, mouth and eyelid action before strand generation.
- Reduced painted beard mask, increased fine groom density relative to R6, varied skin albedo microdetail and restrained specularity/SSS. Existing photographed MakeHuman skin still limited in true detail.
- Existing R6 verified Poly Haven scanned ground/bark assets used. Camera close-up with eyes in focus, controlled directional gold rim, cooler fill, deep wooded backdrop.
- Actual unfiltered Cycles float EXR beauty/albedo/normal passes, Open Image Denoise RT filter on CPU. OIDN v2.5.1 official Linux release, downloaded and verified against GitHub release SHA256. Apache-2.0 license and installer included. PFM conversion preserves scene-linear data; AgX display is applied once at output.

## Reproduce

From repository root, with bundled R4 rig and R6 physical scan textures:

```bash
bash research/r7/genesis/denoiser/install.sh
blender -b --factory-startup --python research/r7/genesis/eden_r7.py -- research/r7/genesis/hero 640 832 48 1 24 24
bash research/r7/genesis/denoise.sh research/r7/genesis/hero
```

The raw and denoised PNGs derive from one matched render, not different cameras or settings. Scene-linear PFM files and EXRs were retained locally for verification; the repository contains reproducible source and decoded PNGs. The rendered motion is not requested in this character-focused study and no new motion clip is claimed.

## Additional reusable skin-detail layer (separate from hero)

The official Blender Studio training attachment from Kent Trammell (CG Cookie) was downloaded, explicitly CC0 under the attachment metadata. It includes pores/wrinkles stamps and bundled public-domain PDF. See `skin-stamps/MANIFEST.json`. Three 512×512 periodic 16-bit height tiles are derived from central stamp regions by subtracting low-frequency stamp falloff and wrapping edge blends; shared opposite edges match exactly. `skin_microdetail.py` layers low-amplitude physical-scale detail non-destructively onto existing skin normals. It is an asset/tool addition, not part of the hero rendered before download.

## Honest limits and next work

The synthetic model still exhibits mannequin-like skin structure and stylized head proportions. Only the eye geometry, pose/gaze math and CPU denoise are objectively verified; subjective visual score is not a scientific measurement. A real production-quality facial model would need higher-resolution identity-specific albedo, sculpted tertiary anatomy, strand groom and physically modeled eyelid/cornea boundaries, precise expressive rig, lip/skin rig validation, physically justified cloth and integration with the actual browser playback pipeline. Do not equate render smoothness with photorealism.

### Clean-shaven matched camera / licensed pore variant

The `eden_r7_clean.py` variant removes the weak patchy beard geometry and old painted beard mask, and layers the verified CG Cookie/Blender Studio CC0 pore-height tiles through the tested `skin_microdetail.add_skin_microdetail` function. It uses the same camera, stage, gaze and lights as the main hero. This is a separate 480×624/32-spp test, not a fully equal-resolution controlled visual study.

```bash
blender -b --factory-startup --python research/r7/genesis/eden_r7_clean.py -- research/r7/genesis/clean 480 624 32 1 24 24
bash research/r7/genesis/denoise.sh research/r7/genesis/clean
```

The standalone `microdetail_test.py` renders a matched pair of small material spheres. It verifies both CC0 pore textures are read and combined with an existing normal layer. It does not establish a visually human result.
