import numpy as np

# Grid spacing is tileSize = 1.0
# Cell center of (col, row) is (col * 1.0, row * 1.0)
# Neighbor cells:
# Up: (col, row+1), distance = 1.0 along Y
# Down: (col, row-1), distance = 1.0 along Y
# Left: (col-1, row), distance = 1.0 along X
# Right: (col+1, row), distance = 1.0 along X

# When two pipes connect:
# Pipe A at (0, 0) connecting to Right (+X direction)
# Pipe B at (1, 0) connecting to Left (-X direction)
# Pipe A's right flange is at X = +extentA_right
# Pipe B's left flange is at X = 1.0 - extentB_left
# Gap = (1.0 - extentB_left) - extentA_right = 1.0 - (extentA_right + extentB_left)
# If extentA + extentB < 1.0, THERE IS A VISIBLE GAP!
# If extentA + extentB >= 1.0, they meet/overlap with 0 gap!

# Let's inspect the exact flange positions in the sprite files!
from PIL import Image

def get_flange_extents(path, ppu, piv_x, piv_y, scale):
    img = Image.open(path)
    w, h = img.size
    arr = np.array(img)
    alpha = arr[:, :, 3]
    
    # Unity pivot in pixels: (0,0) is bottom-left
    # PIL: (0,0) is top-left
    px = piv_x * w
    py = piv_y * h # from bottom
    py_pil = (1.0 - piv_y) * h # from top
    
    # Let's find where the flanges (openings) are:
    # An opening has alpha > 100 near the edge of the sprite
    return w, h, px, py, ppu, scale

print("Testing Level 6 Col 3, Row 1 & Row 2:")
# Row 2, Col 3 is Elbow with rot 1
# Row 1, Col 3 is Elbow with rot 2
# Let's compute their world positions and where their flanges meet!
