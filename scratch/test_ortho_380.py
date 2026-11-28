ortho = 3.80
cam_y = -0.30
aspect = 16.0 / 9.0
half_w = ortho * aspect # 3.8 * (16/9) = 6.75556
ppu = 1080.0 / (2.0 * ortho) # 142.10526

def world_to_screen(wx, wy):
    sx = (wx - (-half_w)) * ppu
    sy = (wy - (cam_y - ortho)) * ppu
    return sx, sy

# 9x5 grid: col 0 to 8, row 0 to 4
col_bounds = {}
for c in range(9):
    wx = -4.0 + c * 1.0
    sx, _ = world_to_screen(wx, 0)
    col_bounds[c] = (sx - 0.5 * ppu, sx + 0.5 * ppu)

print("Grid Column Bounds (screen X):")
for c in range(9):
    print(f"  Col {c}: [{col_bounds[c][0]:.1f}, {col_bounds[c][1]:.1f}] px")

row_bounds = {}
for r in range(5):
    wy = -2.0 + r * 1.0
    _, sy = world_to_screen(0, wy)
    row_bounds[r] = (sy - 0.5 * ppu, sy + 0.5 * ppu)

print("\nGrid Row Bounds (screen Y):")
for r in range(5):
    print(f"  Row {r}: [{row_bounds[r][0]:.1f}, {row_bounds[r][1]:.1f}] px")

# Now check UI bounds in 1920x1080 canvas:
# RestartButton: x in [820.2, 1113.8], y in [60.9, 193.1]
# CompanionAbilityHUD: x in [1356.0, 1896.0], y in [-30.0, 225.8]
# DeepOceanPressureHUD: x in [1598.7, 1896.0], y in [192.0, 357.3]
# PowerUpDock: x in [494.0, 899.4], y in [-24.0, 160.0]
# SonarHUD: x in [342.0, 454.5], y in [11.0, 119.1]

print("\n=== OVERLAP CHECK AT Ortho=3.80, CamY=-0.30 ===")
# RestartButton vs Row 0:
# Row 0 Y is [227.4, 369.5]. RestartButton Y is [60.9, 193.1].
print(f"RestartButton Top ({193.1} px) vs Row 0 Bottom ({row_bounds[0][0]:.1f} px): CLEARANCE = {row_bounds[0][0] - 193.1:.1f} px")

# PowerUpDock vs Row 0:
print(f"PowerUpDock Top ({160.0} px) vs Row 0 Bottom ({row_bounds[0][0]:.1f} px): CLEARANCE = {row_bounds[0][0] - 160.0:.1f} px")

# TopBar vs Row 4:
print(f"TopBar Bottom ({972.0} px) vs Row 4 Top ({row_bounds[4][1]:.1f} px): CLEARANCE = {972.0 - row_bounds[4][1]:.1f} px")

# CompanionAbilityHUD:
# Y is [-30.0, 225.8].
# Row 0 Bottom is 227.4 px!
print(f"CompanionAbilityHUD Top ({225.8} px) vs Row 0 Bottom ({row_bounds[0][0]:.1f} px): CLEARANCE = {row_bounds[0][0] - 225.8:.1f} px")

# Now check DeepOceanPressureHUD:
# X is [1598.7, 1896.0]. Where is Col 8?
print(f"Col 8 X bounds: [{col_bounds[8][0]:.1f}, {col_bounds[8][1]:.1f}] px")
print(f"DeepOceanPressureHUD X bounds: [1598.7, 1896.0] px, Y bounds: [192.0, 357.3] px")
print(f"Row 0 Y: [{row_bounds[0][0]:.1f}, {row_bounds[0][1]:.1f}] px")
print(f"Row 1 Y: [{row_bounds[1][0]:.1f}, {row_bounds[1][1]:.1f}] px")
