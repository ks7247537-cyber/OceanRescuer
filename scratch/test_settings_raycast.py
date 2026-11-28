import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects, compute_rect

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/MainMenuScene.unity')
root_rid = [rid for rid, r in rects.items() if gos.get(r['gid']) == 'MainMenuCanvas'][0]

computed = {root_rid: (0, 0, 1920.0, 1080.0)}
def traverse(rid):
    r = rects[rid]
    pbox = computed[r['parent_id']]
    box = compute_rect(r['amin'], r['amax'], r['apos'], r['sdelta'], r['pivot'], pbox)
    computed[rid] = box
    for ch in r['children']:
        if ch in rects:
            traverse(ch)
for ch in rects[root_rid]['children']:
    traverse(ch)

print("=== SETTINGS PANEL CONTROLS BOUNDS ===")
settings_controls = ['SettingsPanel', 'Background', 'PanelFrame', 'CloseButton', 'SoundOnButton', 'SoundOffButton', 'MusicOnButton', 'MusicOffButton']
for rid, box in computed.items():
    gid = rects[rid]['gid']
    name = gos.get(gid, '')
    if name in settings_controls and (name != 'Background' or 'SettingsPanel' in gos.get(rects.get(rects[rid]['parent_id'], {}).get('gid'), '')):
        print(f"  {name:16}: x=[{box[0]:6.1f}, {box[0]+box[2]:6.1f}], y=[{box[1]:6.1f}, {box[1]+box[3]:6.1f}]")

print("\n=== UNDERLYING MAIN MENU BUTTONS BOUNDS ===")
for name in ['PlayButton', 'ShopButton', 'SettingsButton']:
    for rid, box in computed.items():
        gid = rects[rid]['gid']
        if gos.get(gid) == name:
            print(f"  {name:16}: x=[{box[0]:6.1f}, {box[0]+box[2]:6.1f}], y=[{box[1]:6.1f}, {box[1]+box[3]:6.1f}]")
