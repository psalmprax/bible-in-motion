"""Normal visual test entry point exercising actual native pose and negative evidence."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'research/r10/noah'))
from test_r10_motion_gate import GateTests
