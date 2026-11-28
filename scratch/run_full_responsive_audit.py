import os, sys, re
sys.path.insert(0, '.')
from scratch.simulate_resolutions import simulate_canvas

resolutions = [
    ("1920x1080 (16:9 Reference)", 1920, 1080, (0, 0, 0, 0)),
    ("1600x900 (16:9 Mid)", 1600, 900, (0, 0, 0, 0)),
    ("1280x720 (16:9 Low)", 1280, 720, (0, 0, 0, 0)),
    ("2400x1080 (20:9 Modern Wide + Notch)", 2400, 1080, (120, 0, 0, 0)),
    ("1920x1200 (16:10 Tablet)", 1920, 1200, (0, 0, 0, 0)),
]

scenes = [
    ("GameplayScene", "Assets/Scenes/GameplayScene.unity"),
    ("MainMenuScene", "Assets/Scenes/MainMenuScene.unity"),
    ("WorldSelectionScene", "Assets/Scenes/WorldSelectionScene.unity"),
    ("LevelSelectionScene", "Assets/Scenes/LevelSelectionScene.unity"),
]

for sc_name, sc_path in scenes:
    print(f"\n=======================================================")
    print(f"AUDITING SCENE: {sc_name}")
    print(f"=======================================================")

    for rname, sw, sh, insets in resolutions:
        elements = simulate_canvas(sc_path, sw, sh, insets)
        
        # Check overlaps, clipping, small buttons
        buttons = [e for e in elements if e['is_button']]
        
        # Check button hit targets (< 48x48 screen pixels is suboptimal for touch)
        small_buttons = []
        for b in buttons:
            sb = b['screen_box']
            # minimum dimension
            if sb[2] < 44 or sb[3] < 44:
                small_buttons.append((b['name'], sb[2], sb[3]))

        # Check clipping outside screen
        clipped = []
        for e in elements:
            sb = e['screen_box']
            # if significantly out of bounds (margin of 5px)
            if sb[0] < -5 or (sb[0] + sb[2]) > sw + 5 or sb[1] < -5 or (sb[1] + sb[3]) > sh + 5:
                # ignore background panels that are supposed to stretch or decorations
                if not any(k in e['name'].lower() for k in ['background', 'bg', 'overlay', 'canvas', 'decor', 'innerframe']):
                    clipped.append((e['name'], sb))

        # Check overlaps among interactive buttons
        overlaps = []
        for i in range(len(buttons)):
            for j in range(i + 1, len(buttons)):
                b1 = buttons[i]
                b2 = buttons[j]
                # If one is parent/child of another, skip
                # Check rect intersection
                r1 = b1['screen_box']
                r2 = b2['screen_box']
                # intersect test
                if (r1[0] < r2[0] + r2[2] and r1[0] + r1[2] > r2[0] and
                    r1[1] < r2[1] + r2[3] and r1[1] + r1[3] > r2[1]):
                    # only if both are active in same context (e.g. not pause button vs resume button in hidden pause panel)
                    overlaps.append((b1['name'], b2['name']))

        print(f"\n--- Resolution: {rname} ---")
        print(f"  Total Interactive Buttons: {len(buttons)}")
        if small_buttons:
            print(f"  [!] Touch Target Warnings (< 44px screen): {small_buttons[:5]}")
        else:
            print(f"  [OK] All buttons meet touch target threshold (>= 44px).")
            
        if clipped:
            print(f"  [!] Elements Clipped/Out of Screen: {[c[0] for c in clipped[:5]]}")
        else:
            print(f"  [OK] No unauthorized out-of-screen clipping.")

        if overlaps:
            print(f"  [!] Button Overlaps Detected: {overlaps[:5]}")
        else:
            print(f"  [OK] No active button collisions.")
