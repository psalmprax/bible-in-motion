"""Run R10 terrain field independently of Blender in normal visual test discovery."""
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r10/landscape'))
from test_terrain_field import TerrainFieldTests
