# bible-in-motion

An animated Bible app. Stories play as acted scenes, drawn on the device in an ordinary 2D canvas: no video model and no 3D graphics card needed.

| Folder | What it is |
| --- | --- |
| `free/` | The free edition with painted scenes, ready to serve |
| `real-view/` | The paid edition, Real View, with 557 cinematic scenes, ready to serve |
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

All original translation licensing/credits are retained. The optimized default does not require the optional research assets or Blender to run.
