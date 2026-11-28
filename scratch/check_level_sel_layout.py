import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/LevelSelectionScene.unity')

root_canvas_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'LevelSelCanvas'][0]

computed = {root_canvas_rid: (0, 0, 1920, 1080)}

def traverse(rid):
    r = rects[rid]
    pbox = computed[r['parent_id']]
    box = compute_rect(r['amin'], r['amax'], r['apos'], r['sdelta'], r['pivot'], pbox)
    computed[rid] = box
    for ch in r['children']:
        if ch in rects:
            traverse(ch)

for ch in rects[root_canvas_rid]['children']:
    traverse(ch)

for name in ['WorldSwitchBtn', 'BackButton', 'WorldNavigationHeader', 'Level_1', 'Level_4', 'Level_12']:
    for rid, box in computed.items():
        gid = rects[rid]['gid']
        if gos.get(gid) == name:
            print(f"{name:22}: x={box[0]:.1f}, y={box[1]:.1f}, w={box[2]:.1f}, h={box[3]:.1f}, right_edge={box[0]+box[2]:.1f}")
