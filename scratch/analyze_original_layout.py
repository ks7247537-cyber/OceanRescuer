with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

import re
blocks = re.findall(r'--- !u!([0-9]+) &([0-9]+)\n(.*?)(?=\n--- !u!|\Z)', text, re.DOTALL)
objects = {fid: (uid, body) for uid, fid, body in blocks}

def get_info(rt_fid):
    if rt_fid not in objects: return None
    b = objects[rt_fid][1]
    m_go = re.search(r'm_GameObject: \{fileID: ([0-9]+)\}', b)
    name = '?'
    if m_go and m_go.group(1) in objects:
        name = re.search(r'm_Name: (.*?)\n', objects[m_go.group(1)][1]).group(1)
    
    amin = re.search(r'm_AnchorMin: \{x: ([0-9\.\-]+), y: ([0-9\.\-]+)\}', b)
    amax = re.search(r'm_AnchorMax: \{x: ([0-9\.\-]+), y: ([0-9\.\-]+)\}', b)
    pos = re.search(r'm_AnchoredPosition: \{x: ([0-9\.\-]+), y: ([0-9\.\-]+)\}', b)
    size = re.search(r'm_SizeDelta: \{x: ([0-9\.\-]+), y: ([0-9\.\-]+)\}', b)
    pivot = re.search(r'm_Pivot: \{x: ([0-9\.\-]+), y: ([0-9\.\-]+)\}', b)
    father = re.search(r'm_Father: \{fileID: ([0-9]+)\}', b)
    
    return {
        'name': name,
        'fid': rt_fid,
        'father': father.group(1) if father else '0',
        'amin': (float(amin.group(1)), float(amin.group(2))) if amin else (0,0),
        'amax': (float(amax.group(1)), float(amax.group(2))) if amax else (0,0),
        'pos': (float(pos.group(1)), float(pos.group(2))) if pos else (0,0),
        'size': (float(size.group(1)), float(size.group(2))) if size else (0,0),
        'pivot': (float(pivot.group(1)), float(pivot.group(2))) if pivot else (0.5,0.5),
    }

# HUD_Canvas RectTransform is 963312468
# Let's inspect all children of HUD_Canvas and SafeAreaContainer
canvas_rt = objects['963312468'][1]
children = re.findall(r'- \{fileID: ([0-9]+)\}', canvas_rt)

print("Direct children of HUD_Canvas:")
for c in children:
    info = get_info(c)
    if info:
        print(f"  {info['name']:22} | Father: {info['father']} | Min: {info['amin']} | Max: {info['amax']} | Pos: {info['pos']} | Size: {info['size']} | Pivot: {info['pivot']}")
        if info['name'] == 'SafeAreaContainer':
            sa_children = re.findall(r'- \{fileID: ([0-9]+)\}', objects[c][1])
            for sac in sa_children:
                sainfo = get_info(sac)
                if sainfo:
                    print(f"    -> {sainfo['name']:20} | Min: {sainfo['amin']} | Max: {sainfo['amax']} | Pos: {sainfo['pos']} | Size: {sainfo['size']} | Pivot: {sainfo['pivot']}")
