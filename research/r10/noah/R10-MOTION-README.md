# R10 true native head/gaze movement

The hero shot is a separate, unchanged 640×832/48-spp checkpoint. This experiment makes a deliberate short look toward the storm opening using the native source FK-Head and MSTR-TGT-Eyes controls. The authored shape keys also vary gently with each sample. No source scripts auto-executed.

- 10 distinct pose requests at 10 fps; smooth cosine easing varies yaw, pitch and eye target. Camera and rain also move, but evaluated native head geometry hashes, actual vertex displacement, and approximate pupil axis change are measured independently from camera/rain.
- Each frame independently checks the post-pose evaluated native head triangle BVH against both authored base wool hood AND evaluated thick+subdivided hood mesh. Minimum signed near-surface clearance required: ≥3.8 mm for base, ≥1.5 mm for the modified shell. Any frame failing the bounded local gate rejects the candidate instead of silently publishing.
- This is not a watertight signed volume test of the full actor/groom, garment self-collision/friction/thickness, or certified animation rig compatibility. Native source migration warnings remain explicit.
- No frame interpolation and no music or dialogue. Actual native 320×416/12-spp samples, guide denoised individually, silent H.264. Credited 640×896 delivery is a presentation upscale plus attribution band, not native resolution.

Reproduce:

    noah-r9/native-blender35/blender-3.5.1-linux-x64/blender -b noah-r9/einar/source/einar_release_v1.blend --disable-autoexec --python noah-r9/noah_r10_motion.py -- noah-r9/r10-motion 320 416 12 10 10
    bash noah-r9/denoise_batch.sh noah-r9/r10-motion 10
    python noah-r9/verify_r10_motion.py

The short action study is a native engineering proof and visual research preview, not production cinematic quality. All source files, exact artifact hashes, render/pose/clearance receipts and prior checkpoint references are retained with the documented CC-BY source attribution.

## Actual final result

All ten poses passed local hood clearance; all ten actual Cycles raw PNGs and guide-denoised PNGs are distinct and decode. The direct evaluated head displacement reaches 10.6793 mm from the first frame; nine adjacent-frame motions exceed 0.1 mm. Cumulative approximate eye-axis changes 1.18179° left and 1.15182° right. Local base hood minimum signed near clearance across frames is 14.42965 mm; actual thickness/subdivision mesh (51,970 verts) minimum is 13.69110 mm. Full native and credited H.264 decode pass, exact 10 fps and 1 second, no audio. Six gate tests pass including five intentionally falsified inputs: duplicate geometry, negative/NaN clearance, no true head motion, and enabled source-script flag. Editorial preview remains stylized, limited low-rate action, not film-ready. Frozen receipts: r10-motion-receipt.json and r10-motion/native-motion-receipt.json.
