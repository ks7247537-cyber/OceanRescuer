import os, re

with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8', errors='ignore') as f:
    content = f.read()

docs = content.split('\n--- !u!')

gos = {}
rects = {} # file_id -> {gid, parent, children, anchorMin, anchorMax, anchoredPosition, sizeDelta, pivot}
buttons = {}
texts = {}
images = {}
scripts = {}

for d in docs:
    if not d.strip():
        continue
    lines = d.split('\n', 2)
    header = lines[0]
    parts = header.split('&')
    if len(parts) < 2:
        continue
    type_id = parts[0].strip()
    file_id = parts[1].strip()
    body = lines[2] if len(lines) > 2 else ""

    if type_id == '1': # GameObject
        m = re.search(r'm_Name:\s*([^\n\r]+)', body)
        gos[file_id] = m.group(1).strip() if m else file_id
    elif type_id == '224': # RectTransform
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
            'gid': gid,
            'parent_id': parent_id,
            'children': children,
            'amin': (float(amin.group(1)), float(amin.group(2))) if amin else (0,0),
            'amax': (float(amax.group(1)), float(amax.group(2))) if amax else (0,0),
            'apos': (float(apos.group(1)), float(apos.group(2))) if apos else (0,0),
            'sdelta': (float(sdelta.group(1)), float(sdelta.group(2))) if sdelta else (0,0),
            'pivot': (float(pivot.group(1)), float(pivot.group(2))) if pivot else (0.5,0.5),
        }
    elif type_id == '114': # MonoBehaviour
        gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
        sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
        gid = gm.group(1) if gm else None
        guid = sm.group(1) if sm else None
        if guid == '4e29b1a8efbd4b44bb3f3716e73f07ff': # Button
            # targetGraphic, interactable
            buttons[gid] = True
        elif guid == 'f4688fdb7df04437aeb418b961361dc5': # TextMeshProUGUI
            # font size, text, raycastTarget
            tm = re.search(r'm_text:\s*([^\n\r]+)', body)
            fsm = re.search(r'm_fontSize:\s*([^\n\r]+)', body)
            rcm = re.search(r'm_RaycastTarget:\s*(\d+)', body)
            texts[gid] = {'text': tm.group(1) if tm else '', 'fontSize': fsm.group(1) if fsm else '', 'raycast': rcm.group(1) if rcm else '1'}
        elif guid == 'fe87c0e1cc204ed48ad3b37840f39efc': # Image
            rcm = re.search(r'm_RaycastTarget:\s*(\d+)', body)
            images[gid] = {'raycast': rcm.group(1) if rcm else '1'}

# Let's map RectTransforms by GameObject ID
gid_to_rect = {v['gid']: (k, v) for k, v in rects.items()}

# Find HUD_Canvas RectTransform
hud_canvas_gid = None
for gid, name in gos.items():
    if name == 'HUD_Canvas':
        hud_canvas_gid = gid
        break

print(f'HUD_Canvas GameObject ID: {hud_canvas_gid}')

def print_tree(rect_id, indent=0):
    rdata = rects.get(rect_id)
    if not rdata:
        return
    gid = rdata['gid']
    name = gos.get(gid, gid)
    btn_flag = "[BUTTON] " if gid in buttons else ""
    txt_info = f" [TEXT: '{texts[gid]['text']}' size={texts[gid]['fontSize']}]" if gid in texts else ""
    print(f"{'  '*indent}- {btn_flag}{name} (amin={rdata['amin']}, amax={rdata['amax']}, apos={rdata['apos']}, size={rdata['sdelta']}){txt_info}")
    for ch_id in rdata['children']:
        print_tree(ch_id, indent+1)

if hud_canvas_gid and hud_canvas_gid in gid_to_rect:
    hud_rect_id = gid_to_rect[hud_canvas_gid][0]
    print_tree(hud_rect_id)
