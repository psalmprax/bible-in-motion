# Noah R10 — storm vigil

This locally generated research shot is a CC-BY 4.0 adaptation of Blender Foundation's Einar character and rig (studio.blender.org), preserving the R9 benchmark and original credit. It is not an independent original head sculpt. The licensed source and official Blender/denoiser binary archives are intentionally not redistributed. Their SHA-256 and source paths are pinned by the R9 source package.

New actual geometry: asymmetrical continuous hood macro folds following collar-opening and shoulder tension; woven fabric with less amplified tangent-normal and bump modulation; smaller dark cloth binding and closure; warmer/desaturated elderly skin using retained source maps; newly posed native FK head and gaze control; deeper diffuse/glossy/volume light transport. This is native Cycles geometry, not an image/video generation or camera-only visual. The skin is retouched, not guaranteed scar-free in all poses.

Reproduce in the same R9 source workspace:

```sh
noah-r9/native-blender35/blender-3.5.1-linux-x64/blender -b noah-r9/einar/source/einar_release_v1.blend --disable-autoexec --python noah-r9/noah_r10.py -- noah-r9/r10-trial 640 832 48
bash noah-r9/denoise.sh noah-r9/r10-trial -.40
blender -b --factory-startup --python noah-r9/pfm_display.py -- noah-r9/r10-trial/beauty.pfm noah-r9/r10-trial/raw-agx.png -.40
python noah-r9/verify_r10.py
```

A verified post-pose evaluated native head triangle BVH is checked against the base hood mesh and a bounded correction admitted only if signed nearest-surface clearance and visible seam consistency pass. The check is not a watertight signed-volume intersection certificate for subdivided clothing, groom, or all animated frames. Source drivers are still evaluated with source scripts disabled; no unsupported rig-fix claim. Actual image quality is reviewed directly and not inferred from point counts, numerical image histograms, successful decoding or render metadata. No deployment/publication.

## Actual R10 hero result

Native 640×832/48-spp Cycles render and guide-pass CPU OIDN completed and all raw/denoised PNGs decoded. Post-pose native head mesh response: 4,459 of 4,596 evaluated base vertices move >0.1 mm, peak 21.82 mm; approximate eye optical axes changed 11.95–11.98°. The actual deformed-head nearest-triangle hood-base audit contains 291 close vertices, minimum signed near clearance 14.98 mm with zero correction needed; this is not closed-volume, groom or full-rig assurance.

The visual result has substantially richer warm/cool contrast, a more expressive gaze, more irregular fabric curvature and less chalky complexion than R9. The composition still has a somewhat boxed set, stylized head/skin and relatively stiff cloth at the chest. Editorial assessment roughly 8–8.4/10, not 9.5. The R9 visual benchmark remains preserved. Same scene-linear AgX exposure grade -.40, no synthetic detail added in post.
