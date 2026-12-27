# R10 private visual QA and scene evidence gate

This is not a production route or substitute for cinematic judgment. It adds reusable tools for checking whether a *scene-specific* evidence package is complete, not whether a reviewer is real or an artistic review is valid. Nothing here changes the 557 existing cinematic routes.

## Reproduce

From repository root (Python 3.12; Pillow; ffprobe/ffmpeg; local Chrome with Playwright for browser tests):

    python research/r10/qa/scene_gate.py --root . --output research/r10/qa
    python -m unittest discover -s tests/visual -p 'test_r10_scene_gate.py' -v
    python tests/visual/r10_preview_browser.py --chromium /path/to/chrome-headless-shell --out research/r10/qa/browser-receipt.json

With a local static server at repository root, open `/research/r10/qa/preview.html`. This is a private review surface: four explicitly separate studies, no autoplay, silent clips only, no route replacement. The 1.0-second credited Noah clip is an upscale of a distinct 270×360 native action study; the still is from another render. Eden V6 composition is a separate shot from Eden V7 motion. Genesis 2:10 has no existing scene ID; do not bind it to unrelated Genesis 1–3 character scenes. The Noah studies relate to the existing Noah ark scene, but neither is an exact replacement for it.

## Evidence contract

- Catalog validates 557 exact IDs (544 composite, 13 bespoke), detects duplicates and stale references/actor/location; each SHA-256 binds canonical scene metadata and relevant actor/location/ground-support or bespoke metadata, plus required gate set. It is not a media hash or cryptographic authorization.
- Study manifest verifies three legacy receipt media digest matches (Eden still, Eden and Noah videos); Noah credited portrait derivative is separately hash-pinned, with an explicit uncredited-original receipt ancestry limitation. Both videos are independently probed and completely decoded through bounded local file-only FFmpeg.
- Preview verifies asset SHA-256 and length, receipt SHA-256; denies path escape and redirects; bounded reads, stale-load abort and blob cleanup; actual dimensions and duration checked before exposing media. A failed video can fall back to a **different, labelled** related still. No external fetch.
- Review records can be passed via `--review path/to/review.json`. Expected fields: exact scene ID and `scene_metadata_sha256` from catalog, `media` object with local MP4 path, SHA-256 and `decoded` result (resolution, duration_seconds, fps, decoded_frames, audio_stream_count), `exact_scene_render=true`, reviewer name and engagement/approval attestation; a `gate_evidence` mapping for every scene-required gate. Each gate must supply matching scene ID, scene-metadata SHA, exact media SHA, `status: ATTESTED_PASS`, nonblank note and exact local evidence file path/SHA. Every asset re-hashed. Scores must cover all six dimensions.
- Weighted scores: story 20%, materials 18%, modeling 18%, motion 20%, continuity 14%, delivery 10%; any individual <9 or weighted <9.5 is rejected (Decimal arithmetic). The completeness gate returns `REVIEW_PACKAGE_COMPLETE_AUTHENTICATION_REQUIRED` or `REVIEW_INCOMPLETE`; every result retains `production_route: existing` and `reviewer_authentication_verified: false`. There is no auto-admission; an asserted score or attestation is not authenticated. The synthetic review test fixture uses actual media to test the schema gate but is not a valid artistic review.
- Media decode validation accepts one video stream, at most one audio stream, forced MP4 demuxer with file-only protocol, one decoder thread, max 32 MB, <=1920 pixels per axis, <=60 fps, <=60 seconds and <=3600 decoded frames. Larger production footage requires separate offline review tooling; this limit is intentional for portable research previews. No music added.

## Results and limitations

557 unique scene-specific canonical fingerprints; 4 verified private study records; 0 admitted replacements. 11 unit tests pass including digest drift, duplicates, reference drift, exact dependency invalidation, actual forged-with-valid-digest nonvideo rejection, stale evidence, cross-scene binding, score thresholds and symlink/path escape rejection.

The browser panel exercises 4 viewport sizes (320×568, 430×800, 768×1024, 1366×768), 16 study-viewport pairs (8 actual video playbacks), 10 fallback or negative controls, zero page errors and no horizontal overflow. Actual media decode tests are engineering evidence, not visual style ratings and not end-to-end rendering of all 557 shots. Existing application metadata and routes are untouched.

## Integrated R10 media follow-up
The initial isolated 19-test/16 viewport-study checkpoint remains in its exact historical receipts. R10 integration now includes nine separate research media studies, including verified R10 native head/gaze sequence and R10 cascade motion; explicitly bound per-study still fallback, with cross-scene links refused. Final actual browser receipt binds the final manifest/HTML/JS hashes and passed 36 viewport-study checks, 16 genuine video plays, 13 negative/fallback controls, zero page errors, no horizontal overflow. Integrated visual unit suite passed 37 tests (including actual receipt and negative checks for hood clearance, sampled rock support and distinct foam/water/camera).
