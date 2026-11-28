from PIL import Image
import numpy as np

# Let's test Elbow to Straight connection:
# Elbow at (0, 0) with rot 3: opening to Right (+X)
# Straight at (1, 0) with rot 0: opening to Left (-X)
# Centers: (0, 0) and (1.0, 0)

# Elbow opening to Right in rot 3:
# Pivot in curved pipe: px = 107.5, py_pil = 55.5 (Unity py = 115.5)
# In rot 3 (rotated 270 deg clockwise):
# Bottom opening (Opening 1) was at y = -115.5.
# Rotated 270 deg: (x, y) -> (y, -x) -> (-115.5, 0) -> opening to Left?
# Wait! Let's verify which opening points where for all 4 rotations of Elbow!

# In Unity, rotation is Quaternion.Euler(0, 0, -90 * rot)
# A point (x, y) rotated by angle theta = -90 * rot:
# rot 0 (0 deg):   (x, y) -> (x, y)
# rot 1 (-90 deg): (x, y) -> (y, -x)
# rot 2 (-180 deg):(x, y) -> (-x, -y)
# rot 3 (-270 deg):(x, y) -> (-y, x)

# In curved pipe:
# Opening 1 (Bottom): at (0, -115.5) px from pivot
# Opening 2 (Left):   at (-99.5, 0) px from pivot

print("Elbow openings in Unity coordinates from pivot (pixels):")
openings = [("Bottom (Opening 1)", 0.0, -115.5), ("Left (Opening 2)", -99.5, 0.0)]

for rot in [0, 1, 2, 3]:
    print(f"\nRotation {rot} (-{90*rot} deg):")
    for name, ox, oy in openings:
        if rot == 0: rx, ry = ox, oy
        elif rot == 1: rx, ry = oy, -ox
        elif rot == 2: rx, ry = -ox, -oy
        elif rot == 3: rx, ry = -oy, ox
        print(f"  {name} -> ({rx:.1f}, {ry:.1f})")
