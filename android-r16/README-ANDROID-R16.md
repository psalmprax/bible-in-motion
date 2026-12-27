# Bible in Motion R16 · all-scenes cinematic Android preview

R16 is a real Android native shell around the full R16 offline cinematic Bible. It contains the original 557 scene identities (544 generated scenes plus 13 bespoke) and all eight prior additional routes (five Creation scenes and three offline film studies), for **565 unique catalogue routes**. The original renderer remains an explicit Classic fallback; the R16 cinematic renderer is default on original scene routes.

The app includes 34 replacement backdrop plates, 13 bespoke cinematic mattes and 16 actor-motion atlas sidecars, retaining the original visual assets and all text/audio/navigation capabilities. These are depth/motion-composited cinematic illustrations, not 557 separately filmed physical 3D movies. The R15 39-second directed Genesis film and two earlier studies are separately labeled.

## Install

Open the APK on Android 7.0 or newer. It is a debug-signed side-by-side package `org.psalmprax.bibleinmotion.r16`, labeled **Bible in Motion R16**. Keep prior versions installed if their saved data matters. The new package's data store is separate; no automatic migration or Play Store release is claimed.

Native Home and Films have **Browse all 565 cinematic scenes**, which opens the exact offline cinema shelf directly. Native Read retains all 66 King James books, chapter navigation, favorites, share, local resume, font settings and optional installed device speech. Explore continues to expose the full translated animated Bible, plans, notes, story playback and recording tools. No Internet permission; recording microphone permission is only requested when the existing recording feature is explicitly used.

R16 retains R15 native movie transport, per-film progress, exact verse cues and seeking. The WebView host now also serves bounded offline HTTP byte ranges for packaged uncompressed MP4/WebM files, supporting the existing local movie seeking path without any remote network. No new music was fetched or generated.

## Build from verified source

1. Obtain the matching R16 frozen `real-view/` tree from the separate cinematic source/evidence package. It must include all original R15 assets, R16 renderer/profile metadata and 63 new plate/bespoke/motion images. Use the web-native tree before Android-specific integration.
2. Install official Android SDK Platform 35 and Build Tools 35.0.0. Supply a Java compiler or ECJ 3.40.0 jar with checksum in the script.
3. Run `ANDROID_HOME=/path/to/sdk bash prepare-r16-base.sh` to compile the native executable and resources.
4. Run `BIBLE_WEB=/path/to/real-view ANDROID_HOME=/path/to/sdk bash finalize-r16.sh`. This snapshots the source, applies the existing Android offline host overlay only to index.html/app.js, generates the native book/film indices, packages every file, stores image/video assets uncompressed, aligns and debug-signs the APK. Signing keys remain private and are not included.
5. Validation: `python3 verify_r16.py /path/to/signed.apk out/assets/web /path/to/frozen-r16-real-view /path/to/prior-r15-real-view`. The last argument additionally verifies old R15 source retention.
6. Browser entry test: `python3 browser_r16_test.py out/assets/web path/to/evidence --chromium /path/to/chromium`. Uses actual local web assets, desktop Chromium and mock Android interfaces; no physical Android test is implied.

## Evidence and limits

AAPT confirms the actual launcher is NativeActivity; D8 executable includes native reading, cinematic playback, optional TTS and the offline WebView bridge. Host-JVM tests verify 37,119 exact native reading/book/verse/transition/resume checks, 63 film cue/catalogue cases, 21 export guards and 29 bounded media range/stream checks. Signed APK verification confirms every packaged asset, original text/translation/film preservation, exact route and new image/sidecar counts, CRC, DEX, alignment, v2/v3 signature and complete decode of all three prior offline MP4 films.

Desktop browser entry verifies new default composite and bespoke renderer paths, explicit Classic path, direct 565-scene shelf navigation, prior R15 film playback/seek cues and preserved backup/TTS/story bridge flows with native doubles. The separate renderer audit evaluates broader scene coverage and visual evidence.

No physical device, KVM or Android emulator was available here, so actual native launch hardware rendering, Android system TTS, microphone, export/share and device-specific performance remain on-device acceptance checks, not certified production results. A compiled debug preview and successful desktop browser tests do not establish a universal 9.9/10 aesthetic rating.

No GitHub writes were made.
