# Test Safe Area math for BackButton in WorldSelection and LevelSelection

# BackButton original in 1920x1080 canvas:
# amin = (0.02, 0.88), amax = (0.08, 0.98), apos = (0, 0), size = (0, 0)
# offsetMin = (0, 0), offsetMax = (0, 0)

def test_element_safe_area(sw, sh, safe_x_min, safe_x_max):
    aspect = sw / float(sh)
    # CanvasScaler: scaleWithScreenSize, ref (1920, 1080), matchWidthOrHeight = (aspect < 1.777 ? 0 : 1)
    match = 0.0 if aspect < 1.777 else 1.0
    scale_factor = (sh / 1080.0) if match == 1.0 else (sw / 1920.0)
    canvas_w = sw / scale_factor
    canvas_h = sh / scale_factor

    # BackButton anchor coordinates in canvas units
    la = 0.02 * canvas_w
    ra = 0.08 * canvas_w
    ba = 0.88 * canvas_h
    ta = 0.98 * canvas_h

    # Original position (offsetMin = 0, offsetMax = 0)
    orig_left = la
    orig_right = ra

    # Safe Area insets in canvas units
    inset_left_canvas = (safe_x_min / scale_factor)
    inset_right_canvas = ((sw - safe_x_max) / scale_factor)

    # Shifted position:
    # amin.x < 0.5 -> shift right by inset_left_canvas
    shifted_left = orig_left + inset_left_canvas
    shifted_right = orig_right + inset_left_canvas

    # Convert to screen pixels:
    screen_left = shifted_left * scale_factor
    screen_right = shifted_right * scale_factor
    btn_width_screen = screen_right - screen_left

    print(f"Screen {sw}x{sh} (Notch: left={safe_x_min}px, right={sw - safe_x_max}px):")
    print(f"  Canvas Size: {canvas_w:.1f} x {canvas_h:.1f}, ScaleFactor: {scale_factor:.3f}")
    print(f"  BackButton Canvas X: [{shifted_left:.1f}, {shifted_right:.1f}] (Width: {shifted_right - shifted_left:.1f})")
    print(f"  BackButton Screen X: [{screen_left:.1f}, {screen_right:.1f}] (Width: {btn_width_screen:.1f})")
    print(f"  Notch Clearance: Left edge is {screen_left - safe_x_min:.1f}px inside safe area.")
    print()

test_element_safe_area(1920, 1080, 0, 1920) # Standard 1080p (no notch)
test_element_safe_area(1600, 900, 0, 1600)   # Standard 900p (no notch)
test_element_safe_area(1280, 720, 0, 1280)   # Standard 720p (no notch)
test_element_safe_area(2400, 1080, 120, 2400) # 20:9 with 120px left punch-hole/notch
test_element_safe_area(2400, 1080, 0, 2280)   # 20:9 with 120px right punch-hole/notch
