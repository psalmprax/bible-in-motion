# R6 reusable cinematic foundations and migration queue

R5 was a true 3D research preview, not a production-quality film. R6 targets separate measurable sources of visual credibility; the 9.9/10 goal remains a creative acceptance goal, not a metric manufactured from unit tests. Do not silently replace any existing shot with a research render.

## Existing player: support-aware contact shadow experiment

The existing composite renderer places a broad ellipse underneath the entire image. The candidate extracts visible ground-plane contacts from the actual authored alpha and bone-height box, and puts smaller shadows under the visible contact intervals instead. A per-frame cached table avoids runtime image readback. The 26 eligible film atlases contain 526 frames, of which 513 support a detectable ground crossing. Their 128 scenes share the same opt-in feature. A conservative fallback retains the old broad ellipse for missing contacts; close shots and uncertain ground geometry are not modified. This is not a foot tracker or actual 3D occlusion.

- To preview: serve the repository and open `real-view/moments.html?groundSupport=1#gen-1-26` (without the query, the existing shot is used).
- 133 matched-time actual player renders: all 128 eligible shots changed, five noneligible scene controls identical pixels, zero page errors. At most 4.69% of pixels changed; this measures locality, not visual preference. The synthetic two-support and mirrored-placement test passed. The added manifest metadata is 28,556 bytes uncompressed; no new atlas downloads.
- `contact-shadow-receipt.json` pins the atlas digests and intervals. `rows.json`, `ground-browser-summary.json`, and `synthetic.json` contain the browser receipts. The runtime changes are mirrored in the shipped HTML and the renderer source. Opt-in remains the default policy until human review of the scene improvement.

## Real 3D: world-space foot lock and binocular gaze

`foot_lock.py` adapts the real restored 163-bone rig. During a planted phase, four-bone non-stretch IK on each leg corrects body-root movement while locking foot orientation. 61 sampled poses with controlled 3-axis root motion: maximum ankle drift 58.394 mm → 0.05276 mm (99.91% reduction), orientation error 0 in the numerical measurement. A separate deformed-mesh check across 668 near-sole vertices reduced maximum drift from 58.395 mm to 1.283 mm (97.8% reduction), with maximum flat-rest-ground penetration 0.0522 mm. These checks cover one controlled planted phase, **not** arbitrary sole/terrain collision, gait or a complete walk cycle. The test only covers the restored male rig. Artists select planted phases, anchor placement and collision/cloth review.

`eye_focus.py` calculates separate world-space orientations for the two eye bones and limits ocular rotation to 24 degrees. On three in-range targets both eye axes converge with measured 0-degree target error; the extreme target is intentionally clamped and head pose is preserved. This is not an eyelid/blink test, proof of realistic rendered eyes or full facial acting. Use with story-specific look targets and verified facial animation. Receipts of both are included.

## Scene-by-scene propagation

`production-plan.json` covers **all 557 current Real View scenes** (216 P0, 341 P1), 130 shared asset dependency families and per-category creative gates. Shared actor/location assets can be improved once and invalidated/re-rendered across their exact dependent scenes, but each scripture-specific shot still requires direction and validation. Every scene retains the existing route until an exact-shot motion render, source/rights evidence, visual checks, device playback and independent creative approval exist. For a changed shared asset, the CLI can emit deduplicated, priority-ordered exact scene rerender work orders, including every dependency reason (`--changed-asset actor:adam --changed-asset location:garden_eve`). Unknown assets fail closed. No R6 film-quality replacements have been admitted. Free edition remains a separate lightweight design.

## Reproduction

Run from the repository root:

```sh
python research/r6/contact_shadows.py --root . --out research/r6/contact-shadow-receipt.json --install-metadata
python research/r6/production_plan.py --root . --out research/r6/production-plan.json
python tests/visual/test_cinematic_production.py
python tests/visual/test_ground_support.py --root . --out /tmp/ground-r6 --chromium /path/to/working/chromium
blender -b research/r4/rig-rebuild/rigs3/man.blend --python research/r6/verify_foot_lock.py -- /tmp/foot-lock.json
blender -b research/r4/rig-rebuild/rigs3/man.blend --python research/r6/verify_eye_focus.py -- /tmp/eye-focus.json
```

Python requires Pillow, NumPy and Playwright for the browser test. Blender verification was run in 4.3.2. The browser test performs actual application canvas rendering using headless Chromium and software graphics, not real-device playback. R6 remains local research until approved for publication.

## Genesis R6 visual benchmark

See [reproducible hero and scan studies](genesis/README.md). Actual 540×720/96-sample hero; procedural woodland and asymmetrical performance. Separate 360×480/36-sample scanned bark/ground material trial passed decode but did not prove visual superiority. Both stay research-only; character photorealism, cloth/face dynamics and render noise remain.
