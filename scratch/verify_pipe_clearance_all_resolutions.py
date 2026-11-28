import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

resolutions = [
    ("1920x1080 (16:9 Reference)", 1920, 1080),
    ("1600x900 (16:9 Mid)", 1600, 900),
    ("1280x720 (16:9 Low)", 1280, 720),
    ("2400x1080 (20:9 Modern Wide)", 2400, 1080),
    ("1920x1200 (16:10 Tablet)", 1920, 1200),
]

# Simulated Camera Settings
REF_ORTHO = 3.90
REF_CAM_Y = -0.32
REF_ASPECT = 16.0 / 9.0

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/GameplayScene.unity')
root_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'HUD_Canvas'][0]

for rname, sw, sh in resolutions:
    aspect = sw / float(sh)
    if aspect < REF_ASPECT:
        ortho = REF_ORTHO * (REF_ASPECT / aspect)
    else:
        ortho = REF_ORTHO
    cam_y = REF_CAM_Y

    # CanvasScaler: scaleWithScreenSize, ref 1920x1080, match = 1.0 (since aspect >= 16:9) or 0.0
    scale_factor = sh / 1080.0 if aspect >= 1.777 else sw / 1920.0
    canvas_w = sw / scale_factor
    canvas_h = sh / scale_factor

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

    # Pipes in canvas coordinates
    ppu_screen = sh / (2.0 * ortho)
    ppu_canvas = ppu_screen / scale_factor
    cam_cx_canvas = canvas_w * 0.5
    cam_cy_canvas = canvas_h * 0.5 - (cam_y * ppu_canvas)

    pipes = {}
    for col in range(9):
        for row in range(5):
            wx = -4.0 + col * 1.0
            wy = -2.0 + row * 1.0
            cx = cam_cx_canvas + wx * ppu_canvas
            cy = cam_cy_canvas + wy * ppu_canvas
            pipes[(col, row)] = (cx - 0.5 * ppu_canvas, cy - 0.5 * ppu_canvas, ppu_canvas, ppu_canvas)

    # Check overlaps with ACTIVE HUD elements (exclude PausePanel, LevelCompletePanel, LevelFailedPanel, RewardPopupPanel)
    hud_names = ['RestartButton', 'PowerUpDock', 'CompanionAbilityHUD', 'DeepOceanPressureHUD', 'DeepOceanSonarHUD', 'TopBar']
    overlaps = []
    for name in hud_names:
        for rid, box in computed.items():
            gid = rects[rid]['gid']
            # Check if this element is a child of any popup panel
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

            if gos.get(gid) == name:
                hx, hy, hw, hh = box
                for (col, row), (px, py, pw, ph) in pipes.items():
                    ox = min(hx + hw, px + pw) - max(hx, px)
                    oy = min(hy + hh, py + ph) - max(hy, py)
                    if ox > 0.5 and oy > 0.5:
                        overlaps.append((name, col, row, ox, oy))

    print(f"\nResolution: {rname} (ortho={ortho:.2f})")
    if overlaps:
        print(f"  [!] Overlaps found: {len(overlaps)}")
        for o in overlaps[:5]:
            print(f"      {o[0]} vs Pipe({o[1]},{o[2]}): {o[3]:.1f}x{o[4]:.1f} px")
    else:
        print(f"  [OK] ZERO OVERLAPS! All 45 pipe tiles have 100% clear hitboxes!")
