import os, re

def inspect_modals():
    print("=== CHECKING MODAL POPUPS AND RAYCAST BLOCKERS ===")
    scenes = [
        ('GameplayScene', 'Assets/Scenes/GameplayScene.unity', ['PausePanel', 'LevelCompletePanel', 'LevelFailedPanel', 'RewardPopupPanel']),
        ('MainMenuScene', 'Assets/Scenes/MainMenuScene.unity', ['SettingsPanel', 'ShopPanel'])
    ]

    for sc_name, sc_path, panels in scenes:
        with open(sc_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        docs = content.split('\n--- !u!')
        gos = {}
        images = {}
        for d in docs:
            lines = d.split('\n', 2)
            parts = lines[0].split('&')
            if len(parts) < 2: continue
            tid, fid = parts[0].strip(), parts[1].strip()
            body = lines[2] if len(lines) > 2 else ""
            if tid == '1':
                m = re.search(r'm_Name:\s*([^\n\r]+)', body)
                gos[fid] = m.group(1).strip() if m else fid
            elif tid == '114':
                gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
                sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
                if sm and sm.group(1) == 'fe87c0e1cc204ed48ad3b37840f39efc': # Image
                    rc = re.search(r'm_RaycastTarget:\s*(\d+)', body)
                    images[gm.group(1) if gm else ''] = rc.group(1) if rc else '1'

        for p in panels:
            # find gid of panel
            pgid = [gid for gid, name in gos.items() if name == p]
            if pgid:
                has_img = pgid[0] in images
                rc_target = images.get(pgid[0], 'None')
                print(f"[{sc_name}] Modal '{p}': Has Image component={has_img}, RaycastTarget={rc_target}")
            else:
                print(f"[{sc_name}] Modal '{p}': NOT FOUND")

inspect_modals()
