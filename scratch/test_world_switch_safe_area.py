def test_world_switch_safe_area(sw, sh, safe_x_min, safe_x_max):
    aspect = sw / float(sh)
    match = 0.0 if aspect < 1.777 else 1.0
    scale_factor = (sh / 1080.0) if match == 1.0 else (sw / 1920.0)
    canvas_w = sw / scale_factor
    canvas_h = sh / scale_factor

    # WorldSwitchBtn:
    # amin = (0.97, 0.94), amax = (0.97, 0.94), pivot = (1.0, 1.0), size = (282.6738, 74.57), apos = (0, 18.57)
    ra = 0.97 * canvas_w
    btn_w = 282.6738
    orig_left = ra - btn_w
    orig_right = ra

    inset_right_canvas = ((sw - safe_x_max) / scale_factor)

    # Shift left by inset_right_canvas
    shifted_left = orig_left - inset_right_canvas
    shifted_right = orig_right - inset_right_canvas

    screen_left = shifted_left * scale_factor
    screen_right = shifted_right * scale_factor

    print(f"WorldSwitchBtn on Screen {sw}x{sh} (Notch right={sw - safe_x_max}px):")
    print(f"  Canvas X: [{shifted_left:.1f}, {shifted_right:.1f}]")
    print(f"  Screen X: [{screen_left:.1f}, {screen_right:.1f}]")
    print(f"  Notch Clearance: Right edge is {safe_x_max - screen_right:.1f}px inside safe area.")
    print()

test_world_switch_safe_area(1920, 1080, 0, 1920)
test_world_switch_safe_area(2400, 1080, 0, 2280) # 120px right notch
