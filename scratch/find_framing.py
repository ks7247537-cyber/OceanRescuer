# Simulate camera framing to find the perfect clearance
top_bar_bottom = 972.0 # 0.9 * 1080
restart_top = 193.1 # RestartButton top
dock_top = 160.0 # PowerUpDock top
companion_top = 225.8 # CompanionAbilityHUD top
pressure_top = 357.3 # DeepOceanPressureHUD top (only on right, cols 7-8)

# Grid has 9 columns, 5 rows.
# Width = 9.0 units (col 0 to 8: x in [-4.5, 4.5])
# Height = 5.0 units (row 0 to 4: y in [-2.5, 2.5])

print(f"{'Ortho':6} | {'CamY':6} | {'Row0 Bottom (px)':16} | {'Row4 Top (px)':14} | {'Bottom Clear':12} | {'Top Clear':10}")
print("-" * 75)

for ortho in [3.2, 3.4, 3.5, 3.6, 3.7, 3.8, 4.0]:
    for cam_y in [-0.6, -0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1, 0.2]:
        ppu = 1080.0 / (2.0 * ortho)
        y_min = cam_y - ortho
        y_max = cam_y + ortho
        row0_bottom = (-2.5 - y_min) * ppu
        row4_top = (+2.5 - y_min) * ppu
        
        # We want row0_bottom > restart_top (193.1) and row4_top < top_bar_bottom (972.0)
        bot_clear = row0_bottom - restart_top
        top_clear = top_bar_bottom - row4_top
        
        if bot_clear > -5 and top_clear > -5:
            print(f"{ortho:6.2f} | {cam_y:6.2f} | {row0_bottom:16.1f} | {row4_top:14.1f} | {bot_clear:12.1f} | {top_clear:10.1f}")
