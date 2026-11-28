def test_original_layout(device_name, screen_w, screen_h, safe_insets):
    aspect = screen_w / screen_h
    # Dynamic match: if tablet (< 1.777) match width (0f); if phone (>= 1.777) match height (1f)
    if aspect < 1.777:
        canvas_w = 1920.0
        canvas_h = 1920.0 / aspect
        match = 0.0
    else:
        canvas_h = 1080.0
        canvas_w = 1080.0 * aspect
        match = 1.0

    # Safe Area insets
    s_l, s_r, s_b, s_t = safe_insets
    sa_min_x = (s_l / screen_w) * canvas_w
    sa_max_x = canvas_w - (s_r / screen_w) * canvas_w
    sa_min_y = (s_b / screen_h) * canvas_h
    sa_max_y = canvas_h - (s_t / screen_h) * canvas_h
    sa_w = sa_max_x - sa_min_x
    sa_h = sa_max_y - sa_min_y

    # Calculate LevelText: AnchorMin=(0.02, 0.9), AnchorMax=(0.18, 0.985), pos=(0, 0), size=(0, 0)
    # Inside SafeAreaContainer:
    lvl_left = sa_min_x + 0.02 * sa_w
    lvl_right = sa_min_x + 0.18 * sa_w
    lvl_bottom = sa_min_y + 0.90 * sa_h
    lvl_top = sa_min_y + 0.985 * sa_h

    # PauseButton: AnchorMin=(0.915, 0.895), AnchorMax=(0.985, 0.985), pos=(0, 11)
    pause_left = sa_min_x + 0.915 * sa_w
    pause_right = sa_min_x + 0.985 * sa_w
    pause_bottom = sa_min_y + 0.895 * sa_h + 11
    pause_top = sa_min_y + 0.985 * sa_h + 11

    # UndoButton: AnchorMin=(0, 0), AnchorMax=(0, 0), pos=(122, 21), size=(96, 93.8), pivot=(0, 0)
    undo_left = sa_min_x + 122
    undo_right = undo_left + 96
    undo_bottom = sa_min_y + 21
    undo_top = undo_bottom + 93.8

    # RestartButton: AnchorMin=(0.5, 0.5), AnchorMax=(0.5, 0.5), pos=(7, -413), size=(293.6, 132.3), pivot=(0.5, 0.5)
    rst_center_x = sa_min_x + 0.5 * sa_w + 7
    rst_center_y = sa_min_y + 0.5 * sa_h - 413
    rst_left = rst_center_x - 293.6 * 0.5
    rst_right = rst_center_x + 293.6 * 0.5
    rst_bottom = rst_center_y - 132.3 * 0.5
    rst_top = rst_center_y + 132.3 * 0.5

    print(f"[{device_name}] ({screen_w}x{screen_h}, aspect {aspect:.2f}, match {match}):")
    print(f"  Canvas: {canvas_w:.1f} x {canvas_h:.1f} | SafeArea W: {sa_w:.1f}, H: {sa_h:.1f}")
    print(f"  LevelText X: [{lvl_left:.1f} .. {lvl_right:.1f}] (Left cutout margin: {lvl_left:.1f}px)")
    print(f"  PauseButton X: [{pause_left:.1f} .. {pause_right:.1f}] (Right margin: {canvas_w - pause_right:.1f}px)")
    print(f"  UndoButton X: [{undo_left:.1f} .. {undo_right:.1f}], Y: [{undo_bottom:.1f} .. {undo_top:.1f}]")
    print(f"  RestartButton Y: [{rst_bottom:.1f} .. {rst_top:.1f}] (Distance from bottom: {rst_bottom:.1f}px)\n")

devices = [
    ("Apple iPad Mini 4", 2048, 1536, (0, 0, 0, 0)),
    ("Apple iPhone 12 (notch)", 2532, 1170, (132, 132, 63, 0)),
    ("Google Pixel 5 (punch hole)", 2340, 1080, (136, 0, 0, 0)),
    ("Samsung Galaxy Note20 Ultra", 3088, 1440, (120, 120, 48, 0)),
    ("Standard 16:9 Android", 1920, 1080, (0, 0, 0, 0))
]

for d in devices:
    test_original_layout(*d)
