# R9 Garden of Eden – real scanned landscape cinematic study

This research scene is a new illustrative establishing shot for Genesis 2:10, not a replacement of an existing verse shot. It uses actual meshes, materials, physically rendered flowing water and an optical camera. No generative video, central photographic plate or audio.

## Source and art direction

Official Poly Haven CC0 assets: island trees 01/02, fern 02, rock moss set 01, pine roots, moss 01, shrub 03/04, shrub sorrel 01, grass medium 02, forest-floor and leafy-grass scans, forest slope and mossy forest HDRI. `assets/MANIFEST.json` records every file URL, exact size, official MD5 and locally verified SHA256. The initial download contained 75 files and 171,090,579 bytes. The local program uses linked mesh instances to maintain compact memory while placing real scanned surfaces. HDRI supplies environmental illumination and reflected detail, not the film's central foreground/backdrop.

V1 (rejected) was too dark and barren. V2 (rejected) was washed-out with a geometrically rectangular whitewater patch. V3 changes to more irregular water contours and foam, crafted rock placements, texture/color grading, physically motivated fill/key, less atmospheric haze, native foliage and a camera framed on the river. Actual artist review remains required; no score is manufactured from luminance metrics.

## Reproduction (Blender 4.3.2)

```sh
python restore_pinned_assets.py --manifest assets/MANIFEST.json --dest /tmp/r9-assets
blender -b --disable-autoexec --factory-startup --python eden_stream.py -- --assets /tmp/r9-assets --out /tmp/eden-hero --width 960 --height 540 --samples 48 --quality hero
# Optional guide-aware external denoising with the hash-pinned OIDN v2.5.1 from R7.
# Use a scene-linear EXR -> PFM -> OIDN -> PNG workflow; the source renders genuine beauty/albedo/normal passes.
python verify_render.py --root /tmp/eden-hero --out /tmp/eden-hero/verification.json
```

The full asset pack is not duplicated as a 171MB repository blob. Download exact pinned bytes using `restore_pinned_assets.py` (it validates complete hashes and rejects missing/bad files). The source is script-native and reproducible; original raw render receipts and visual comparison are retained. The renderer is silent. Dynamic water geometry, camera and fern tilt are time-varying; trees are static geometry, not a validated aerodynamic foliage simulation.

## Propagation

`production-queue.json` indexes exact existing garden, river, shore, pasture and field scene IDs (73 candidates, of which 25 garden/river are initial priorities). Shared assets and methods may be reused, but new shot compositions must be faithful to specific scripture; each scene remains `not_rendered` until tested. `preview.html` is a private review entrypoint with still and optional verified motion clip, independent of production app and user narration. Do not promote R9 to default production scenes on engineering metrics alone. The target minimum is 9.5/10 visual and motion quality, which is not established by this research.

## R9 follow-up, versioned experiment record

V4 strengthened bank clumps and varied the cascade; rejected after visual inspection because the terrain and plant silhouettes remained visibly artificial. V5 added four additional CC0 scanned model groups (island tree 03, jacaranda tree, small tree 02 and moss rock set 02) and three distinct scanned terrain materials (forest ground 04, brown mud rocks 01, Ganges river pebbles). The expanded official manifest independently validates 125 files / 608,114,752 bytes. It improves forest diversity and water reflection, but camera-close foliage obstructed the central river. V6 applies explicit conservative camera-side plant clearance, raises the optical viewpoint, and preserves off-axis edge framing. All rejected render receipts remain in their corresponding folders. The larger asset pack should not be inserted into production or copied into Git; assets/MANIFEST-v3.json is the original minimal pack and assets/MANIFEST.json is the expanded pack for V5/V6.

shot-adaptation.json contains 73 tailored proposed storyboards bound to exact existing scene IDs and actors, including 25 garden/river priorities, with explicit story-specific requirements (e.g. synagogue, Jerusalem, tomb, and vineyard scenes cannot be replaced by a generic Eden environment). This is authoring/production planning, not completed 73-shot coverage. The rendered private preview checks SHA-256 against actual bytes before display, validates dimensions, rejects path escapes, and keeps missing/unapproved assets out of the existing app route. The explicit local Chrome test passed valid still, wrong-digest rejection, and path-escape rejection. No new or retimed narration, music, or deployed production route.

V7 is the actual flowing river motion candidate: gently more embedded boulders and bank slopes, separate lens trajectory, 12 actual 480×270 Cycles-rendered frames (10 samples, 8fps, 1.5s, silent). Every frame has distinct camera coordinates, animated water surface vertex hash, source PNG SHA-256, and guide-denoised PNG SHA-256. Full FFmpeg H264 decoding reproduced 12 frames at 8fps; no interpolation was used. This is a sampled motion test, not a fully rendered cinematic scene, and has not met the quality target. A static V6 preview remains separately available. Run with source V7 and the expanded manifest:

    blender -b --disable-autoexec --factory-startup --python eden_stream_v7.py -- --assets /tmp/r9-assets --out /tmp/eden-motion --width 480 --height 270 --samples 10 --quality motion --frames 12 --fps 8
    python verify_render.py --root /tmp/eden-motion --out /tmp/eden-motion/verification.json
    ./denoise_motion.sh /tmp/eden-motion /path/to/oidnDenoise 8 .12
    python verify_motion.py --root /tmp/eden-motion --out /tmp/eden-motion/motion-receipt.json

Native raw PNG and denoised PNG frames, exact motion and render receipts, and MP4 are preserved. Linear EXRs can be regenerated; large external source asset and OIDN binary packages are not duplicated in Git.
