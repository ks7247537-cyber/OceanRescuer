from PIL import Image
import numpy as np

# Load sprites
s_img = Image.open('Assets/Art/Pipes/straight pipe.png').convert('RGBA')
e_img = Image.open('Assets/Art/Pipes/curved pipe.png').convert('RGBA')

# Level 6 grid:
# (c, r) -> (type, rot)
# From user screenshot:
# (0, 1): S:0 (Source)
# (1, 1): S:0
# (2, 1): S:0 (Locked)
# (3, 1): E:1 (Elbow left to up)
# (3, 2): E:3 (Elbow down to right)
# (4, 2): S:0 (Straight horizontal)
# (5, 2): E:1 (Elbow left to up)
# (5, 3): E:3 (Elbow down to right)
# (6, 3): S:0 (Straight horizontal)
# (7, 3): E:0 (Elbow left to down)
# (7, 2): E:2 (Elbow up to right)
# (8, 2): S:0 (Sink)

# In PIL:
# PPU of straight = 225. PPU of elbow = 155.
# Let's normalize so tileSize = 150 pixels!
# Straight scale = 1.0. At 150 px/unit:
# Straight size in world units: width = 247 / 225 = 1.098 units -> 1.098 * 150 = 165 px.
# Straight height = 116 / 225 = 0.516 units -> 0.516 * 150 = 77 px.
# Straight pivot is (0.5, 0.5).

def render_level6(elbow_scale, out_name):
    tile_px = 150
    canvas_w = 9 * tile_px
    canvas_h = 5 * tile_px
    canvas = Image.new('RGBA', (canvas_w, canvas_h), (20, 50, 90, 255))
    
    # Pipes in the flow:
    pipes = [
        (0, 1, 'S', 0),
        (1, 1, 'S', 0),
        (2, 1, 'S', 0),
        (3, 1, 'E', 1),
        (3, 2, 'E', 3),
        (4, 2, 'S', 0),
        (5, 2, 'E', 1),
        (5, 3, 'E', 3),
        (6, 3, 'S', 0),
        (7, 3, 'E', 0),
        (7, 2, 'E', 2),
        (8, 2, 'S', 0),
    ]
    
    # Also other pipes on board in Level 6:
    # (4, 1): S:1 (vertical)
    # (4, 3): S:1 (vertical)
    pipes.append((4, 1, 'S', 1))
    pipes.append((4, 3, 'S', 1))
    
    # Render each pipe
    for c, r, ptype, rot in pipes:
        # Center in canvas:
        # c=0..8 -> x = (c + 0.5) * tile_px
        # r=0..4 -> y in Unity (r=0 bottom) -> in PIL: (4.5 - r) * tile_px
        cx = (c + 0.5) * tile_px
        cy = (4.5 - r) * tile_px
        
        if ptype == 'S':
            sw = int(round(247 / 225.0 * tile_px * 1.0))
            sh = int(round(116 / 225.0 * tile_px * 1.0))
            sp = s_img.resize((sw, sh), Image.Resampling.LANCZOS)
            # rot: 0=0 deg, 1=90 deg clockwise (270 in PIL), 2=180, 3=270 (90 in PIL)
            if rot == 1: sp = sp.rotate(270, expand=True)
            elif rot == 2: sp = sp.rotate(180, expand=True)
            elif rot == 3: sp = sp.rotate(90, expand=True)
            
            w_sp, h_sp = sp.size
            canvas.alpha_composite(sp, (int(round(cx - w_sp/2)), int(round(cy - h_sp/2))))
            
        elif ptype == 'E':
            ew = int(round(156 / 155.0 * tile_px * elbow_scale))
            eh = int(round(171 / 155.0 * tile_px * elbow_scale))
            ep = e_img.resize((ew, eh), Image.Resampling.LANCZOS)
            
            piv_x = 0.6891 * ew
            piv_y_pil = (1.0 - 0.6754) * eh
            
            # Rotate:
            if rot == 0:
                pass
            elif rot == 1:
                # 90 deg clockwise:
                ep = ep.rotate(270, expand=True)
                new_piv_x = eh - 1 - piv_y_pil
                new_piv_y = piv_x
                piv_x, piv_y_pil = new_piv_x, new_piv_y
            elif rot == 2:
                # 180 deg:
                ep = ep.rotate(180, expand=True)
                piv_x = ew - 1 - piv_x
                piv_y_pil = eh - 1 - piv_y_pil
            elif rot == 3:
                # 270 deg clockwise:
                ep = ep.rotate(90, expand=True)
                new_piv_x = piv_y_pil
                new_piv_y = ew - 1 - piv_x
                piv_x, piv_y_pil = new_piv_x, new_piv_y
                
            pos = (int(round(cx - piv_x)), int(round(cy - piv_y_pil)))
            canvas.alpha_composite(ep, pos)
            
    canvas.save(out_name)
    print(f"Saved {out_name}")

render_level6(0.73, 'scratch/l6_scale_73.png')
render_level6(0.85, 'scratch/l6_scale_85.png')
render_level6(0.86, 'scratch/l6_scale_86.png')
render_level6(1.00, 'scratch/l6_scale_100.png')
