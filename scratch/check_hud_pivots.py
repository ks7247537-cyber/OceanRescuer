import sys
sys.path.insert(0, '.')
from scratch.simulate_resolutions import parse_scene_rects

gos, rects, buttons, texts = parse_scene_rects('Assets/Scenes/GameplayScene.unity')

for name in ['RestartButton', 'PowerUpDock', 'CompanionAbilityHUD', 'DeepOceanPressureHUD', 'DeepOceanSonarHUD', 'TopBar']:
    for rid, r in rects.items():
        gid = r['gid']
        if gos.get(gid) == name:
            print(f"=== {name} ===")
            print(f"  amin={r['amin']}, amax={r['amax']}")
            print(f"  apos={r['apos']}, sdelta={r['sdelta']}")
            print(f"  pivot={r['pivot']}")
