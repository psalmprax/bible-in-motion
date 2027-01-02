# Genesis 1:20 — R18 feature-animation direction, semantic motion V2

A separate five-second Day 5 cinematic study. Original generated stylized 3D-feature artwork
(landscape matte and two transparent characters) with deterministic 2.5D compositing.
No audio, external film character, or production-studio endorsement. This is not a full
3D character rig or fluid/cloth simulation, and does not replace the 39-second R15 film.
The original 557 scene identities and existing film routes are preserved.

## Intentional motion
- Birds: independent, phase-shifted flight paths, banking and continuous wing deformation
  around stationary roots; torso samples remain exact in local character coordinates.
- Fish: separately phased swimming, tail deformation, underwater color and water-only visibility;
  head/body anchor samples remain exact.
- Water: locally masked, continuous second-order wave displacement and highlight variation.
- Waterfalls: separate masked downward-flow streak motion.
- Clouds: smooth locally masked drift; foliage: gently bounded wind deformation.
- Rocks, mountains, and other solid scenery: outside all motion masks, byte-identical across
  compared source-coordinate times. Camera dolly is applied afterwards to the entire composition.

The receipt tests every isolated environmental mask across five temporal comparisons,
no changed pixels outside each mask. All 523,462 static source-coordinate pixels
remain byte-identical during the sampled combined motion; character body anchors also match.
The masks and animation represent artistic motion approximation rather than measured physics.

Run `python render_day5_semantic_v2.py` with Python, Pillow, NumPy, SciPy and ffmpeg.
Original full-quality PNG masters are included beside these
smaller WebP art assets as portable substitutes. The latter can render the same authored
motion and timing, but their pixels are not bit-identical to the PNG-master preview.
The provided motion receipt is the master-source validation; regenerate it to verify
the portable assets on your environment. The production catalogue is unchanged while
the visual direction is reviewed.
