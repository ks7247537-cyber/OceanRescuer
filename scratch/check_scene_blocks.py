with open('Assets/Scenes/GameplayScene.unity', 'r', encoding='utf-8') as f:
    text = f.read()

import re
blocks = re.findall(r'--- !u!([0-9]+) &([0-9]+)\n(.*?)(?=\n--- !u!|\Z)', text, re.DOTALL)
objects = {fid: (uid, body) for uid, fid, body in blocks}

print('HUD_Canvas (963312467):')
print(objects['963312467'][1])
print('SafeAreaContainer (777200001):')
print(objects['777200001'][1])
