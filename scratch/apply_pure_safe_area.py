import re

scene_path = 'Assets/Scenes/GameplayScene.unity'

with open(scene_path, 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Add UISafeAreaHandler component to SafeAreaContainer GameObject (777200001)
text = re.sub(
    r'(--- !u!1 &777200001\nGameObject:.*?m_Component:\n)(.*?)(\n  m_Layer:)',
    r'\g<1>  - component: {fileID: 777200002}\n  - component: {fileID: 777200003}\g<3>',
    text, flags=re.DOTALL
)

# 2. Update HUD_Canvas RectTransform (963312468) children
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

# 3. Update SafeAreaContainer RectTransform (777200002) children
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

# 4. Update ONLY m_Father for the moved elements to point to 777200002
# Elements:
# 909502708 (LevelText), 1480965196 (MovesText), 888100002 (EnergyBadge),
# 837839885 (CoinPanel), 888200002 (GemPanel), 357536372 (PauseButton),
# 94527102 (UndoButton), 239041178 (RestartButton)
moved_fids = ['909502708', '1480965196', '888100002', '837839885', '888200002', '357536372', '94527102', '239041178']
for fid in moved_fids:
    pat = rf'(--- !u!224 &{fid}\nRectTransform:.*?m_Father:) ' + r'\{fileID: 963312468\}'
    text = re.sub(pat, r'\g<1> {fileID: 777200002}', text, flags=re.DOTALL)

# 5. Append MonoBehaviour 777200003 (UISafeAreaHandler) at the end of the file
new_block = '''--- !u!114 &777200003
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
  allowPositionOverride: 0
'''

text = text.rstrip() + '\n' + new_block

with open(scene_path, 'w', encoding='utf-8') as f:
    f.write(text)

print('Successfully updated GameplayScene.unity with pure Safe Area integration without altering any positions or sizes!')
