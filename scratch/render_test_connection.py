from PIL import Image, ImageDraw
import numpy as np

img_elbow = Image.open('Assets/Art/Pipes/curved pipe.png').convert('RGBA')

# In Unity:
# PPU = 155
# TileSize = 1.0 world units
# Let's render at, say, 155 pixels per world unit!
# Then 1 world unit = 155 pixels!
# Grid cell (3, 1) center: (100, 300)
# Grid cell (3, 2) center: (100, 145) (distance = 155 pixels)

# Pivot in curved pipe:
# px = 0.6891 * 156 = 107.5
# py_unity = 0.6754 * 171 = 115.5 -> in PIL from top: py_pil = 171 - 115.5 = 55.5

def render_connection(scale, filename):
    canvas = Image.new('RGBA', (300, 400), (0, 40, 80, 255))
    
    # Scale sprite
    new_w = int(round(156 * scale))
    new_h = int(round(171 * scale))
    scaled_elbow = img_elbow.resize((new_w, new_h), Image.Resampling.LANCZOS)
    
    pivot_x = 107.5 * scale
    pivot_y = 55.5 * scale
    
    # (3, 1) has rot 1:
    # Rotate 90 deg clockwise (which is -90 in Unity, so rotate 270 in PIL counter-clockwise or rotate(270)):
    # In PIL: rotate(90, expand=True) rotates counter-clockwise.
    # To rotate 90 deg clockwise in PIL: rotate(270, expand=True)
    # Let's rotate around pivot:
    # Actually in PIL:
    # rot 1 = rotated 90 deg clockwise:
    elbow_rot1 = scaled_elbow.rotate(270, expand=True)
    # When rotated 90 deg clockwise (x, y) -> (h - 1 - y, x):
    p1_x = (new_h - 1 - pivot_y)
    p1_y = pivot_x
    
    # Center of (3, 1) on canvas: (150, 250)
    pos1 = (int(round(150 - p1_x)), int(round(250 - p1_y)))
    canvas.alpha_composite(elbow_rot1, pos1)
    
    # (3, 2) has rot 3:
    # Rotate 270 deg clockwise:
    elbow_rot3 = scaled_elbow.rotate(90, expand=True)
    # When rotated 270 deg clockwise (90 counter-clockwise):
    p3_x = pivot_y
    p3_y = (new_w - 1 - pivot_x)
    
    # Center of (3, 2) on canvas: (150, 250 - 155) = (150, 95)
    pos2 = (int(round(150 - p3_x)), int(round(95 - p3_y)))
    canvas.alpha_composite(elbow_rot3, pos2)
    
    # Draw reference line between cells
    draw = ImageDraw.Draw(canvas)
    draw.line((0, 172, 300, 172), fill=(255, 255, 0, 100))
    
    canvas.save(filename)
    print(f"Saved {filename}")

for sc in [0.73, 0.80, 0.83, 0.85, 0.88]:
    render_connection(sc, f'scratch/test_conn_{int(sc*100)}.png')
