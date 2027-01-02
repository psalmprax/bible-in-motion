import bpy
from pathlib import Path
p=Path(__file__).resolve().parent;s=bpy.context.scene
s.cycles.samples=32;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.055;s.cycles.use_denoising=False
s.render.resolution_x=720;s.render.resolution_y=404;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.fps=24
s.render.threads_mode='FIXED';s.render.threads=3;s.render.filepath=str(p/'renders'/'frame-')
