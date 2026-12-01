import os, re

def get_meta_map():
    guid_to_path = {}
    for root, dirs, files in os.walk('Assets'):
        for f in files:
            if f.endswith('.meta'):
                p = os.path.join(root, f)
                with open(p, 'r', encoding='utf-8', errors='ignore') as fl:
                    c = fl.read()
                    m = re.search(r'guid:\s*([a-f0-9]{32})', c)
                    if m:
                        guid_to_path[m.group(1)] = p[:-5]
    return guid_to_path

guid_map = get_meta_map()

for scene in ['Assets/Scenes/GameplayScene.unity', 'Assets/Scenes/MainMenuScene.unity']:
    print(f'=== Scene: {scene} ===')
    with open(scene, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Find all GameObjects with Panel, Popup, Window, Card
    gos = re.findall(r'--- !u!1 &(\d+)\nGameObject:\n[\s\S]*?m_Component:\n([\s\S]*?)  m_Layer: \d+\n  m_Name: ([^\n]+)', text)
    for go_id, comps, name in gos:
        if any(k in name for k in ['Panel', 'Popup', 'Dialog', 'Card', 'Shop', 'Settings', 'Failed', 'Complete', 'Window']):
            # check image components
            for cid in re.findall(r'fileID: (\d+)', comps):
                cm = re.search(r'--- !u!\d+ &' + cid + r'\n([^\n]+)[\s\S]*?(?=--- !u!|\Z)', text)
                if cm and 'm_Sprite' in cm.group(0):
                    sm = re.search(r'guid:\s*([a-f0-9]{32})', cm.group(0))
                    if sm:
                        g = sm.group(1)
                        print(f'{name} -> {guid_map.get(g, g)}')
                    else:
                        print(f'{name} -> No sprite guid (default/null)')
