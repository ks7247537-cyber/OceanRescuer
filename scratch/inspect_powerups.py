with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

import re
blocks = re.findall(r'--- !u!([0-9]+) &([0-9]+)\n(.*?)(?=\n--- !u!|\Z)', text, re.DOTALL)
objects = {fid: (uid, body) for uid, fid, body in blocks}

def inspect_rt(fid):
    if fid in objects:
        _, b = objects[fid]
        m_go = re.search(r'm_GameObject: \{fileID: ([0-9]+)\}', b)
        name = '?'
        if m_go and m_go.group(1) in objects:
            name = re.search(r'm_Name: (.*?)\n', objects[m_go.group(1)][1]).group(1)
        pos = re.search(r'm_AnchoredPosition: \{(.*?)\}', b)
        size = re.search(r'm_SizeDelta: \{(.*?)\}', b)
        amin = re.search(r'm_AnchorMin: \{(.*?)\}', b)
        amax = re.search(r'm_AnchorMax: \{(.*?)\}', b)
        p = pos.group(1) if pos else ''
        s = size.group(1) if size else ''
        mi = amin.group(1) if amin else ''
        ma = amax.group(1) if amax else ''
        print(f'{name:25} | min: {mi} | max: {ma} | pos: {p} | size: {s}')

inspect_rt('777300002') # PowerUpDock
inspect_rt('777300022') # HintButton
inspect_rt('777300082') # WrenchButton
inspect_rt('777300142') # ExtraMovesButton
inspect_rt('777200011') # CompanionAbilityHUD
