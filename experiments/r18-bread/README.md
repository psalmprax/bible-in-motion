# Bible-in-Motion R18 bread-breaking character and topology pilot

Original input: R16 Android preview asset tree, original actor h_breadbreak.webp and exact R16 midpoint atlas. This opt-in pilot improves photographic texture, preserves the authored whole-loaf → crack → separated halves action, and fixes the close-up crop terminating above the lower screen edge. It is not a new APK, full 3D redesign, or default promotion.

The previous R17 attempt distorted the narrow split when warping full photo pixels between different topologies. This pilot instead preserves the source hands/loaf/gap spatial coordinates throughout all 45 original/midpoint poses; only bounded, photographed material detail is transferred inside the guard. Lower robe framing is anchored below the viewport only when both photo files loaded. Three actual generated photographic keys model whole loaf, raised/closed-eye and separated halves of the same character. Alignment IoUs .97989/.97968/.98092; source alpha exact for 45/45, dye pages exact, locked nonbread pixels exact in all frames, bread protected core max difference 14/255 and hand max 18/255. No arbitrary photoreal mouth/finger animation claim. Original hand geometry is still visibly stylized, and slight facial blur and compositing edges remain. Correct quality assessment is opt-in improvement, not 9.9/10.

Actual browser tests: all 12 associated original scene routes loaded and animated correctly; actual 45 distinct full-scene times per existing and new arm (Mat26:26), 12.8 fps. Classic, missing either new asset and default routes retain original, missing-asset output byte-identical to default at fixed time. Widescreen crop test passed. No JS errors. Silent video decode passed: 860x830, 45 frames, 3.515625 s. R16 originals and GitHub stage unchanged.

Reproduce with Python Pillow, NumPy, OpenCV, SciPy, Playwright and local Chromium:
1. Extract the R16 APK assets/web directory, setting BIBLE_R16_WEB to that absolute directory.
2. Run prepare_anchors.py, transfer.py, apply.py. The installer copies a separate web tree, does not mutate the source. Generated-three.png is the original ImageGen output; prompt file records the request.
3. Set CHROMIUM when needed, execute runtime.py and fallback.py.
4. Open the isolated web app moments.html?photoBread=1#mat-26-26~bare or any original breadbreak ID. Omit query for exact R16 behavior; Classic remains original.

All files included here are local pilot evidence. Do not copy the full archives to all repositories.
