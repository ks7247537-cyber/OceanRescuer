from PIL import Image
import numpy as np

files = {
    'Straight': ('Assets/Art/Pipes/straight pipe.png', 225.0, 0.5, 0.5, 1.0),
    'Elbow': ('Assets/Art/Pipes/curved pipe.png', 155.0, 0.6891, 0.6754, 0.73),
    'T': ('Assets/Art/Pipes/t  pipe .png', 221.0, 0.4815, 0.3952, 0.97),
    'Cross': ('Assets/Art/Pipes/cross pipe.png', 189.0, 0.5, 0.5, 1.0)
}

print("=== PIPE EXTENTS CALCULATION ===")
for name, (path, ppu, piv_x, piv_y, scale) in files.items():
    img = Image.open(path)
    arr = np.array(img)
    w, h = img.size
    
    # Find bounding box of non-transparent pixels (alpha > 10)
    alpha = arr[:, :, 3] if arr.shape[2] == 4 else np.ones((h, w)) * 255
    y_indices, x_indices = np.where(alpha > 10)
    
    x_min, x_max = x_indices.min(), x_indices.max()
    y_min, y_max = y_indices.min(), y_indices.max()
    
    # In Unity sprite coordinates:
    # (0, 0) is bottom-left
    # Pivot pixel:
    px = piv_x * w
    py = piv_y * h
    
    # Distance from pivot to sprite edges in pixels
    # Left: px - 0
    # Right: (w - 1) - px
    # Bottom: py - 0
    # Top: (h - 1) - py
    
    # Extent of visible content from pivot in world units (scaled):
    left_world = (px - x_min) / ppu * scale
    right_world = (x_max - px) / ppu * scale
    bottom_world = (py - (h - 1 - y_max)) / ppu * scale # in PIL y=0 is top
    top_world = ((h - 1 - y_min) - py) / ppu * scale
    
    # Total image extent from pivot in world units (scaled):
    img_left_w = px / ppu * scale
    img_right_w = (w - px) / ppu * scale
    img_bottom_w = py / ppu * scale
    img_top_w = (h - py) / ppu * scale
    
    print(f"\n{name} (scale={scale}, PPU={ppu}, pivot=({piv_x:.4f}, {piv_y:.4f})):")
    print(f"  Image size: {w}x{h} px")
    print(f"  Visible BBox: X=[{x_min}, {x_max}] (w={x_max-x_min+1}), Y=[{y_min}, {y_max}] (h={y_max-y_min+1})")
    print(f"  From pivot to visible edges in World Units (scaled):")
    print(f"    Left:   {left_world:.3f} units  (needed: 0.500)")
    print(f"    Right:  {right_world:.3f} units (needed: 0.500)")
    print(f"    Bottom: {bottom_world:.3f} units (needed: 0.500)")
    print(f"    Top:    {top_world:.3f} units    (needed: 0.500)")
    print(f"  Full sprite quad from pivot in World Units (scaled):")
    print(f"    Left:   {img_left_w:.3f}")
    print(f"    Right:  {img_right_w:.3f}")
    print(f"    Bottom: {img_bottom_w:.3f}")
    print(f"    Top:    {img_top_w:.3f}")
