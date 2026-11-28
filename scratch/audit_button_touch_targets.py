import os, re, sys

def get_scene_buttons(scene_path):
    with open(scene_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    docs = content.split('\n--- !u!')
    gos = {}
    rects = {}
    buttons = {}

    for d in docs:
        if not d.strip(): continue
        lines = d.split('\n', 2)
        parts = lines[0].split('&')
        if len(parts) < 2: continue
        tid, fid = parts[0].strip(), parts[1].strip()
        body = lines[2] if len(lines) > 2 else ""

        if tid == '1':
            m = re.search(r'm_Name:\s*([^\n\r]+)', body)
            gos[fid] = m.group(1).strip() if m else fid
        elif tid == '224':
            gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
            gid = gm.group(1) if gm else None
            father = re.search(r'm_Father:\s*\{fileID:\s*(\d+)\}', body)
            parent_id = father.group(1) if father else None
            children = re.findall(r'-\s*\{fileID:\s*(\d+)\}', body)
            amin = re.search(r'm_AnchorMin:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
            amax = re.search(r'm_AnchorMax:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
            apos = re.search(r'm_AnchoredPosition:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
            sdelta = re.search(r'm_SizeDelta:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
            pivot = re.search(r'm_Pivot:\s*\{x:\s*([^,]+),\s*y:\s*([^}]+)\}', body)
            scale = re.search(r'm_LocalScale:\s*\{x:\s*([^,]+),\s*y:\s*([^,]+),\s*z:\s*([^}]+)\}', body)
            rects[fid] = {
                'fid': fid, 'gid': gid, 'parent_id': parent_id, 'children': children,
                'amin': (float(amin.group(1)), float(amin.group(2))) if amin else (0.5, 0.5),
                'amax': (float(amax.group(1)), float(amax.group(2))) if amax else (0.5, 0.5),
                'apos': (float(apos.group(1)), float(apos.group(2))) if apos else (0, 0),
                'sdelta': (float(sdelta.group(1)), float(sdelta.group(2))) if sdelta else (0, 0),
                'pivot': (float(pivot.group(1)), float(pivot.group(2))) if pivot else (0.5, 0.5),
                'scale': (float(scale.group(1)), float(scale.group(2))) if scale else (1.0, 1.0)
            }
        elif tid == '114':
            gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
            sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
            if sm and sm.group(1) == '4e29b1a8efbd4b44bb3f3716e73f07ff': # Button
                interactable = re.search(r'm_Interactable:\s*(\d+)', body)
                buttons[gm.group(1) if gm else ''] = interactable.group(1) if interactable else '1'

    # find root
    root_rid = None
    for rid, r in rects.items():
        if r['parent_id'] == '0' or r['parent_id'] not in rects:
            if 'canvas' in gos.get(r['gid'], '').lower():
                root_rid = rid
                break

    computed = {}
    if root_rid:
        computed[root_rid] = (0, 0, 1920, 1080, 1.0, 1.0)
        def traverse(rid):
            r = rects[rid]
            px, py, pw, ph, psx, psy = computed[r['parent_id']]
            amin, amax = r['amin'], r['amax']
            la = px + amin[0] * pw
            ra = px + amax[0] * pw
            ba = py + amin[1] * ph
            ta = py + amax[1] * ph
            w = (ra - la) + r['sdelta'][0]
            h = (ta - ba) + r['sdelta'][1]
            cx = la + (ra - la) * r['pivot'][0] + r['apos'][0]
            cy = ba + (ta - ba) * r['pivot'][1] + r['apos'][1]
            x = cx - w * r['pivot'][0]
            y = cy - h * r['pivot'][1]
            sx = psx * r['scale'][0]
            sy = psy * r['scale'][1]
            computed[rid] = (x, y, w, h, sx, sy)
            for ch in r['children']:
                if ch in rects:
                    traverse(ch)
        for ch in rects[root_rid]['children']:
            if ch in rects:
                traverse(ch)

    # Collect button hit areas
    btn_list = []
    for rid, box in computed.items():
        gid = rects[rid]['gid']
        if gid in buttons:
            name = gos.get(gid, gid)
            x, y, w, h, sx, sy = box
            eff_w = abs(w * sx)
            eff_h = abs(h * sy)
            btn_list.append({
                'name': name,
                'gid': gid,
                'canvas_pos': (x, y),
                'canvas_size': (w, h),
                'scale': (sx, sy),
                'eff_size_1080p': (eff_w, eff_h),
                'eff_size_900p': (eff_w * (900.0/1080.0), eff_h * (900.0/1080.0)),
                'eff_size_720p': (eff_w * (720.0/1080.0), eff_h * (720.0/1080.0)),
            })
    return btn_list

for sc_name, sc_path in [
    ('GameplayScene', 'Assets/Scenes/GameplayScene.unity'),
    ('MainMenuScene', 'Assets/Scenes/MainMenuScene.unity'),
    ('WorldSelectionScene', 'Assets/Scenes/WorldSelectionScene.unity'),
    ('LevelSelectionScene', 'Assets/Scenes/LevelSelectionScene.unity'),
]:
    btns = get_scene_buttons(sc_path)
    print(f"\n=======================================================")
    print(f"BUTTON HIT TARGET AUDIT: {sc_name} ({len(btns)} buttons)")
    print(f"=======================================================")
    print(f"{'Button Name':22} | {'1080p (px)':14} | {'900p (px)':14} | {'720p (px)':14} | Status (<48px on 720p)")
    print("-" * 80)
    for b in btns:
        w1080, h1080 = b['eff_size_1080p']
        w900, h900 = b['eff_size_900p']
        w720, h720 = b['eff_size_720p']
        min_dim_720 = min(w720, h720)
        status = "CRITICAL (<36px)" if min_dim_720 < 36 else ("WARNING (<48px)" if min_dim_720 < 48 else "PASS")
        print(f"{b['name'][:22]:22} | {w1080:5.1f} x {h1080:5.1f} | {w900:5.1f} x {h900:5.1f} | {w720:5.1f} x {h720:5.1f} | {status}")
