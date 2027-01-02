# Source-space semantic motion, candidate R19

Parent is the previously proposed close-framing candidate on Bible-in-Motion PR #2. The single renderer patch also applies cleanly directly to PR #2 head (nonoverlapping water block/export). No assets or repository branches modified.

## Audit of the 557 source scenes
544 composite routes reference 83 actor atlases: 491 ping-pong clips, 49 one-way shots and 4 loops; actor metadata is not object-level segmentation, so this is not proof every human limb/prop is articulated correctly. The 13 bespoke mattes have authored camera/effects profiles, but the characters/boats/props are baked into the same image layer and lack isolated rigid transform or skeletal tracks. The 8 reviewed water source families (five bespoke and three composite plates) cover 18 scene routes. Other scene effects are unchanged: rain/motes/dust/firelight move as separate effects, not by arbitrary whole-matte deformation. Camera projection is unchanged.

## Correction
Old full-width horizontal water texture slices drew slightly shifted source pixels from across polygon boundaries; the previous protection comments did not enforce rigid-object exclusions. Source-space guarded convex strip planning now admits only reviewed water interiors, excludes reviewed people/boat/rope/rigid shore bounds and foreground occlusion bounds, leaves a 2-source-pixel margin, anchors each strip edge, and shifts only interior water samples by a bounded amount. Nonconvex/unsupported polygons are skipped conservatively. Rigid objects cannot deform with water. Objects such as boats *should* eventually bob or translate rigidly; this patch only keeps their baked silhouettes stable against erroneous water texture distortion, not independently animates them. Accurate independent motion requires layers/rigs or new 3D source assets.

## Evidence
Native Skia actual pixels using original artwork and exact old/new source functions at a fixed camera (identical plate geometry; no audio):
- 11 matched time-difference cases across eight source families, mirrored three composite plates included.
- 3,485,432 inside-guard solid pixels examined. Baseline 125,918 changed across time; candidate 0 changed.
- 261,834 admitted water pixels still change by >2 RGB levels.
- All admitted strip corners and centres independently verified inside a water polygon and outside rigid bounds.
- Five bespoke reduced-motion paths unchanged and time independent; 16 animated no-water full-render comparisons bit-identical.
- Native water-only desktop CPU median 0.208–1.293 ms candidate (prior 0.134–0.266 ms). Extra work is visible; not a mobile or browser frame-rate claim.
- The contact sheet is an amplified motion difference map at identical camera, with true plate images and separately labeled baseline/candidate motion masks.
- Browser, actual Android and full character/prop animation still need validation; not a 9.9/10 or film-quality claim. Existing media unchanged.

Reproduce with Node and @napi-rs/canvas, BIBLE_WEB pointing to verified stage real-view directory or debug APK extracted assets/web; place exact parent and patched renderer files in ../old/real-view and ../new/real-view relative to the evidence scripts. Scripts extract no audio. The patch passes git apply --check against parent and PR #2 source snapshots; no GitHub publish.
