import glob

needles = ['TopBar', 'RestartButton', 'UndoButton', 'SafeAreaContainer', 'HUD_Canvas', 'LevelText', 'MovesText']
for s in glob.glob('Assets/Script/**/*.cs', recursive=True):
    with open(s, 'r', encoding='utf-8') as f:
        c = f.read()
    found = [n for n in needles if f'"{n}"' in c]
    if found:
        print(s, found)
