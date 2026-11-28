import re

with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

docs = text.split('\n--- !u!')

gos = {}
images = {}
texts = {}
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
    elif tid == '114':
        gm = re.search(r'm_GameObject:\s*\{fileID:\s*(\d+)\}', body)
        sm = re.search(r'm_Script:\s*\{fileID:\s*[^,]+,\s*guid:\s*([a-f0-9]+)', body)
        gid = gm.group(1) if gm else None
        guid = sm.group(1) if sm else None
        if guid == 'fe87c0e1cc204ed48ad3b37840f39efc': # Image
            rc = re.search(r'm_RaycastTarget:\s*(\d+)', body)
            images[gid] = rc.group(1) if rc else '1'
        elif guid == 'f4688fdb7df04437aeb418b961361dc5': # TextMeshProUGUI
            rc = re.search(r'm_RaycastTarget:\s*(\d+)', body)
            texts[gid] = rc.group(1) if rc else '1'
        elif guid == '4e29b1a8efbd4b44bb3f3716e73f07ff': # Button
            buttons[gid] = True

hud_names = [
    'PowerUpDock', 'DockBackground', 'HintButton', 'WrenchButton', 'ExtraMovesButton',
    'CompanionAbilityHUD', 'AbilityPanelBackground', 'PanelDecoration', 'CompanionIconContainer',
    'AbilityInformation', 'ChargesContainer', 'ChargesBackground',
    'DeepOceanPressureHUD', 'PressurePanel', 'PressureGauge', 'GaugeBackground',
    'DeepOceanSonarHUD', 'SonarPanel', 'SonarButton', 'ButtonBackground',
    'RestartButton'
]

print(f"{'GameObject':26} | {'IsButton':8} | {'Image Raycast':13} | {'Text Raycast':12}")
print("-" * 65)
for fid, name in gos.items():
    if name in hud_names:
        is_btn = fid in buttons
        img_rc = images.get(fid, 'No Image')
        txt_rc = texts.get(fid, 'No Text')
        print(f"{name:26} | {str(is_btn):8} | {img_rc:13} | {txt_rc:12}")
