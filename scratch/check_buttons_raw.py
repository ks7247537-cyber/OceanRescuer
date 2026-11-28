import re

with open('Assets/Scenes/MainMenuScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

for bname in ['PlayButton', 'ShopButton', 'SettingsButton', 'CoinPanel', 'GemPanel']:
    for m in re.finditer(r'--- !u!1 &(\d+)\nGameObject:.*?m_Name:\s*' + bname + r'\b(.*?)(?=\n--- |\Z)', text, re.DOTALL):
        gid = m.group(1)
        comps = re.findall(r'component:\s*\{fileID:\s*(\d+)\}', m.group(2))
        for cid in comps:
            rt_m = re.search(r'--- !u!224 &' + cid + r'\nRectTransform:(.*?)(?=\n--- |\Z)', text, re.DOTALL)
            if rt_m:
                print(f"=== {bname} (GO {gid}) ===")
                for l in rt_m.group(1).split('\n'):
                    if any(k in l for k in ['Anchor', 'AnchoredPosition', 'SizeDelta', 'Pivot']):
                        print(" ", l.strip())
