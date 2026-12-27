# Bible-in-Motion — cinematic visual quality audit and R1 patch
**2026-12-27 · Baseline:** user-provided `bible-in-motion.zip` (SHA-256 `48cea29d6e86e3f1b61782951ba4186e84662f786dbcdc8d04306ec250c92cf5`). GitHub `psalmprax/bible-in-motion`, stage and master were both `660563eb7701cc65d286a64b91f4eb3387d0eb78` (README only). This evaluation is of the archive, not the empty GitHub tree. No publication or deployment.

## Creative assessment (subjective, not a standardized benchmark)
The product is already a strong lightweight illustrated Bible, especially for mobile. It is not yet a top-tier cinematic production. Real View's strongest scenes are the atmospheric, bespoke sequences; the weakest link is believable, story-specific human action and facial performance. The source and runtime support impressive visual techniques, but a single layered shot of a reusable actor against a plate is not equivalent to a fully staged film.

| Dimension | Real View | Why |
|---|---:|---|
| Environment art | 8.0 | Atmospheric landscapes and interiors, but repeated locations and sparse detail |
| Lighting/color | 7.8 | Warm and cool mood separation, atmospheric shafts, fire and sunsets; inconsistent character-to-scene integration |
| Depth/compositing | 6.7 | Parallax and shadows exist, but actors sometimes seem suspended over flat plates |
| Character realism | 6.2 | Readable robes, hair and gestures; faces and silhouettes remain mannequin-like |
| Body / face motion | 5.8 | Baked clips and interpolation; ping-pong gestures, pose ghosting, approximate visemes |
| Cinematic direction | 6.5 | Meaningful bespoke compositions, but generic reused poses and camera movements across the library |
| Overall visual impression | **7.0/10** | Editorial rating rounded to one decimal, not a weighted metric or proof of quality |

Free edition: **6.4/10** against the cinematic target, more successful as a deliberately painted 2.5D illustration. It should retain its lighter, stylized identity rather than be forced to mimic photorealism.

### Bespoke scene impressions, all 13
Two actual rendered frames from each scene at t=0.4s and t=2.2s. These are editorial visual impressions, not continuous-motion ratings.

| Scene | Score /10 | Next visual priority |
|---|---:|---|
| Noah's ark | 8.1 | Better hull/water contact, foam and weather depth |
| Burning bush | 7.2 | Visible face and responsive gesture, coherent fire lighting |
| Red Sea | 7.7 | Fluid motion, larger-scale depth, convincing wet ground and crowds |
| Jericho | 7.0 | Believable rubble physics and coordinated extras |
| David and Goliath | 6.5 | Story-specific anticipation/action/reaction, ground contact and varied framing |
| Fiery furnace | 7.5 | Fire volume, clear character silhouettes and contact shadows |
| Daniel and lions | 7.9 | More believable animal/body motion and visual continuity |
| Jonah | 6.8 | Character buoyancy, creature scale and underwater lighting |
| Nativity | 7.0 | More expressive human acting, intimate framing and cloth motion |
| Storm made calm | 8.0 | Clear temporal contrast between storm and calm, boat/water interaction |
| Walking on water | 7.8 | More realistic reflected movement and surface contact |
| Cross | 7.6 | Stronger depth and human reaction, respectful shot composition |
| Empty tomb | 7.1 | More distinctive stone/material detail and character reaction |

## Complete inventory coverage
- Real View: 557 entries (13 bespoke shader scenes + 544 composite shots); all 544 unique scripture references; 34 reusable location plates and 83 actor atlases; 273 unique actor/plate pairs, 542 distinct authored shot configurations before the loader's light-direction overrides. No referenced actor or plate ID missing from the manifest.
- Real View's 83 actor atlases have authored frame rates between 5 and 22 fps (median 16.8). Of 544 composite shots, 491 use ping-pong playback, 49 one-shot playback, and 4 loop playback. 51 shots use clips under 12 fps; 428 have approximate mouth overlay capability. These are useful low-bandwidth designs but not film-quality performance.
- Free edition: actual director evaluated all 1,189 chapters, 31,103 verse entries and 31,174 beats, with zero unknown figure IDs. 122 figure IDs and eight moods. 12 representative actual scene frame captures.
- Assets were visually reviewed via contact sheets of all 34 location plates, all 83 actor midframes, and the 13 bespoke scene outputs. The full composite render sample coverage and errors are recorded in `render_audit_summary.json`. Frame pixel differences only detect changes; they do not prove smooth or semantically correct motion.
- Headless Chromium with software graphics, actual HTML and source assets, local HTTP, muted audio. This is not a real-device GPU benchmark. Raw full-size film frames are not present, and the build scripts contain hard-coded source directories. The original film rerender is not verified.

## R1: actual tested visual improvement
The existing actor renderer drew pose A at full alpha then drew pose B with alpha f. At a moving contour, pose A remained present at full opacity where B was transparent. The same problem affected projected shadows. The new `blendPose` mixes both premultiplied images in a bounded shared scratch surface using weights (1−f, f) before one final composite, with quantized scratch sizes to avoid repeated reallocations. This removes the old silhouette opacity bias, but is not optical-flow interpolation or high-resolution motion capture. For users requesting reduced motion, the mouth renderer also clears queued visemes and freezes mouth shape. Patched both `real-view/moments.html` and `source/rv/shot2d.js` so renderer and source agree. The original archive is retained as baseline. No voice/music modifications.
- Regression script `test_visual_interpolation.py`: synthetic nonoverlapping red/blue pose pixels, expected both alphas 128; compares seven actual scenes before and after; checks reduced-motion visemes.
- `visual-regression-results.json`: exact receipts. Bespoke scenes are intentionally unchanged by the composite actor blend.
- This is a narrow verified defect fix; the overall creative score remains 7.0 until broader scene-specific improvements are independently assessed.

## R2–R8: roadmap toward the 9.9/10 target
A 9.9 rating cannot honestly be certified by numerical tests alone; artistic review on completed scenes is a release gate. Retain the current archive, rebuild provenance, and compare the same shots/camera times before and after.

| Priority | Workstream | Acceptance target |
|---|---|---|
| P0 | Reproducible source import and QA | Source/assets/rights manifest; one stage-targeted PR; clean build from documented paths; 557/557 render without missing resources; no lost credits |
| P0 | Pose interpolation and grounding | Motion vectors or high-rate source frames; foot locks/inverse kinematics for gait; no doubled silhouettes or sliding at contact; evaluate frame-to-frame trajectories on curated walk/action panels |
| P0 | Character and facial realism | Consistent character design; improved skin/eye/hair/cloth materials; phoneme-aligned visemes with expressions, eye focus, blinks and natural hand acting; 24–30 fps source clips for motion-critical shots |
| P0 | Bespoke shot direction | First rebuild Red Sea, David/Goliath, Nativity, Jonah, Jericho; shot list, establishing/reaction/action close-ups, specific blocking; independent scene fidelity and visual checks |
| P1 | Environment and light integration | HDR lighting reference per plate, depth-aware actor occlusion, perspective-matched contact shadows, depth-of-field from scene depth, believable water/fire/dust interaction |
| P1 | Temporal playback and cross-device quality | Time-based sampling, correct reduced motion, stable frame pacing; desktop target 60fps / mobile sustained 30fps where feasible; measure p95 and peak RAM, image legibility and crop at representative aspect ratios |
| P1 | Library-wide direction & identity | Assign scene-specific mood, cast and actions; reduce undifferentiated reused gestures; audit historical/visual continuity and appropriateness carefully |
| P2 | Release qualification | 1080p-quality master where assets justify it, adaptive assets; mobile loading/cache tests, accessibility, provenance and regression screenshots; independent blind artistic assessment of all priority scenes and sampled library |

The highest-return first pilot is not a global contrast or sharpness filter. It is a tightly directed, motion-corrected scene with expressive characters and coherent shadows and atmosphere. Prove quality on five priority scenes, then scale the technique to the remaining library. A 9.9 goal is aspirational, with actual review and evidence required; no score increase is claimed from the R1 compositing fix alone.

## R2: animation timing, direction and runtime redesign
The renderer now evaluates a time-based shot clock rather than applying a hold-then-jump easing at every source frame. One-shot clips progress monotonically with acceleration/deceleration at the endpoints. Ping-pong clips slow down and hold briefly around reversals, rather than snapping direction at a constant frame rate. Explicit hard cuts are preserved. Subject-based camera profiles distinguish action, intimate/sacred scenes, and dialogue; zoom and drift are bounded and slower rather than the same conspicuous ~15% zoom on every shot. Released actor atlases cancel outstanding lazy preprocessing and dispose their bitmap, frame, shadow and mouth caches. The maintenance patch is mirrored in shot2d.js and cinepatch.py; full raw Blender rebuild cannot be verified from this archive.

**Validation:** original 557/557 and R2 557/557 scenes each successfully rendered two frames in Chromium, with zero observed load/render errors. All 26 bespoke frames were byte-identical as JPEG captures. Eight representative before/after scene smoke tests, synthetic premultiplied pixel test, reduced-motion viseme check, bounded timeline/monotonicity checks, camera-profile checks, and actor cache disposal passed. Both builds' raw per-scene receipts and complete thumbnail sheets are in render-evidence/. In this headless probe, median per-scene sampling time was 1.827s baseline versus 1.132s R2 (not matched device playback FPS; load and scheduling conditions may differ). No overall 9.9 claim.

## R3: motion-aware actor synthesis experiment
A bidirectional optical-flow interpolation candidate was tested on middle frames withheld from existing actor atlases. It warps both neighbouring poses and their premultiplied transparency to the midpoint, uses forward/backward disagreement to fall back to ordinary interpolation, and compares against the true withheld frame. For the 56 eligible non-hard-cut cases across eight actor clips, the method won 49/56, mean premultiplied RGBA error 0.018131 → 0.009521 (47.5% lower), silhouette alpha error 0.015204 → 0.005609 (63.1% lower). Twelve hard-cut cases were run only as controls; deliberate cuts are not overridden. Some clips such as abembrace showed little overall advantage; the analysis does not prove quality on novel source footage, unseen actors, or arbitrary live motion. No production default was promoted from this experiment. Reproduction code and withheld-frame receipts in experiments/flow-results/.

The high-frame-density atlas pilot is separate and optional. Reconstructed midpoint assets preserve original visible source pixels and original dye masks losslessly and use the same flow to retime masks. The tradeoff is much larger assets than the original compressed WebP. This motivates a compact motion-vector sidecar and shader path for deployment rather than indiscriminate expansion of all atlases.

### R3 optional atlas pilot — verified
Three non-hard-cut, non-mouth-overlay clips were repacked with genuine synthesized midpoint images:
| Actor | Source → pilot fps | Frames | Original bytes → pilot bytes |
|---|---:|---:|---:|
| Adam | 8 → 16 | 19 → 37 | 370,522 → 4,797,592 |
| Noah praying | 16 → 32 | 23 → 45 | 505,662 → 8,416,940 |
| Nativity | 16 → 32 | 23 → 45 | 703,388 → 10,098,026 |

All original visible RGBA pixels and original dye masks verified exactly after lossless encoding. All 11 actual composite scenes using the three actors rendered with the new assets, source fps and frame counts matched the manifest, and there were zero observed page errors. Total size increased from 1,579,572 to 23,312,558 bytes (14.76×): this is a high-quality reference pilot, **not** a mobile storage optimization or a replacement for the default library. The optical flow benchmark is a reconstruction-quality measurement, not an independent viewer score.
