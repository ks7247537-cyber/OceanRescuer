with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

import re
blocks = re.findall(r'--- !u!([0-9]+) &([0-9]+)\n(.*?)(?=\n--- !u!|\Z)', text, re.DOTALL)
objects = {fid: (uid, body) for uid, fid, body in blocks}

for fid in ['1992876804', '502234133', '1894854931', '888300002']:
    if fid in objects:
        _, b = objects[fid]
        m_go = re.search(r'm_GameObject: \{fileID: ([0-9]+)\}', b)
        name = '?'
        if m_go and m_go.group(1) in objects:
            name = re.search(r'm_Name: (.*?)\n', objects[m_go.group(1)][1]).group(1)
        print(name, b[:300])
