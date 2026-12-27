# Reproduce R15 · In the Beginning

This bundle deliberately excludes the duplicate 39-second H.264 movie: obtain the separately delivered **Bible-in-Motion-R15-Genesis-1-In-the-Beginning.mp4**, SHA256 `0044ba6acdcdd8a0b9d6ccd8062a08e9dcd474086fb3089a7d631f664270f918`, and place it at `repo/real-view/films/genesis-creation-r15.mp4`. The source engine can also regenerate the exact visual sequence, with possible codec hash variation across tool builds.

1. Clone exact `psalmprax/bible-in-motion` stage `c38f26de5ca00e126f7da53aaab741b4ab937c30`. Apply the previous verified R13 visual overlay and R14 cinema overlay, then copy `repo/` from this bundle over the complete checkout. Do not copy any development assets into Real View except the overlay itself.
2. Reproduce the original matte source plates and independent rigid bird layers (Python 3, FFmpeg, Pillow, NumPy, SciPy, `opencv-python-headless==5.1.0.95`). The original generated images are present, as is the untouched R14 coast matte. This does not require invoking an image generator again.

```sh
python -m pip install numpy scipy pillow opencv-python-headless==5.1.0.95
python director/prepare_plates.py
python director/extract_bird_layers.py
python director/test_director.py
python director/render_director.py --plan director/creation-plan.json --verses director/genesis1-kjv-source.json --output repo/real-view/films --evidence rendered
```

3. Use a static HTTP server supporting MP4 byte ranges, or run the included actual Playwright smoke with its local byte-range handler: `python director/test_r15_runtime.py --root /path/to/complete/real-view --chromium /path/to/chromium --output local-evidence --main-entry`. Use `moments.html#genesis-creation-r15` or the Cinematic scenes library. The SRT cue file accompanies the standalone movie. All audio is intentionally absent.
4. Native Android: apply `android-r15/` changed source files over the verified **R14 native source**. Its package ID is retained intentionally for an in-place update only if the existing R14 signing key is available. The archive contains no secret signing key and no new APK. If making a side-by-side preview instead, choose a new package ID and matching ExportProvider authority explicitly. Build from the complete R15 Real View tree, then apply the earlier R13 `web-overlay/patch_web.py` native-host adapter (the exact R15 index/app pair was tested compatible). Use official Android SDK Platform 35/Build Tools 35 and the documented ECJ dependency, set `BIBLE_WEB` to that patched complete tree, run `prepare-r15.sh`, then `finalize-r15.sh` with `BIBLE_FILMS` pointing to both retained R14 film pairs and the R15 movie/poster. Finalizer replaces the asset entries uncompressed for Android MediaPlayer, requires the existing debug signing key via `BIBLE_DEBUG_KEY` and aligns/signs only if supplied. **New APK build and native device acceptance remain outstanding.** Native cue parser was compiled/tested with ECJ 3.40.0 and org.json 20240303; these jars are not included.
