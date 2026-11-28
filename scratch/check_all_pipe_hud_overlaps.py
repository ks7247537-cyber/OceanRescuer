import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/GameplayScene.unity')

root_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'HUD_Canvas'][0]
computed = {root_rid: (0, 0, 1920, 1080)}

def traverse(rid):
    r = rects[rid]
    pbox = computed[r['parent_id']]
    box = compute_rect(r['amin'], r['amax'], r['apos'], r['sdelta'], r['pivot'], pbox)
    computed[rid] = box
    for ch in r['children']:
        if ch in rects:
            traverse(ch)

for ch in rects[root_rid]['children']:
    traverse(ch)

cam_half_h = 3.2
ppu = 1080.0 / (cam_half_h * 2.0) # 168.75

def world_to_canvas(wx, wy):
    return (960.0 + wx * ppu, 540.0 + wy * ppu)

# 9x5 grid
pipes = {}
for col in range(9):
    for row in range(5):
        wx = -4.0 + col * 1.0
        wy = -2.0 + row * 1.0
        cx, cy = world_to_canvas(wx, wy)
        pipes[(col, row)] = (cx - 84.375, cy - 84.375, 168.75, 168.75)

hud_elements = [
    'RestartButton', 'PowerUpDock', 'CompanionAbilityHUD',
    'DeepOceanPressureHUD', 'DeepOceanSonarHUD', 'UndoButton',
    'HintButton', 'WrenchButton', 'ExtraMovesButton'
]

print("=== CHECKING HUD ELEMENTS VS 9x5 PIPE GRID ===")
for name in hud_elements:
    for rid, box in computed.items():
        gid = rects[rid]['gid']
        if gos.get(gid) == name:
            hx, hy, hw, hh = box
            for (col, row), (px, py, pw, ph) in pipes.items():
                ox = min(hx + hw, px + pw) - max(hx, px)
                oy = min(hy + hh, py + ph) - max(hy, py)
                if ox > 0 and oy > 0:
                    print(f"OVERLAP: '{name}' overlaps Pipe({col},{row}) by {ox:.1f}px (W) x {oy:.1f}px (H)")
