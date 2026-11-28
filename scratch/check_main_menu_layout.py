import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/MainMenuScene.unity')

root_canvas_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'MainMenuCanvas'][0]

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

for name in ['PlayButton', 'ShopButton', 'SettingsButton', 'CoinPanel', 'GemPanel', 'CoinIcon', 'GemIcon', 'Logo']:
    for rid, box in computed.items():
        gid = rects[rid]['gid']
        if gos.get(gid) == name:
            print(f"{name:15}: x={box[0]:.1f}, y={box[1]:.1f}, w={box[2]:.1f}, h={box[3]:.1f}")
