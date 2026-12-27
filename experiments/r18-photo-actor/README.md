# R18 Bible-in-Motion character coherence pilot

Two optional photo-textured characters on the verified R16 cinematic backgrounds. Retains R17 sayold and introduces sayyoung, each referenced by 25 original scenes; 50 scenes are potential beneficiary routes, not 557 independently generated characters. The underlying authored atlas animation remains 23 source frames each. No original atlas/scene ID changed; entire R16 APK/runtime unchanged. This package is a source/asset overlay, not an installed Android release, and not a GitHub commit.

## New sayyoung photography and temporal preservation
- Built-in transparent imagegen edit of exact frame11 generated original photoreal-style young ancient Near Eastern man, natural skin, hair, beard, robe texture. 110 manual corresponding landmarks, explicit fingers, hands, elbows, sleeve edges, belt/cropped torso and local face similarity block. This corrects extreme lip deformation of a rejected early TPS variant.
- Final photo alignment IoU 0.962382 vs unaligned 0.930616; 99.6326% source subject within 3px photo support and 100% within12px. Left/right hand alignment IoU .890/.882 and 99.516%/99.922% within3px; face .976 and99.887% within3px.
- DIS source-frame reconstruction across 22 heldout frames (not unknown photoreal ground truth): 22/22 wins, premultiplied RGB MAE from17.898 to4.171 (76.70% lower). Each localized hand/face reconstruction 22/22: left 66.543→7.323, right44.203→5.842, face14.684→4.534.
- Preserve exact all23 body frame alpha, exact entire atlas alpha, dye pages bit-identical, original timings/pose index/caption and original mouth selectors/anchors. Generated key shapes are not exactly identical; confidence extension and source fallback keep exact silhouette. Optical flow may locally distort fabric and fingers; no full 3D rig, physical skin/groom or true articulated motion claim.
- Initial inherited lip residual appeared cartoonish at close range. New generated photo mouth-open key uses same identity, preserves other pixels, remaps only feathered mouth region (rx27, ry23, center332,161) through same geometry and original temporal maps. Body, dye pages and all alpha unchanged from earlier pilot. Original closed/open patch placement, alpha, selectors and blending retained. Min visible support of >5-code mouth deltas 98.36%. This is two photographic mouth states, not full phoneme-specific speech/lip-sync validation.

## Grounding / framing fixes
- Old actor optional grounding=1 derives individually interpolated sole contacts from full-resolution authored alpha instead of low-resolution shadow proxy; keeps broad directional cast, draws tight local ambient occlusion. 24/24 sample frames detected exactly two contacts, floor/foot within1 displayed px, contact points within8px. Improvement is subtle; not full camera-calibrated 3D shadows.
- Young actor optional framing=1 fixes visible horizontal waist cut floating above bottom edge. Clipped waist exits canvas; verified real browser at 430×800 and 1000×620. User still sees a cropped torso, not fake legs.
- Default R16 remains unchanged. Classic cannot select photographic sidecar. Missing optional photo falls back original. Local original-only and photo variants preserved.

## Reproduce
Given original R16 extracted at apk/assets/web, run flow_validate.py, transfer.py, mouth_upgrade.py using Python/Pillow/NumPy/SciPy/OpenCV. Source flow cache omitted and regenerated. Runtime scripts require Playwright/Chromium, adjust executable path. Install overlay on a separate exact R16 checkout via apply_overlay.py. Open:
- young experimental: moments.html?photoActor=1&framing=1#isa-2-1
- old experimental: moments.html?photoActor=1&grounding=1#deu-30-11
- original R16: moments.html#isa-2-1
- classic: moments.html?classic=1#isa-2-1

Assets generated with built-in imagegen, original project material only. No protected audio/music, no physical Android test. No global rating or production promotion.

## Final validation
- All 25 original sayyoung scene IDs loaded and rendered in the actual final opt-in runtime, correct actor, unchanged 23-frame atlas/mouth availability, cropped waist exits canvas, zero page errors. Separate 24 distinct-frame actual R16 vs final comparison on Isaiah 2:1, plus Isaiah 22:15 and 33:13 and Classic control.
- Actual production renderer forced mouth weights 0/.5/1 at identical state: 858 pixels changed >2 codes confined to 61×71px mouth/face region in wide render; inspected photographic mouth states, blended intermediary softer. This is a controlled mouth-render test rather than audible speech alignment.
- H264 silent comparison 860×830, 15fps, 24 actual frames, 1.6s, full FFmpeg decode PASS.
- Final young optional atlas 5,954,668 bytes vs source 704,422 bytes (~8.45×). Quality candidate incurs storage cost; not a storage optimization. Existing original R16 actor/background lighting, color matching and cinematic perspective still require improvements; avoid claims of film-grade full 3D or 9.9/10.
