# R8 — professional-quality character reference and original anatomy trials

**No production visual replacement admitted.** The artist-built Einar reference establishes a much higher anatomy, texture and groom bar than the current Genesis character. The R8 research attempts changed the character anatomy and tested a new asset workflow rather than simply applying another grade or AI-generated still.

## Independent professional reference (not Adam)

[Blender Studio Einar](https://studio.blender.org/characters/einar/v1/) by Blender Foundation is an independent CC-BY reference. Required credit: **Einar Rig (CC-BY) Blender Foundation | studio.blender.org**. Source archive 579,834,421 bytes, SHA256 `3cbb5a1dd9ffd3ca39edab420a83ea7f7db337b435a78ef27a0c87ff3e6977f7`. 480×480 / 24 samples + guide-aware OIDN static render, with 4,596 base-head vertices, 66 shape-key entries, separate ocular/tear structures, ten 4K identity-specific facial maps and curated strand grooms. Blender 4.3 migration warnings remain, so full Einar rig performance is not certified. The comparison uses different character identity, pose and lighting solely to illustrate visual standards. Einar's recognizable face is not used as Adam.

`reference/R8-Einar-professional-reference-methods.zip` includes reproducible inventory, reference render methods, generic material derivation and tested swatches, not the 580 MB original asset. CC-BY credit preserved. The reusable material tiles discard original face-map hue, spatial phase, orientation and macro structures via isotropic spectral synthesis: no direct copy of the Einar face or scar. `character/materials/swatches/STATISTICAL-MANIFEST.json` records actual source and output sha256s. Bump amplitude is normalized, not calibrated physical microgeometry. Generic canvas height map (CC-BY, same credit) is also used on our separate linen robe. Do not copy identity-specific face texture into a biblical figure.

## Original anatomy grafts

Official CC0 [Blender Studio Human Base Meshes 1.4.1](https://www.blender.org/download/demo-files/) bundle, verified SHA256 `811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515`. `selected-head-source.blend` is an exact selected animation/sculpt head and native eye asset extraction. `male-head-source.blend` is a separate evaluated multires level-2 full-body male sculpt cropped at local z=1.38 (61,652 vertices). Both preserve licensing and source extraction receipts. External `.blend` source scripts disabled during inspection.

- Aligned source eye centers to original restored rig eyes by similarity transform. Exact measured interocular alignment (numerical zero/3.5e-12 m). Original head output: 12,950 vertices (12,948 faces). Alternate mature-body head: 61,652 vertices. Barycentric weight transfer normalized within 2.4e-7 but nearest-surface p95 offset ~14 mm. This is a bust graft, not robust production body/face retargeting. Original skin is hidden in the close-up, not replaced for all body shots.
- First UV-face transfer produced false red zones and protruding eyes; rejected. Native iris trial initially invisible through the outer eye; rejected. Revised approximate native eye surface radial iris matches source anatomy better. Independent inner iris mesh retained, but this is not physical multi-layer corneal refraction. Common-target gaze numerical residual zero, not proof of eye-surface collision absence or natural acting.
- Added restrained original jaw, chin and brow shape adjustment, localized skin regions, synthetic generic map finish and fine new scalp groom. Used a true 84-boundary-vertex neckline hem (672 tube vertices, 1.4 mm radius, 15 inherited vertex groups), actual generic weave-height map, and original garment. The 540×702 / 48-spp hero and its separately rendered mature-body alternate (420×546 / 24 spp) both passed render+denoise+decode. They are still stylized; stronger geometry did not automatically produce photorealism. Different sample counts/resolution mean no controlled superiority claim between the two.
- Four optional localized shape controls transfer actual R7 CC0 expression deltas (**brow lift, lid slit, smile, small mouth opening**) onto distinct CC0 head topology. Local support gates and displacement/edge-strain screening passed individual-key tests (425, 176, 1955, 2036 affected vertices respectively). Maximum displacements 1.69, 0.584, 1.69 and 0.714 mm; no nonlocal changes, and amplitudes reduced for geometry safety. These are geometric tests only; no full expressive performance, simultaneous-shape certification, facial contact or lip-sync. Not applied to the hero. Portable source and morph smoke passed from the repository.

The result warrants further asset-focused work (professional sculpt, anatomically distinct skin layer, artist-curated hair and full expressive animation), not higher rating solely based on more vertices. The production reference's strongest gains come from **detail at multiple physical scales and authored groom**, not adding another denoise pass. Maintain existing scenes and R6–R7 motion primitives. Use the existing scene-dependency plan to rerender affected shots once a truly improved cast asset is accepted.

## Reproduction

Run from repository root with R7 dependencies and verified OIDN installed; R8 uses R7 skin/rig and R6 PBR scans. Source render and later morphology experiment versioned separately.

```sh
blender -b --disable-autoexec --factory-startup --python research/r8/character/eden_r8_rendered.py -- /tmp/r8-hero 540 702 48 1 24 24
bash research/r7/genesis/denoise.sh /tmp/r8-hero
blender -b --disable-autoexec --factory-startup --python research/r8/character/eden_r8.py -- /tmp/r8-test 420 546 24 1 24 24 --male
bash research/r7/genesis/denoise.sh /tmp/r8-test
blender -b --disable-autoexec --factory-startup --python research/r8/character/eden_r8.py -- /tmp/r8-morphs 160 208 4 1 24 24 --morphs --verify-only
```

Full artist asset download is not bundled. The reference methods document its official download and verified hash. Compact CC0 extraction files and CC-BY generic derivative materials are bundled. These are local research artifacts pending any public publication approval.
