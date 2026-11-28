with open('Assets/Script/GameplayHUD.cs', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        if 'RestartButton' in line or 'HUD_Canvas' in line:
            print(f'{i}: {line.strip()}')
