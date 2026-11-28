import re

def dump_mechanics(path):
    txt = open(path, encoding='utf-8').read()
    fields = ['levelNumber', 'levelName', 'worldName', 'difficulty', 'activeCreature', 'abilityUses',
              'sourceCell', 'sinkCell', 'maxMoves', 'targetMovesFor3Stars', 'requiresSonar', 'ambientPressure']
    info = {}
    for f in fields:
        m = re.search(rf'^\s*{f}:\s*(.*)$', txt, re.M)
        info[f] = m.group(1).strip() if m else ''
    lists = ['valves', 'gates', 'obstacles', 'pressureLocks', 'oxygenLeaks', 'currentBoosters',
             'routeDiversions', 'abyssalTremors', 'abyssalDarknessZones', 'abyssalBeacons',
             'ancientRunes', 'energyRelics', 'ancientSeals']
    # Also check alternate field names in LevelData.cs!
    lists2 = ['boosters', 'abyssalDarkness', 'tremors', 'diversions', 'beacons']
    mech = {}
    for l in lists + lists2:
        m = re.search(rf'^\s*{l}:\s*(.*)$', txt, re.M)
        if m:
            val = m.group(1).strip()
            if val == '' or val != '[]':
                # capture block
                bm = re.search(rf'^\s*{l}:\n(.*?)(?=\n  [a-zA-Z]|\Z)', txt, re.M | re.S)
                if bm and bm.group(1).strip():
                    mech[l] = bm.group(1).strip()
                elif val not in ('[]', '', '0'):
                    mech[l] = val
    return info, mech

for world in ['CoralReef', 'DeepOcean', 'LostCity']:
    print(f'================ {world} ================')
    for i in range(1, 13):
        p = f'Assets/Resources/Levels/{world}/Level_{i:02d}.asset'
        info, mech = dump_mechanics(p)
        print(f'L{i:02d} | {info["levelName"]:22s} | {info["difficulty"]:6s} | cr={info["activeCreature"]} ab={info["abilityUses"]} | src={info["sourceCell"]} snk={info["sinkCell"]} | 3*={info["targetMovesFor3Stars"]} max={info["maxMoves"]}')
        if mech:
            for k, v in mech.items():
                print(f'    [{k}]: ' + v.replace('\n', ' '))
