from PIL import Image
import numpy as np

# Let's inspect each sprite in detail:
# 1. Elbow:
# We want both openings (Down and Left) to reach >= 0.52 units.
# Opening Down: from py to y_min (y=0 in Unity).
# Opening Left: from px to x_min (x=8 in Unity).
# For both to reach the same distance, the pivot should be equidistant to both flanges!
# Distance to left flange in pixels = px - 8
# Distance to bottom flange in pixels = py - 0 = py
# If px - 8 == py, then both flanges reach the exact same distance from the pivot!
# Let's find the current px, py:
# Image size = 156 x 171.
# Current pivot: (0.6891, 0.6754) -> px = 107.5, py = 115.5.
# px - 8 = 99.5.
# py = 115.5.
# If we set py = 99.5, or set px and py so both flanges reach the exact same distance!
# Let's see: if px = 107.5, py = 107.5 - 8 = 99.5 (which is piv_y = 99.5 / 171 = 0.5819).
# OR if we scale Elbow so that the shorter flange reaches at least 0.53 units:
# Current shorter flange reach = 99.5 / 155 * scale.
# At scale = 0.73: 99.5 / 155 * 0.73 = 0.468 (GAP!).
# To make 99.5 / 155 * scale >= 0.53:
# scale = 0.53 / (99.5 / 155) = 0.826!
# At scale = 0.83:
# Shorter flange reaches: 99.5 / 155 * 0.83 = 0.533 units!
# Longer flange reaches: 115.5 / 155 * 0.83 = 0.618 units!

print("Testing scale on Elbow...")
for sc in [0.73, 0.78, 0.80, 0.82, 0.83, 0.85, 0.90, 1.0]:
    d_short = 99.5 / 155.0 * sc
    d_long = 115.5 / 155.0 * sc
    print(f"Scale {sc:.2f}: short flange = {d_short:.3f}, long flange = {d_long:.3f}, min connection = {d_short*2:.3f} (gap if < 1.0: {1.0 - d_short*2:.3f})")
