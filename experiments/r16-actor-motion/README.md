# R16 character motion asset overlay

Apply the overlay directory atop the R16 core source and exact R15 inherited assets. It contains only 16 admitted new actor midpoint atlases, their metadata and source/evidence. Original actor frames and dye masks remain unchanged in the R15 base; previous R13 sidecars are retained. The renderer uses only these extensions in Cinema mode; Classic retains its earlier authored tracks.

23 eligible previously unprocessed non-mouth/non-hard/non-loop actors tested, 16 admitted, 70 mapped original shots. On the admitted actors, held-out source-frame interpolation improved 109/112 cases and reduced aggregate premultiplied RGBA MAE by 30.0%. This is a conservative temporal interpolation metric, not a professional film aesthetic score. Seven tested actors rejected; original track preserved when no admitted sidecar. Mouth-enabled, intentional hard cuts and loops are not altered.

Production files 15,450,256 bytes, alpha verified against the generated new midframes; original source hashes are in receipt.
