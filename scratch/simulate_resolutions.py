import os, re

def compute_rect(amin, amax, apos, sdelta, pivot, parent_rect):
    # parent_rect: (x, y, w, h)
    px, py, pw, ph = parent_rect
    # anchor bounds
    left_anchor = px + amin[0] * pw
    right_anchor = px + amax[0] * pw
    bottom_anchor = py + amin[1] * ph
    top_anchor = py + amax[1] * ph

    # base width and height from anchors + sizeDelta
    width = (right_anchor - left_anchor) + sdelta[0]
    height = (top_anchor - bottom_anchor) + sdelta[1]

    # center or pivot position
    cx = left_anchor + (right_anchor - left_anchor) * pivot[0] + apos[0]
    cy = bottom_anchor + (top_anchor - bottom_anchor) * pivot[1] + apos[1]

    # rect bounds
    x = cx - width * pivot[0]
    y = cy - height * pivot[1]

    return (x, y, width, height)

def parse_scene_rects(scene_path):
    with open(scene_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    docs = content.split('\n--- !u!')
    gos = {}
    rects = {}
    buttons = {}
    texts = {}

    for d in docs:
        if not d.strip():
            continue
        lines = d.split('\n', 2)
        parts = lines[0].split('&')
        if len(parts) < 2:
            continue
        type_id = parts[0].strip()
        file_id = parts[1].strip()
        body = lines[2] if len(lines) > 2 else ""

        if type_id == '1':
            m = re.search(r'm_Name:\s*([^\n\r]+)', body)
            gos[file_id] = m.group(1).strip() if m else file_id
        elif type_id == '224':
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
            rects[file_id] = {
                'file_id': file_id,
                'gid': gid,
                'parent_id': parent_id,
                'children': children,
                'amin': (float(amin.group(1)), float(amin.group(2))) if amin else (0.5, 0.5),
                'amax': (float(amax.group(1)), float(amax.group(2))) if amax else (0.5, 0.5),
                'apos': (float(apos.group(1)), float(apos.group(2))) if apos else (0, 0),
                'sdelta': (float(sdelta.group(1)), float(sdelta.group(2))) if sdelta else (0, 0),
                'pivot': (float(pivot.group(1)), float(pivot.group(2))) if pivot else (0.5, 0.5),
            }
        elif type_id == '114':
            gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
            sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
            gid = gm.group(1) if gm else None
            guid = sm.group(1) if sm else None
            if guid == '4e29b1a8efbd4b44bb3f3716e73f07ff': # Button
                buttons[gid] = True
            elif guid == 'f4688fdb7df04437aeb418b961361dc5': # TextMeshProUGUI
                tm = re.search(r'm_text:\s*([^\n\r]+)', body)
                fsm = re.search(r'm_fontSize:\s*([^\n\r]+)', body)
                texts[gid] = {'text': tm.group(1) if tm else '', 'fontSize': fsm.group(1) if fsm else ''}

    return gos, rects, buttons, texts

def simulate_canvas(scene_path, screen_w, screen_h, safe_insets=(0,0,0,0)):
    # safe_insets: (left, right, bottom, top) in screen pixels
    gos, rects, buttons, texts = parse_scene_rects(scene_path)
    
    # CanvasScaler: ref (1920, 1080), matchWidthOrHeight = 0.5 (or 1.0 if UISafeAreaHandler)
    aspect = screen_w / screen_h
    # In standard CanvasScaler with ScaleWithScreenSize:
    # scaleFactor = 2^(log2(screen_w / 1920)*(1-m) + log2(screen_h / 1080)*m)
    # for 16:9, scaleFactor = screen_w / 1920 = screen_h / 1080
    scale_factor = screen_h / 1080.0 # for 16:9, screen_w/1920 == screen_h/1080
    canvas_w = screen_w / scale_factor
    canvas_h = screen_h / scale_factor

    # Find Root Canvas
    root_canvas_rid = None
    for rid, rdata in rects.items():
        if rdata['parent_id'] == '0' or rdata['parent_id'] not in rects:
            gname = gos.get(rdata['gid'], '')
            if 'canvas' in gname.lower():
                root_canvas_rid = rid
                break

    if not root_canvas_rid:
        return {}

    computed_rects = {} # rid -> (x, y, w, h)
    computed_rects[root_canvas_rid] = (0, 0, canvas_w, canvas_h)

    def traverse(rid):
        rdata = rects[rid]
        gid = rdata['gid']
        gname = gos.get(gid, '')
        parent_rid = rdata['parent_id']
        parent_box = computed_rects.get(parent_rid, (0, 0, canvas_w, canvas_h))

        # Check if this is SafeAreaContainer
        amin = rdata['amin']
        amax = rdata['amax']
        if gname == 'SafeAreaContainer' and any(safe_insets):
            # Safe area insets in normalized coordinates
            sl, sr, sb, st = safe_insets
            amin = (sl / screen_w, sb / screen_h)
            amax = (1.0 - sr / screen_w, 1.0 - st / screen_h)

        box = compute_rect(amin, amax, rdata['apos'], rdata['sdelta'], rdata['pivot'], parent_box)
        computed_rects[rid] = box

        for ch_rid in rdata['children']:
            if ch_rid in rects:
                traverse(ch_rid)

    for ch_rid in rects[root_canvas_rid]['children']:
        if ch_rid in rects:
            traverse(ch_rid)

    # Return key elements
    results = []
    for rid, box in computed_rects.items():
        if rid == root_canvas_rid:
            continue
        gid = rects[rid]['gid']
        gname = gos.get(gid, '')
        is_btn = gid in buttons
        txt_data = texts.get(gid)
        results.append({
            'name': gname,
            'is_button': is_btn,
            'box': box, # (x, y, w, h)
            'text': txt_data['text'] if txt_data else None,
            'fontSize': txt_data['fontSize'] if txt_data else None,
            'screen_box': (box[0]*scale_factor, box[1]*scale_factor, box[2]*scale_factor, box[3]*scale_factor)
        })
    return results

print("Simulator module loaded successfully.")
