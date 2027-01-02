import bpy
from pathlib import Path
p=Path(__file__).resolve().parent
s=bpy.context.scene
s.cycles.samples=12;s.cycles.use_denoising=False;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.055
s.render.resolution_x=360;s.render.resolution_y=640;s.render.resolution_percentage=100
s.render.fps=24;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
s.render.filepath=str(p/'clearance-frames'/'frame-');s.render.threads_mode='FIXED';s.render.threads=4
