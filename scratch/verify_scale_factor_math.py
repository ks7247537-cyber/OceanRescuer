# Verify scaleFactor math across all resolutions and cutouts

def calc_element_shift(sw, sh, safe_x_min, safe_x_max, orig_amin_x, orig_amax_x, orig_offset_min_x, orig_offset_max_x):
    aspect = sw / float(sh)
    # CanvasScaler: ref (1920, 1080), match = (aspect < 1.777 ? 0 : 1)
    match = 0.0 if aspect < 1.777 else 1.0
    scale_factor = (sh / 1080.0) if match == 1.0 else (sw / 1920.0)
    canvas_w = sw / scale_factor

    inset_left_canvas = safe_x_min / scale_factor
    inset_right_canvas = (sw - safe_x_max) / scale_factor

    # Shift calculation
    off_min_x = orig_offset_min_x
    off_max_x = orig_offset_max_x

    if orig_amin_x < 0.5:
        off_min_x += inset_left_canvas
        off_max_x += inset_left_canvas
    elif orig_amax_x > 0.5:
        off_min_x -= inset_right_canvas
        off_max_x -= inset_right_canvas

    # Left and Right edges in canvas units:
    canvas_left = orig_amin_x * canvas_w + off_min_x
    canvas_right = orig_amax_x * canvas_w + off_max_x

    # In screen pixels:
    screen_left = canvas_left * scale_factor
    screen_right = canvas_right * scale_factor

    return screen_left, screen_right, screen_right - screen_left

# Test BackButton: amin=(0.02, 0.88), amax=(0.08, 0.98), offsetMin=(0, 0), offsetMax=(0, 0)
for label, sw, sh, s_xmin, s_xmax in [
    ("1080p Standard", 1920, 1080, 0, 1920),
    ("900p Standard", 1600, 900, 0, 1600),
    ("720p Standard", 1280, 720, 0, 1280),
    ("2400x1080 (Left Cutout 80px)", 2400, 1080, 80, 2400),
    ("2400x1080 (Left Cutout 120px)", 2400, 1080, 120, 2400),
    ("2400x1080 (Right Cutout 120px)", 2400, 1080, 0, 2280),
]:
    s_l, s_r, s_w = calc_element_shift(sw, sh, s_xmin, s_xmax, 0.02, 0.08, 0.0, 0.0)
    clearance = s_l - s_xmin
    print(f"{label:30} -> Screen X: [{s_l:6.1f}, {s_r:6.1f}], Width: {s_w:5.1f}px, Clearance: {clearance:5.1f}px")
