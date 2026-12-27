# R7 cinematic engineering: fabric, face, and render quality

Retain R6 and all live scenes. R7 is research only, not a 9.9/10 film-quality rating. The first R7 Genesis portrait is a different camera/actor study; measured technical improvements should not be confused with artistic superiority.

## Physically simulated garment secondary motion

- Reuse the restored 25,375-vertex robe and original armature skinning. Collapse the fixed rest mesh once to a 3,218-vertex proxy (87.3% fewer simulation vertices). Guide the upper garment with weighted pins; simulate the loose skirt against the moving body and floor with finite cloth stiffness and bending parameters, low wind, and self-collision enabled.
- Transfer only the simulation-minus-matched-rigged-control displacement through rest-space barycentric mapping to all original garment vertices. Do not double-transform the character. Identity and constant-translation negative/positive controls pass. Maximum mapping distance 5.18 mm, p95 1.27 mm.
- Selected low/moderate-wind trajectory: 36 frames at 24 fps; max free-skirt proxy RMS displacement 55.06 mm; high-res RMS 49.25 mm; guide displacement ≤0.706 mm; maximum high-res relative edge stretch p95 1.0356, p99 1.1132. Small edges can have higher individual strain; no claim of calibrated linen mechanics.
- An initial 6-frame collision sample missed one signed-nearest-surface alarm. The full 36-frame audit found one false positive at frame 13: the nearest body surface was 71.48 mm away and the surface normal was not a valid global inside/outside measure there. Three independent oblique ray-parity votes found the vertex outside. A synthetic closed cube classifier test with six positive/negative points passed. The final screen found no confirmed deep body penetration (6 mm criterion) or mixed votes across all frames of this test, and no new deep upper garment contacts. This is vertex screening, not an exhaustive triangle-intersection/self-collision proof.
- Two stronger-motion configurations were rejected with one deep proxy alarm each. Preserve their receipts. A reduced-amplitude planted-foot/mild-motion variant independently passed all engineering gates (36/36), with 0.420 mm upper guide residual, 42.88 mm free-skirt RMS, 0.266 mm maximum near-sole drift across 668 vertices, and zero confirmed deep-body intersections after checking 25 nearest-normal alarms with unanimous ray votes. This is a separate successful combined candidate, not the exact studio video. Reproduce using `36 .12 .12 plant motion=.33` followed by all-frame transfer/parity validation and `verify_planted_combination.py`.
- The 13 sampled actual 3D frames (720×540 delivery, 8 fps, 1.625 seconds, silent) use the identical final-admitted high-resolution trajectory. FFmpeg full decode passed. Labels identify the matching rigged versus physically simulated garment. This illustrates secondary motion; not the final Genesis cinematic or a production replacement. The 36-frame proxy trajectory is bundled, and the full high-res trajectory is reproducible with the supplied code.

`cloth_admission.py` gates on all sampled frames, zero confirmed/ambiguous alarms, guide stability, floor clearance, strain and identity controls. Pass means **offline engineering only**, not creative admission. Three admission regression test groups cover rejection paths.

## Commands (repository root)

```sh
blender -b research/r4/rig-rebuild/rigs3/man.blend --python research/r7/verify_cloth_motion.py -- /tmp/cloth-r7 36 .12 .22
blender -b /tmp/cloth-r7/cloth-study.blend --python research/r7/verify_transfer.py -- /tmp/cloth-r7 all parity
blender -b --factory-startup --python research/r7/verify_collision_classifier.py -- /tmp/collision-classifier.json
python research/r7/cloth_admission.py /tmp/cloth-r7/receipt.json /tmp/cloth-r7/transfer-receipt.json --out /tmp/cloth-r7/admission.json
blender -b /tmp/cloth-r7/cloth-study.blend --python research/r7/render_cloth_comparison.py -- /tmp/cloth-r7
python research/r7/encode_cloth_comparison.py /tmp/cloth-r7
python tests/visual/test_cloth_admission.py
```

Blender 4.3.2 and NumPy, FFmpeg/Pillow for video. Each character/garment/pose requires a fresh bind, simulation, independent collision screening and artistic inspection. Sleeves are armature-guided rather than independently simulated. No live web assets or default renderer modified by R7.

## Human visual benchmark path

Official [Blender Studio Einar rig](https://studio.blender.org/characters/einar/v1/) is CC-BY (Einar Rig, Blender Foundation | studio.blender.org). The public source archive responded to a 1 KiB range GET with total 579,834,421 bytes. It is an independent production-quality reference, not a verified Bible character asset. Do not reuse the recognizable sci-fi character as Adam; use the reference workflow, create a distinctive period-appropriate figure and verify source attribution. Actual full archive not acquired in this experiment. [Blender Studio realistic character workflow](https://studio.blender.org/training/realistic-human-research/use-of-base-meshes/) explains professional basemesh and high-detail sculpt workflows. The source rig can improve more with accurate anatomy, distinctive facial geometry, curated skin textures, believable groom and performance rather than endlessly filtering a synthetic face.

## Genesis R7 face and rendering benchmark

See [R7 source and evidence](genesis/README.md): actual 6,240-vertex eyes each, 11.8 mm iris diameter, common-target gaze and guide-aware CPU OIDN v2.5.1. The clean-shaven pore-height alternative uses verified CC0 assets and portable source render smoke passed. Both remain stylized; the result does not establish a higher overall film-quality score than R6.
