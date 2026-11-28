import os, re

scenes = [
    'Assets/Scenes/SplashScene.unity',
    'Assets/Scenes/MainMenuScene.unity',
    'Assets/Scenes/WorldSelectionScene.unity',
    'Assets/Scenes/LevelSelectionScene.unity',
    'Assets/Scenes/GameplayScene.unity',
    'Assets/Scenes/Level01.unity'
]

# CanvasScaler GUID: 0cd44c1031e13a943bb63640046fad76
# EventSystem GUID: 76c392e42b5098c458856cdf6ecaaaa1
# StandaloneInputModule GUID: 4f231c4fb786f3946a6b90b886c48677
# InputSystemUIInputModule GUID: 016105e1047f5d143a47d2bdd3b754ff
# UISafeAreaHandler GUID: 775e55954238a694c92c006d4db6f4cc

for s in scenes:
    print(f'==============================\nScene: {s}\n==============================')
    if not os.path.exists(s):
        print("Does not exist!")
        continue
    with open(s, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    docs = content.split('\n--- !u!')
    gos = {}
    canvases = []
    scalers = []
    event_systems = []
    sims = []
    isuis = []
    safe_areas = []

    for d in docs:
        if not d.strip():
            continue
        lines = d.split('\n', 2)
        header = lines[0] # e.g. "1 &12345" or "114 &67890"
        parts = header.split('&')
        if len(parts) < 2:
            continue
        type_id = parts[0].strip()
        file_id = parts[1].strip()
        body = lines[2] if len(lines) > 2 else ""

        if type_id == '1': # GameObject
            m = re.search(r'm_Name:\s*([^\n\r]+)', body)
            name = m.group(1).strip() if m else file_id
            gos[file_id] = name
        elif type_id == '223': # Canvas
            gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
            rm = re.search(r'm_RenderMode:\s*(\d+)', body)
            gid = gm.group(1) if gm else None
            canvases.append((file_id, gid, rm.group(1) if rm else '0'))
        elif type_id == '114': # MonoBehaviour
            gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
            sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
            gid = gm.group(1) if gm else None
            guid = sm.group(1) if sm else None
            
            if guid == '0cd44c1031e13a943bb63640046fad76': # CanvasScaler
                scale_mode = re.search(r'm_UiScaleMode:\s*(\d+)', body)
                ref_res = re.search(r'm_ReferenceResolution:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
                match_wh = re.search(r'm_MatchWidthOrHeight:\s*([^ \n\r]+)', body)
                match_mode = re.search(r'm_ScreenMatchMode:\s*(\d+)', body)
                ref_ppu = re.search(r'm_ReferencePixelsPerUnit:\s*([^ \n\r]+)', body)
                scalers.append((file_id, gid, scale_mode.group(1) if scale_mode else None,
                                (ref_res.group(1), ref_res.group(2)) if ref_res else None,
                                match_mode.group(1) if match_mode else None,
                                match_wh.group(1) if match_wh else None,
                                ref_ppu.group(1) if ref_ppu else None))
            elif guid == '76c392e42b5098c458856cdf6ecaaaa1': # EventSystem
                event_systems.append((file_id, gid))
            elif guid == '4f231c4fb786f3946a6b90b886c48677': # StandaloneInputModule
                sims.append((file_id, gid))
            elif guid == '016105e1047f5d143a47d2bdd3b754ff': # InputSystemUIInputModule
                isuis.append((file_id, gid))
            elif guid == '775e55954238a694c92c006d4db6f4cc': # UISafeAreaHandler
                safe_areas.append((file_id, gid))

    print(f'Canvases: {len(canvases)}')
    for cid, gid, rm in canvases:
        rm_str = ['ScreenSpaceOverlay', 'ScreenSpaceCamera', 'WorldSpace'][int(rm)] if rm.isdigit() and int(rm) < 3 else rm
        print(f'  Canvas on "{gos.get(gid, gid)}" -> RenderMode: {rm_str}')

    print(f'CanvasScalers: {len(scalers)}')
    for cid, gid, sm, rr, mm, mwh, ppu in scalers:
        sm_str = ['ConstantPixelSize', 'ScaleWithScreenSize', 'ConstantPhysicalSize'][int(sm)] if sm and sm.isdigit() and int(sm) < 3 else sm
        mm_str = ['MatchWidthOrHeight', 'Expand', 'Shrink'][int(mm)] if mm and mm.isdigit() and int(mm) < 3 else mm
        print(f'  CanvasScaler on "{gos.get(gid, gid)}" -> Mode: {sm_str}, RefRes: {rr}, MatchMode: {mm_str}, MatchWH: {mwh}, RefPPU: {ppu}')

    print(f'EventSystems: {len(event_systems)} on {[gos.get(g, g) for _, g in event_systems]}')
    print(f'InputModules: StandaloneInputModule on {[gos.get(g, g) for _, g in sims]}, InputSystemUIInputModule on {[gos.get(g, g) for _, g in isuis]}')
    print(f'UISafeAreaHandler: {len(safe_areas)} on {[gos.get(g, g) for _, g in safe_areas]}')
    print()
