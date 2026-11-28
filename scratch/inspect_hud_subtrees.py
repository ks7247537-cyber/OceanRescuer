import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/GameplayScene.unity')

def inspect_subtree(root_name):
    # find rid
    target_rid = None
    for rid, r in rects.items():
        if gos.get(r['gid']) == root_name and r['parent_id'] != '0':
            target_rid = rid
            break
    if not target_rid:
        print(f"Could not find {root_name}")
        return

    print(f"\n==================== SUBTREE: {root_name} ====================")
    def print_rec(rid, indent=0):
        r = rects[rid]
        name = gos.get(r['gid'], r['gid'])
        btn = "[BTN] " if r['gid'] in buttons else ""
        print(f"{'  '*indent}- {btn}{name} | amin={r['amin']}, amax={r['amax']}, apos={r['apos']}, size={r['sdelta']}, pivot={r['pivot']}")
        for ch in r['children']:
            if ch in rects:
                print_rec(ch, indent+1)
    print_rec(target_rid)

inspect_subtree('RestartButton')
inspect_subtree('PowerUpDock')
inspect_subtree('CompanionAbilityHUD')
inspect_subtree('DeepOceanPressureHUD')
inspect_subtree('DeepOceanSonarHUD')
