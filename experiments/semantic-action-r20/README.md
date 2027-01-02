# Narrative-aware actor motion correction (R20 candidate)

Exact PR #2 parent 5ca46cb25b82e3d5383a7a2fb95f9b278b1eeeb5 / renderer blob 19545de062836347d7aed4f880acf0ecc37f7097. Earlier fire alignment, close framing, water masks retained. Patch changes source actor clock only; no movie, atlas, scripture, title or music modifications.

## Visually reviewed semantic families
Reviewed actual original actor atlas contact sheets and corresponding scene captions. Five discrete-event actor families (Abel/Cain offering, Joseph coat gift/stripped, raised cup) use their existing forward frames once then hold, covering 11 composite scenes. The original source frames are modest pose movements, not independent full object removal or physics; no claim that missing physical action has been created. Twenty-eight named speaking/gesture families (305 scenes) use a deterministic stroke, hold, return, rest; explicit scene-dependent pauses remove robotic metronome repetition, and restored poses have zero velocity at both ends. The rate is bounded by the authored frame rate. The actual separately authored mouth overlay remains active even during body-pose rest. All 228 other composite routes preserve their original clip type and sample clock, including true loops, hard cuts, authored one-way clips, continuous pour and unreviewed baked-in elements. Explicit historical photo/framing/bread/grounding experiments retain their original pose clock.

## Verification
- 544 catalogue trajectories ×901 sample times = 490,144 trajectory samples and 490,144 exact first-pose reduced-motion comparisons.
- 11 held actions: baseline 104 direction reversals over 15s per route summed across the family → 0. All reach the authored last frame.
- 305 speech routes: 3,049 direction reversals → 965 (68.35% fewer), within authored rate bound, clear rest intervals. These are trajectory metrics, not human perception scores.
- 228 controls remain exact, including 1,603 direction reversals in originally authored unmodified trajectories.
- 150 matched native Skia raster frames using actual source castOf/loadShot/blendPose/sampleMotion and real shipped atlas/plate assets; 80 changed, 70 pixel-identical. 15 calm controls identical; 5 actual mouth-at-rest controls retained changing mouth pixels while pose unchanged.
- 4 historical opt-in paths ×2,720 trajectory samples, unchanged.
- 10-second silent side-by-side video of actual Abel and Moses source-renderer motion, 780×830, 120 frames at 12 FPS; ffprobe confirms one video stream, no audio. Not an alteration to shipped movies or narration.
- Original actors, static baked props and full 3D articulation remain limited; independent object motion requires layered/rigged assets and dedicated scene-specific animation work. No new browser/Android performance, feature-animation quality, or 9.9 claim.

Reproduce with Node, @napi-rs/canvas and BIBLE_WEB pointing to verified stage real-view directory or debug APK assets/web; place exact source and patched renderer files in ../old/real-view and ../new/real-view relative to the evidence scripts. For video comparison, ffmpeg is required. No GitHub push or branch edit.

The full 150-pair raster and catalogue-trajectory regression was rerun on the final candidate bytes after adding the historical opt-in guard: all checks passed (test-final.log).
