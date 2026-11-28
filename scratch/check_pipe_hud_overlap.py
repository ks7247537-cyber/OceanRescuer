# Calculate exact world and canvas coordinates of all 9x5 pipes vs RestartButton, PowerUpDock, CompanionAbilityHUD, PressureHUD, SonarHUD

cam_half_h = 3.2
cam_half_w = 3.2 * (16.0 / 9.0) # 5.68889
ppu = 1080.0 / (cam_half_h * 2.0) # 168.75 px per world unit

def world_to_canvas(wx, wy):
    cx = 960.0 + wx * ppu
    cy = 540.0 + wy * ppu
    return cx, cy

# Col 4, Row 0 pipe center:
p_wx = 0.0
p_wy = -2.0
pcx, pcy = world_to_canvas(p_wx, p_wy)
# pipe size 1.0 unit = 168.75 px
pipe_rect = (pcx - 84.375, pcy - 84.375, 168.75, 168.75)
print(f"Col 4, Row 0 Pipe bounds in canvas: x=[{pipe_rect[0]:.1f}, {pipe_rect[0]+pipe_rect[2]:.1f}], y=[{pipe_rect[1]:.1f}, {pipe_rect[1]+pipe_rect[3]:.1f}]")

# RestartButton bounds:
# amin=(0.5, 0.5), apos=(7.0, -413.0), size=(293.63, 132.27), pivot=(0.5, 0.5)
rb_cx = 960.0 + 7.0
rb_cy = 540.0 - 413.0
rb_rect = (rb_cx - 293.63/2, rb_cy - 132.27/2, 293.63, 132.27)
print(f"RestartButton bounds in canvas:       x=[{rb_rect[0]:.1f}, {rb_rect[0]+rb_rect[2]:.1f}], y=[{rb_rect[1]:.1f}, {rb_rect[1]+rb_rect[3]:.1f}]")

# Check intersection
overlap_y = min(pipe_rect[1]+pipe_rect[3], rb_rect[1]+rb_rect[3]) - max(pipe_rect[1], rb_rect[1])
overlap_x = min(pipe_rect[0]+pipe_rect[2], rb_rect[0]+rb_rect[2]) - max(pipe_rect[0], rb_rect[0])

if overlap_x > 0 and overlap_y > 0:
    print(f"[!] OVERLAP CONFIRMED: RestartButton overlaps Pipe(4, 0) by {overlap_x:.1f} px horizontally and {overlap_y:.1f} px vertically!")
else:
    print("[OK] No overlap.")
