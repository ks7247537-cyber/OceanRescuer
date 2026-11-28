import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects

for s in ['Assets/Scenes/WorldSelectionScene.unity', 'Assets/Scenes/LevelSelectionScene.unity']:
    print(f"\n=======================================================")
    print(f"HIERARCHY: {s}")
    print(f"=======================================================")
    gos, rects, buttons, texts = parse_scene_rects(s)
    
    root_rid = None
    for rid, r in rects.items():
        if r['parent_id'] == '0' or r['parent_id'] not in rects:
            if 'canvas' in gos.get(r['gid'], '').lower():
                root_rid = rid
                break

    def print_rec(rid, indent=0):
        r = rects[rid]
        name = gos.get(r['gid'], r['gid'])
        btn = "[BTN] " if r['gid'] in buttons else ""
        print(f"{'  '*indent}- {btn}{name} (amin={r['amin']}, amax={r['amax']}, apos={r['apos']}, size={r['sdelta']}, pivot={r['pivot']})")
        for ch in r['children']:
            if ch in rects:
                print_rec(ch, indent+1)

    if root_rid:
        print_rec(root_rid)
