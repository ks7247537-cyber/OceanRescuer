import re, shutil

scene_path = 'Assets/Scenes/GameplayScene.unity'
backup_path = 'Assets/Scenes/GameplayScene.unity.bak'
shutil.copyfile(backup_path, scene_path) # restore clean backup first

with open(scene_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Update HUD_Canvas GameObject (963312467) component list
text = re.sub(
    r'(--- !u!1 &963312467\nGameObject:.*?m_Component:\n)(.*?)(\n  m_Layer:)',
    r'\g<1>  - component: {fileID: 963312468}\n  - component: {fileID: 963312471}\n  - component: {fileID: 963312470}\n  - component: {fileID: 963312469}\n  - component: {fileID: 963312472}\g<3>',
    text, flags=re.DOTALL
)

# 2. Update SafeAreaContainer GameObject (777200001) component list
text = re.sub(
    r'(--- !u!1 &777200001\nGameObject:.*?m_Component:\n)(.*?)(\n  m_Layer:)',
    r'\g<1>  - component: {fileID: 777200002}\n  - component: {fileID: 777200003}\g<3>',
    text, flags=re.DOTALL
)

# 3. Update HUD_Canvas RectTransform (963312468) children
new_canvas_children = '''  - {fileID: 610871076}
  - {fileID: 777200002}
  - {fileID: 1992876804}
  - {fileID: 502234133}
  - {fileID: 1894854931}
  - {fileID: 888300002}'''

text = re.sub(
    r'(--- !u!224 &963312468\nRectTransform:.*?m_Children:\n)(.*?)(\n  m_Father:)',
    r'\g<1>' + new_canvas_children + r'\g<3>',
    text, flags=re.DOTALL
)

# 4. Update SafeAreaContainer RectTransform (777200002) children
new_sa_children = '''  - {fileID: 909502708}
  - {fileID: 1480965196}
  - {fileID: 888100002}
  - {fileID: 837839885}
  - {fileID: 888200002}
  - {fileID: 357536372}
  - {fileID: 94527102}
  - {fileID: 777300002}
  - {fileID: 239041178}
  - {fileID: 777200011}
  - {fileID: 777400002}
  - {fileID: 777500002}'''

text = re.sub(
    r'(--- !u!224 &777200002\nRectTransform:.*?m_Children:\n)(.*?)(\n  m_Father:)',
    r'\g<1>' + new_sa_children + r'\g<3>',
    text, flags=re.DOTALL
)

# Helper function to replace RectTransform geometry for a given block id
def update_rect_transform(content, fid, father_fid, amin, amax, pos, size, pivot):
    pattern = rf'(--- !u!224 &{fid}\nRectTransform:.*?)(?=\n--- !u!|\Z)'
    match = re.search(pattern, content, re.DOTALL)
    if not match:
        raise ValueError(f'Block 224 &{fid} not found!')
    
    block = match.group(1)
    
    # Replace Father
    block = re.sub(r'm_Father: \{fileID: [0-9]+\}', f'm_Father: {{fileID: {father_fid}}}', block)
    # Replace AnchorMin
    block = re.sub(r'm_AnchorMin: \{.*?\}', f'm_AnchorMin: {{{amin}}}', block)
    # Replace AnchorMax
    block = re.sub(r'm_AnchorMax: \{.*?\}', f'm_AnchorMax: {{{amax}}}', block)
    # Replace AnchoredPosition
    block = re.sub(r'm_AnchoredPosition: \{.*?\}', f'm_AnchoredPosition: {{{pos}}}', block)
    # Replace SizeDelta
    block = re.sub(r'm_SizeDelta: \{.*?\}', f'm_SizeDelta: {{{size}}}', block)
    # Replace Pivot
    block = re.sub(r'm_Pivot: \{.*?\}', f'm_Pivot: {{{pivot}}}', block)
    
    content = content[:match.start(1)] + block + content[match.end(1):]
    return content

# 5. Update layouts
text = update_rect_transform(text, '610871076', '963312468', 'x: 0, y: 1', 'x: 1, y: 1', 'x: 0, y: 0', 'x: 0, y: 96', 'x: 0.5, y: 1')
text = update_rect_transform(text, '909502708', '777200002', 'x: 0, y: 1', 'x: 0, y: 1', 'x: 24, y: -18', 'x: 210, y: 56', 'x: 0, y: 1')
text = update_rect_transform(text, '1480965196', '777200002', 'x: 0, y: 1', 'x: 0, y: 1', 'x: 244, y: -18', 'x: 220, y: 56', 'x: 0, y: 1')
text = update_rect_transform(text, '888100002', '777200002', 'x: 0.5, y: 1', 'x: 0.5, y: 1', 'x: 0, y: -18', 'x: 260, y: 58', 'x: 0.5, y: 1')
text = update_rect_transform(text, '837839885', '777200002', 'x: 1, y: 1', 'x: 1, y: 1', 'x: -349, y: -18', 'x: 230, y: 58', 'x: 1, y: 1')
text = update_rect_transform(text, '888200002', '777200002', 'x: 1, y: 1', 'x: 1, y: 1', 'x: -104, y: -18', 'x: 230, y: 58', 'x: 1, y: 1')
text = update_rect_transform(text, '357536372', '777200002', 'x: 1, y: 1', 'x: 1, y: 1', 'x: -24, y: -18', 'x: 64, y: 64', 'x: 1, y: 1')

text = update_rect_transform(text, '94527102', '777200002', 'x: 0, y: 0', 'x: 0, y: 0', 'x: 24, y: 18', 'x: 88, y: 88', 'x: 0, y: 0')
text = update_rect_transform(text, '777300002', '777200002', 'x: 0, y: 0', 'x: 0, y: 0', 'x: 139, y: 15', 'x: 405, y: 110', 'x: 0, y: 0')
text = update_rect_transform(text, '239041178', '777200002', 'x: 0.5, y: 0', 'x: 0.5, y: 0', 'x: 0, y: 18', 'x: 200, y: 76', 'x: 0.5, y: 0')
text = update_rect_transform(text, '777200011', '777200002', 'x: 1, y: 0', 'x: 1, y: 0', 'x: -24, y: 15', 'x: 480, y: 140', 'x: 1, y: 0')
text = update_rect_transform(text, '777500002', '777200002', 'x: 0, y: 0', 'x: 0, y: 0', 'x: 554, y: 15', 'x: 112, y: 108', 'x: 0, y: 0')

# 6. Append new components
new_blocks = '''--- !u!114 &777200003
MonoBehaviour:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {fileID: 0}
  m_PrefabInstance: {fileID: 0}
  m_PrefabAsset: {fileID: 0}
  m_GameObject: {fileID: 777200001}
  m_Enabled: 1
  m_EditorHideFlags: 0
  m_Script: {fileID: 11500000, guid: 775e55954238a694c92c006d4db6f4cc, type: 3}
  m_Name: 
  m_EditorClassIdentifier: 
  applyLeft: 1
  applyRight: 1
  applyTop: 1
  applyBottom: 1
  simulateInEditor: 0
  simulatedLeftCutout: 80
  simulatedRightCutout: 80
--- !u!114 &963312472
MonoBehaviour:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {fileID: 0}
  m_PrefabInstance: {fileID: 0}
  m_PrefabAsset: {fileID: 0}
  m_GameObject: {fileID: 963312467}
  m_Enabled: 1
  m_EditorHideFlags: 0
  m_Script: {fileID: 11500000, guid: 1bc326dbd6c44d329f88f1451d91f08a, type: 3}
  m_Name: 
  m_EditorClassIdentifier: 
  referenceAspect: 1.7777778
  referenceResolution: {x: 1920, y: 1080}
  horizontalPadding: 24
  verticalPadding: 18
  safeAreaContainer: {fileID: 777200002}
  topBarBackground: {fileID: 610871076}
  levelTextRect: {fileID: 909502708}
  movesTextRect: {fileID: 1480965196}
  energyBadgeRect: {fileID: 888100002}
  coinPanelRect: {fileID: 837839885}
  gemPanelRect: {fileID: 888200002}
  pauseButtonRect: {fileID: 357536372}
  undoButtonRect: {fileID: 94527102}
  restartButtonRect: {fileID: 239041178}
  powerUpDockRect: {fileID: 777300002}
  companionHudRect: {fileID: 777200011}
  deepOceanPressureRect: {fileID: 777400002}
  deepOceanSonarRect: {fileID: 777500002}
  pausePanelRect: {fileID: 1992876804}
  winPanelRect: {fileID: 502234133}
  failPanelRect: {fileID: 1894854931}
  rewardPanelRect: {fileID: 888300002}
'''

text = text.rstrip() + '\n' + new_blocks

with open(scene_path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Successfully applied all responsive UI transformations to GameplayScene.unity!')
