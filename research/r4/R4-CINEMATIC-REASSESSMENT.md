# Bible-in-Motion R4: full-library cinematic reassessment
2026-12-27. The previous R2/R3 improvement remains a correctly functioning lightweight animation layer. It is not the final art direction. No stage/master modification or deployment.

## Revised benchmark
The 7.0/10 initial editorial rating evaluated a lightweight illustrated Bible. Against a much more demanding target (high-end cinematic 3D, not simply good mobile animation), I rate the current library about **5.8/10**. This changes the standard, not the underlying tested rendering results. The 13 bespoke set-pieces are around 7/10, and the 544 composite entries are closer to 5.5–6/10 on this stricter scale. This is a qualitative art-direction assessment, not an externally validated score. No claim that the current or R4 designs exceed leading AI-generated visual quality.

I reviewed all 557 actual R2 rendered scene thumbnails across six complete contact sheets and revisited the original 13 bespoke scene outputs and the atlas/plate evidence. Two automated frame captures for every scene establish technical rendering—not continuous performance, full-resolution artistic approval, or a full manual review of every frame. The free edition's 31,174 visual beats were previously evaluated by the director without missing actor references; 12 representative free-edition renders were visually reviewed, not all 31,174 individually.

### What the full visual review exposed
- Genesis 1:26, 2:7 and 2:17 show the same actor against garden footage. Body/floor contact and large disconnected shadows remain visible; the current pose is too much like a figure placed onto an image.
- Genesis 41–50 and Exodus palace shots reuse the same columns, throne and similar framing. The Egyptian royal imagery and narrative action need distinctive architecture, props, physical blocking and character continuity.
- Ruth and the family/group scenes are more readable emotionally but look like stage tableaux; foreground shapes and body placement have no consistent physically modeled occlusion.
- Psalms, Isaiah, Jeremiah and Ezekiel have particularly noticeable repeated wide-arm speech gestures and same-template frontal shots. Different costumes do not make a new visual sequence.
- Gospel dialogue and Last Supper table compositions repeatedly use the same camera and actor poses; some close-up gestures and characters are chopped by crop, and the room does not react physically to characters. More over-the-shoulder, reaction and group coverage is needed.
- The bespoke ocean, fire, miracle and animal sequences have clearer storytelling but still need physically credible scale, effects and shadows, not brighter grading alone.
- Hair, eyes, beard, cloth and skin in the regular actor atlases cannot hold up under a true cinematic close-up. Several backgrounds and costumes have flat or plastic-like surfaces.

## Concrete redesign inventory
`scene-review.csv` covers every one of 557 entries. Each row links the passage/scene identifier to its actor clip, environment, frame rate, review flags, priority and redesign criterion. Rules give 216 P0 and 341 P1 entries. This is engineering triage informed by scene metadata and the full contact-sheet review; no fabricated individual aesthetic score.

| Composite category | Scenes |
|---|---:|
| Generic speech | 146 |
| Close dialogue | 253 |
| Full-body/group | 113 |
| Narrative action | 32 |
| Separate bespoke set-pieces | 13 |
| **Total** | **557** |

The ten most-used actor clips cover 172 composite shots; this overlaps other categories. 365 composite shots are close shots. 491 use ping-pong clips, 428 have approximate mouth overlays, and 51 use clips under 12 fps. Only 273 distinct actor/plate pairs are used for 544 composites. 51 of 66 books have cinematic entries; 15 books still rely on the other director route for visuals. Completion requires not just quality improvement but a coverage decision.

## New technical route: full 3D scene, not flat-actor replacement
The project already contains a substantial Blender geometry/material pipeline, but it baked people and environments independently for runtime. A film-quality route must stage interacting actors and environment in the SAME world before rendering. Then a high-quality bake/preview can be compressed into an efficient mobile route. Preserve the existing R2 fallback; do not make large raw assets mandatory.

### R4A: true scene-geometry laboratory (Noah)
The reproducible `renderer/noah_cinematic.py` creates a physically rendered wooden ark from longitudinal boards, beams, recessed lit windows, roof rafters, real ocean displacement/foam, a 3D camera, directional scene lighting, rain, water reflections, and common time coordinates for ocean and boat pitch/roll. It is an actual Cycles render, not an AI-generated image or a filter applied to the old scene. A 720×1280 192-sample frame completed on CPU, and variants used two photographed CC0 skies. The original 2D app scene is not yet replaced. The ship still requires more timber weathering and historically grounded details, stronger scale composition, believable spray and physical buoyancy/water coupling; sky variants with overly flat light were rejected rather than promoted. One rendered point is not a validated animated shot. This is an engineering base, not film-level superiority.

Image source credits for optional photographed-sky comparisons: Greg Zaal, Poly Haven, [Kloppenheim 07 (Pure Sky)](https://polyhaven.com/a/kloppenheim_07_puresky) and [Kloppenheim 06 (Pure Sky)](https://polyhaven.com/a/kloppenheim_06_puresky), CC0. The HDRI source files are not included in this package; reproducibly retrieve via the documented URLs and hashes. The procedural-sky route needs no external HDRI.

### R4B: recover true actor generation from original source
The uploaded source included the skin libraries, actor code, cloth, hair, eye materials, and scene generators but omitted the original `rigs3/*.blend`, MakeHuman base/weight data and MPFB targets with hard-coded legacy paths. The original raw frame pipeline cannot rebuild as-is.

Retrieved the required CC0 MakeHuman mesh, morphs, skeleton and weights from the pinned upstream commit `a8bc2d54ff0ac92e78ff71431b1023eda42bf482`; selected MPFB targets from `30c159e4632ce72a6c0c6ec9650987cf432608cc`. Source bytes and hashes are preserved in both receipts. Recovered and ran the project's original clothed `cast3.py` route with portable paths: actual `man.blend`, one 163-bone armature and five bound meshes. An independent pose-response test changed upper-arm and head bones and verified movement of 6,734 skin vertices, 3,189 robe vertices and all 72 vertices in each eye; belt remained fixed as expected. Source-rig portrait renders exercise the real facial/material pipeline. They are visual experiments, not approved biblical character identity or final artistry. Two scratch-built skin/hood trials failed the quality review and are not promoted. All characters must still be individually designed, with appropriate historical interpretation and stable identity.

## Next release gates (architecture rather than image filter)
1. **One coherent 3D master scene per key story.** Build a director/shot graph: establishing angle, action, reaction, consistent eye-lines, time/locations/cast, prop state, perspective and lighting. Reuse scene assets intelligently without reusing the same performance.
2. **Character fidelity.** Restore remaining dressed rigs and verify all bind/pose tests; keep distinct faces and costumes. Add calibrated age/skin/hair/eye materials, layered cloth with contact and fold simulation, IK foot planting, natural gaze/blinks/expressions/visemes, physical hand-object contact and multiple-person blocking. Use actual motion retiming, not replayed gestures, and 24–30 fps source clips for motion-critical shots.
3. **Photographic environments.** Real physically coherent textured interiors, unique historical sets, responsive lights, terrain and atmosphere, water/animal/fire/destruction simulation as appropriate. Rebuild Red Sea, David/Goliath, Nativity, Jonah, Jericho and a dialogue scene as benchmark pilots.
4. **Appropriate delivery.** High-resolution master, depth/normal/color and motion passes; adaptive delivery via compressed texture/video/2.5D fallback rather than expanding every atlas losslessly. Maintain R2 as low bandwidth.
5. **Proof of quality, not self-awarded rating.** Blind comparisons of the same scenes against strong contemporaneous AI-generated cinema plus existing R2 and expert human rating. Review composition, character fidelity, realistic motion, continuity, physical interactions, historical representation, accessibility, frame pacing/storage and device compatibility. Independent viewers must prefer candidates consistently; no claim of 9.9 until actual demonstrated results meet that artistic bar.

## Publication boundary
GitHub was README-only in the previous check. This work remains in the private project archive and review files until source import/publication is explicitly authorized. All prior app assets and R2/R3 pilot are retained. The renderer is a prototype: its output is not yet integrated into all 557 existing cinematic entries.
