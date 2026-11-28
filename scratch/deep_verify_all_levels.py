import sys, os
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/GameplayScene.unity')
root_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'HUD_Canvas'][0]

canvas_w, canvas_h = 1920.0, 1080.0
computed = {root_rid: (0, 0, canvas_w, canvas_h)}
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

# Active HUD elements
active_hud_boxes = []
for rid, box in computed.items():
    gid = rects[rid]['gid']
    # Check if in popup
    curr = rid
    is_in_popup = False
    while curr in rects and rects[curr]['parent_id'] != '0':
        pgid = rects[rects[curr]['parent_id']]['gid']
        pname = gos.get(pgid, '')
        if any(k in pname for k in ['PausePanel', 'LevelCompletePanel', 'LevelFailedPanel', 'RewardPopupPanel']):
            is_in_popup = True
            break
        curr = rects[curr]['parent_id']
    if is_in_popup:
        continue
    gname = gos.get(gid, '')
    # Check if interactive button or display HUD
    if gid in buttons or gname in ['RestartButton', 'CompanionAbilityHUD', 'DeepOceanPressureHUD', 'DeepOceanSonarHUD', 'TopBar', 'HintButton', 'WrenchButton', 'ExtraMovesButton']:
        active_hud_boxes.append((gname, box))

# Camera parameters
ortho = 3.90
cam_y = -0.32
half_w = ortho * (16.0 / 9.0) # 6.93333
ppu = 1080.0 / (2.0 * ortho) # 138.4615

def world_to_canvas(wx, wy):
    cx = 960.0 + wx * ppu
    cy = 540.0 + (wy - cam_y) * ppu
    return cx, cy

print("=== CHECKING ALL 45 TILES ACROSS THE 9x5 GRID ===")
all_passed = True
for col in range(9):
    for row in range(5):
        wx = -4.0 + col * 1.0
        wy = -2.0 + row * 1.0
        cx, cy = world_to_canvas(wx, wy)
        
        # Test 5 tap sample points on tile: center and 4 corners (with 10% inset)
        r = 0.5 * ppu
        test_points = [
            (cx, cy), # center
            (cx - r*0.8, cy - r*0.8), # bottom-left
            (cx + r*0.8, cy - r*0.8), # bottom-right
            (cx - r*0.8, cy + r*0.8), # top-left
            (cx + r*0.8, cy + r*0.8), # top-right
        ]

        for pt_x, pt_y in test_points:
            for hname, (hx, hy, hw, hh) in active_hud_boxes:
                if hx <= pt_x <= hx + hw and hy <= pt_y <= hy + hh:
                    print(f"FAILED: Pipe({col},{row}) at ({pt_x:.1f},{pt_y:.1f}) hit by HUD element '{hname}' [{hx:.1f}, {hy:.1f}, {hw:.1f}, {hh:.1f}]")
                    all_passed = False

if all_passed:
    print("[SUCCESS] All 45 pipe cells tested across 225 touch sample points: 100% CLEAR of all HUD hitboxes!")

# Check source & sink world visibility
print("\n=== CHECKING SOURCE & SINK CAMERA BOUNDS ===")
# Extreme source/sink positions: col 0 row 0, col 8 row 4, etc.
visible_wx_min = -half_w
visible_wx_max = half_w
visible_wy_min = cam_y - ortho
visible_wy_max = cam_y + ortho

print(f"Camera World Bounds: X=[{visible_wx_min:.2f}, {visible_wx_max:.2f}], Y=[{visible_wy_min:.2f}, {visible_wy_max:.2f}]")
grid_wx_min = -4.5
grid_wx_max = 4.5
grid_wy_min = -2.5
grid_wy_max = 2.5
print(f"Grid World Bounds:   X=[{grid_wx_min:.2f}, {grid_wx_max:.2f}], Y=[{grid_wy_min:.2f}, {grid_wy_max:.2f}]")

if grid_wx_min >= visible_wx_min and grid_wx_max <= visible_wx_max and grid_wy_min >= visible_wy_min and grid_wy_max <= visible_wy_max:
    print("[SUCCESS] The entire 9x5 grid, source/sink connections, and mechanisms are 100% inside camera bounds!")
else:
    print("[FAIL] Grid exceeds camera bounds!")
