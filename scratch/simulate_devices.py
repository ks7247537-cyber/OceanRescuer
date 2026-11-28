def simulate_device(name, screen_w, screen_h, safe_insets):
    # safe_insets: (left, right, bottom, top) in screen pixels
    aspect = screen_w / screen_h
    ref_w, ref_h = 1920.0, 1080.0
    
    # CanvasScaler logic
    if aspect < 1.777:
        # Match Width (0.0): canvas width is fixed to 1920
        canvas_w = ref_w
        canvas_h = ref_w / aspect
        scaler_mode = "Match Width (0.0)"
    else:
        # Match Height (1.0): canvas height is fixed to 1080
        canvas_h = ref_h
        canvas_w = ref_h * aspect
        scaler_mode = "Match Height (1.0)"
        
    # Safe area in canvas units
    s_left, s_right, s_bottom, s_top = safe_insets
    sa_min_x = (s_left / screen_w) * canvas_w
    sa_max_x = canvas_w - (s_right / screen_w) * canvas_w
    sa_min_y = (s_bottom / screen_h) * canvas_h
    sa_max_y = canvas_h - (s_top / screen_h) * canvas_h
    sa_w = sa_max_x - sa_min_x
    sa_h = sa_max_y - sa_min_y
    
    # Calculate element positions in Canvas coordinates (origin at bottom-left of screen)
    # Inside SafeAreaContainer:
    # LevelText: anchor (0, 1), pos (24, -18), size (210, 56)
    lvl_x1 = sa_min_x + 24
    lvl_x2 = lvl_x1 + 210
    lvl_y2 = sa_max_y - 18
    lvl_y1 = lvl_y2 - 56
    
    # MovesText: anchor (0, 1), pos (244, -18), size (220, 56)
    mov_x1 = sa_min_x + 244
    mov_x2 = mov_x1 + 220
    mov_y2 = sa_max_y - 18
    mov_y1 = mov_y2 - 56
    
    # EnergyBadge: anchor (0.5, 1), pos (0, -18), size (260, 58)
    ene_cx = sa_min_x + sa_w * 0.5
    ene_x1 = ene_cx - 130
    ene_x2 = ene_cx + 130
    ene_y2 = sa_max_y - 18
    ene_y1 = ene_y2 - 58
    
    # CoinPanel: anchor (1, 1), pos (-349, -18), size (230, 58)
    coin_x2 = sa_max_x - 349 + 230
    coin_x1 = sa_max_x - 349
    coin_y2 = sa_max_y - 18
    coin_y1 = coin_y2 - 58
    
    # GemPanel: anchor (1, 1), pos (-104, -18), size (230, 58)
    gem_x2 = sa_max_x - 104 + 230 # wait, pivot is (1, 1), so anchoredPosition is right edge!
    # With pivot (1, 1): pos.x = -349 means right edge is at sa_max_x - 349 + 230?
    # No! When pivot is (1, 1), anchoredPosition is the position of the pivot (top-right of rect).
    # So right edge is sa_max_x + pos.x! Left edge is sa_max_x + pos.x - width!
    # Let's verify standard Unity RectTransform:
    # If anchorMax.x = 1, pivot.x = 1:
    # right_edge = sa_max_x + anchoredPosition.x
    # left_edge = right_edge - size.x
    # PauseButton: pos.x = -24, size = 64. Right = sa_max_x - 24, Left = sa_max_x - 88.
    # GemPanel: pos.x = -104, size = 230. Right = sa_max_x - 104, Left = sa_max_x - 334.
    # CoinPanel: pos.x = -349, size = 230. Right = sa_max_x - 349, Left = sa_max_x - 579.
    
    pause_r = sa_max_x - 24
    pause_l = pause_r - 64
    gem_r = sa_max_x - 104
    gem_l = gem_r - 230
    coin_r = sa_max_x - 349
    coin_l = coin_r - 230
    
    # Bottom elements:
    # UndoButton: anchor (0, 0), pivot (0, 0), pos (24, 18), size (88, 88)
    undo_l = sa_min_x + 24
    undo_r = undo_l + 88
    undo_b = sa_min_y + 18
    undo_t = undo_b + 88
    
    # PowerUpDock: anchor (0, 0), pivot (0, 0), pos (139, 15), size (405, 110)
    pwr_l = sa_min_x + 139
    pwr_r = pwr_l + 405
    pwr_b = sa_min_y + 15
    pwr_t = pwr_b + 110
    
    # RestartButton: anchor (0.5, 0), pivot (0.5, 0), pos (0, 18), size (200, 76)
    rst_cx = sa_min_x + sa_w * 0.5
    rst_l = rst_cx - 100
    rst_r = rst_cx + 100
    rst_b = sa_min_y + 18
    rst_t = rst_b + 76
    
    # CompanionAbilityHUD: anchor (1, 0), pivot (1, 0), pos (-24, 15), size (480, 140)
    comp_r = sa_max_x - 24
    comp_l = comp_r - 480
    comp_b = sa_min_y + 15
    comp_t = comp_b + 140
    
    # Checks
    top_overlap = (mov_x2 > ene_x1) or (ene_x2 > coin_l) or (coin_r > gem_l) or (gem_r > pause_l)
    bottom_overlap = (undo_r > pwr_l) or (pwr_r > rst_l) or (rst_r > comp_l)
    
    left_clearance = lvl_x1 - 0
    right_clearance = canvas_w - pause_r
    
    print(f"--- Device: {name} ({screen_w}x{screen_h}, aspect {aspect:.2f}) ---")
    print(f"  Scaler: {scaler_mode} -> Canvas size: {canvas_w:.1f} x {canvas_h:.1f}")
    print(f"  Safe Area: ({sa_min_x:.1f}, {sa_min_y:.1f}) to ({sa_max_x:.1f}, {sa_max_y:.1f}) [width {sa_w:.1f}]")
    print(f"  TopBar Row:")
    print(f"    Level: [{lvl_x1:.0f}..{lvl_x2:.0f}]  Moves: [{mov_x1:.0f}..{mov_x2:.0f}]  gap: {ene_x1 - mov_x2:.0f}px")
    print(f"    Energy: [{ene_x1:.0f}..{ene_x2:.0f}]  gap: {coin_l - ene_x2:.0f}px")
    print(f"    Coins: [{coin_l:.0f}..{coin_r:.0f}]  Gems: [{gem_l:.0f}..{gem_r:.0f}]  Pause: [{pause_l:.0f}..{pause_r:.0f}]")
    print(f"    Top row overlap: {'YES (COLLISION!)' if top_overlap else 'NO (PERFECT)'}")
    print(f"  BottomBar Row:")
    print(f"    Undo: [{undo_l:.0f}..{undo_r:.0f}]  PowerUpDock: [{pwr_l:.0f}..{pwr_r:.0f}]  gap: {rst_l - pwr_r:.0f}px")
    print(f"    Restart: [{rst_l:.0f}..{rst_r:.0f}]  gap: {comp_l - rst_r:.0f}px  Companion: [{comp_l:.0f}..{comp_r:.0f}]")
    print(f"    Bottom row overlap: {'YES (COLLISION!)' if bottom_overlap else 'NO (PERFECT)'}")
    print(f"  Bezel/Notch Clearance: Left: {lvl_x1:.1f}px, Right: {canvas_w - pause_r:.1f}px\n")

devices = [
    ("Apple iPad Mini 4", 2048, 1536, (0, 0, 0, 0)),
    ("Apple iPad Pro 12.9", 2732, 2048, (0, 0, 0, 0)),
    ("Apple iPhone 12 (with notch)", 2532, 1170, (132, 132, 63, 0)),
    ("Apple iPhone 12 mini", 2340, 1080, (132, 132, 63, 0)),
    ("Apple iPhone SE 2nd gen", 1334, 750, (0, 0, 0, 0)),
    ("Google Pixel 5 (punch hole)", 2340, 1080, (136, 0, 0, 0)),
    ("Samsung Galaxy Note20 Ultra", 3088, 1440, (120, 120, 48, 0)),
    ("Samsung Galaxy Z Fold2 5G (unfolded)", 2208, 1768, (0, 0, 0, 0)),
]

for d in devices:
    simulate_device(*d)
