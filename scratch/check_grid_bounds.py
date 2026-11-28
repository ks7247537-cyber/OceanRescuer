import os, sys, re
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

# Let's inspect GridManager or LevelData or camera settings to find where pipes are
with open('Assets/Script/ResponsiveGameplayCamera.cs', 'r', encoding='utf-8') as f:
    cam_script = f.read()

with open('Assets/Script/GridManager.cs', 'r', encoding='utf-8') as f:
    grid_script = f.read()

# find grid size, spacing, origin
for l in grid_script.split('\n'):
    if any(k in l for k in ['spacing', 'cellSize', 'origin', 'gridWidth', 'gridHeight', 'camera', 'Camera']):
        print('GridManager:', l.strip())
