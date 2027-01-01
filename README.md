# bible-in-motion

An animated Bible app. Stories play as acted scenes, drawn on the device in an ordinary 2D canvas: no video model and no 3D graphics card needed.

| Folder | What it is |
| --- | --- |
| `free/` | The free edition with painted scenes, ready to serve |
| `real-view/` | The paid edition, Real View, with 565 cinematic scenes, ready to serve |
| `source/` | The code that films the actors, renders the places and builds both editions |

## Branches

- `stage`: development. Every change goes here first.
- `master`: production. Changed only by merging `stage`.

## Run it

Browsers block some files when a page is opened from disk, so serve the folder:

```sh
cd real-view   # or: cd free
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Build it

`source/rv/build.sh` packs the filmed actors, applies the app patches and writes the Real View edition. `source/rv/free/mkfree.py` makes the free edition.

The scripts expect their folders under `/home/claude` (`rv`, `real`, `bible`, `app`), and need Python 3, Node.js, Pillow, NumPy, OpenCV and Blender's `bpy` module. The raw film frames and full-size backgrounds are not in this repository because they take several gigabytes, so a rebuild from nothing has to film them again.

## Credits

Bible translations, their licences and their sources are listed inside the app. Some require attribution, and some are share-alike (CC BY-SA 4.0), so keep that page when you change the app. Skin photos come from MakeHuman's CC0 assets.

## Visual development (stage)

- [R2/R3 animation redesign and verified full-library audit](docs/visual/R2-R3-ANIMATION.md): the default Real View renderer includes corrected pose/shadow compositing, time-based motion and conservative camera profiles. All 557 entries rendered twice without observed errors; 26 sampled bespoke frames unchanged.
- [Optional R3 optical-flow atlas experiment](experiments/r3-flow/): three actors, 11 affected scenes; not the default (substantial storage growth). See withheld-frame and render receipts.
- [R4 cinematic reassessment and research prototype](research/r4/R4-CINEMATIC-REASSESSMENT.md): 557-scene review, restored dressed rig and true 3D ocean/character studies. These are exploratory, **not** an approved 9.9/10 film-quality replacement. [Reproduction and source attribution](research/r4/README.md).
- [R4 3D motion study](research/r4/Noah-R4-3D-motion-study.mp4): 36 actual rendered frames, silent; low-resolution engineering preview.

- [R13 Genesis creation cinematography and compact pose-retiming pilot](docs/visual/R13-GENESIS-CINEMATIC-PILOT.md): five new live procedural 3D scenes and four independently admitted midpoint sidecars. Not an approved film-quality release; no global 9.9 claim.

- [R14 directed film studies](docs/visual/R14-DIRECTED-FILM-STUDIES.md): two distinct opt-in Genesis 1:9 films: an original AI-generated cinematic matte with depth-aware motion, and a real Blender path-traced 3D engineering study. These are not replacements for the existing verse scenes or a claim that the full catalogue is film quality.

- [R15 In the Beginning directed Genesis film](docs/visual/R15-GENESIS-DIRECTOR.md): a complete eight-shot, 39-second cinematic visual interpretation of Genesis 1 with exact selected KJV cues, chapter-aware playback navigation and independent gliding bird layers. Not full 3D or a full-library visual quality claim.

- [R16 cinematic director](docs/visual/R16-CINEMATIC-DIRECTOR.md): default 34 generated photographic environment plates across all 544 composite entries and 13 full-scene original cinematic mattes, with semantic camera/lighting/grounding, preserved original character atlases, and explicit Classic fallback. No claim of 557 independently rebuilt 3D films.

All original translation licensing/credits are retained. The optimized default does not require the optional research assets or Blender to run.

## R16/R18 stage integration

The default cinematic shelf retains all 557 original scene identities and eight earlier research stories/films (565 total). R16 adds 34 reusable location photos, 13 bespoke 2.5D story mattes, and 16 quality-gated motion atlas extensions. The original Classic mode remains available; this is not 557 separately filmed physical 3D scenes.

R18 character/prop pilots are deliberately **opt-in**. They coexist in one renderer without altering the default:
- Older photographic speaker and refined sole contact: `moments.html?photoActor=1&grounding=1#deu-30-11`.
- Younger photographic speaker and corrected cropped-waist framing: `moments.html?photoActor=1&framing=1#isa-2-1`.
- Photographic bread-break with separate topology phases: `moments.html?photoBread=1#mat-14-19` (see experiment ledger for validated exact scene IDs).
- Original R16 and Classic remain accessible with no pilot query parameters.
- Pilot installation, reproducible source and receipts: [photo actors](experiments/r18-photo-actor/), [bread](experiments/r18-bread/), [R16 visual evidence](experiments/r16-director/), [R16 motion evidence](experiments/r16-actor-motion/).
- [Android R16 source](android-r16/) is a separately built native preview shell. It applies the Android-specific index/app patches at build time, rather than modifying the ordinary web source. The large APK is not checked into Git. No device validation or production deployment claim.

The optional photographic assets preserve the supplied actor silhouettes/timing but are not new physical 3D rigs or speech-synchronized photoreal animations. Experimental texture-transfer improvements incur additional storage. Published here to stage for review, not production release.

## Preview CI (stage)

The [preview workflow](.github/workflows/ci.yml) runs isolated, non-deploying
web and Android validation for stage pushes and pull requests targeting stage.
It validates 565 unique route identities, the 557-row original-scene ledger,
the R16 artwork hashes, local asset references, and JavaScript syntax. It runs
the existing combined R16/R18 browser regression (including intentional
missing-asset fallbacks), the representative Cinema/Classic renderer checks,
and the existing Android preview build and package verifier with all four
host-JVM test classes and the packaged desktop browser bridge test.
Historical visual and Android receipts are retained unchanged; fresh CI
receipts are uploaded separately. The successful Android job retains the exact verified debug APK and its SHA-256 receipt as the `android-debug-preview-apk` Actions artifact for seven days; the temporary signing key is never uploaded. The procedure is repeatable but debug signatures and APK bytes may differ per build. A fresh key prevents in-place upgrades over a differently signed preview.

Local checks (from this directory):

```sh
python3 scripts/check_stage_assets.py
CHROMIUM=/path/to/chrome BIBLE_TEST_OUT="$PWD/.ci-work/r18" \
  python3 experiments/r18-integration/test_combined_stage.py
R16_CHROMIUM=/path/to/chrome BIBLE_R16_OUT="$PWD/.ci-work/r16" \
  python3 experiments/r16-director/test-final.py
ANDROID_HOME=/path/to/sdk BIBLE_JSON_JAR=/path/to/json-20240303.jar \
  BIBLE_CHROMIUM=/path/to/chrome bash scripts/verify_android_preview.sh
```

The Android verifier builds from the live checked-in `real-view/` edition,
including the existing opt-in R18 assets; it does not regenerate raw film
frames or overwrite the frozen R16 receipts. Without a local Java compiler,
set `BIBLE_ECJ_JAR` to the checked ECJ 3.40.0 jar. Without
`BIBLE_CHROMIUM` the local Android command still builds and verifies the
APK and runs host-JVM tests, but explicitly skips the desktop bridge test.
Hosted CI supplies it. The debug preview is not a production release.
The dependent API 35 emulator smoke job installs the exact retained APK after matching its hash, requires hardware-assisted emulator boot, disables networking, and exercises native reader/save/share cancellation, TTS UI, persistent save, actual WebView DOM and foreground re-entry. Only a passing exact-head `emulator-result.json` demonstrates these checks; a queued or failed test is not a pass. Audible speech, microphone capture, completed external export/share, physical-device launch, real GPU/frame pacing, and overall visual quality remain separately unverified. Emulator image and WebView versions are recorded, not claimed bit-identical between runs.
