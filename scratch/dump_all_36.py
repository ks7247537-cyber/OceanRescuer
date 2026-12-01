import os, re, filecmp

def parse_level(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    def get_int(key, default=0):
        m = re.search(rf'^\s*{key}:\s*(-?\d+)', text, re.M)
        return int(m.group(1)) if m else default
    def get_str(key, default=''):
        m = re.search(rf'^\s*{key}:\s*(.*)', text, re.M)
        return m.group(1).strip() if m else default
    def get_vec2(key):
        m = re.search(rf'^\s*{key}:\s*\{{x:\s*(-?\d+),\s*y:\s*(-?\d+)\}}', text, re.M)
        return (int(m.group(1)), int(m.group(2))) if m else (0,0)
    def get_array(key):
        m = re.search(rf'^\s*{key}:\n((?:\s+- -?\d+\n)+)', text, re.M)
        if m:
            return [int(x.strip()) for x in re.findall(r'-?\d+', m.group(1))]
        return []
    def get_section(name):
        m = re.search(rf'^\s*{name}:(.*?)(?=^\s*[a-zA-Z0-9_]+:|\Z)', text, re.M | re.S)
        return m.group(1).strip() if m else ''

    return {
        'levelNumber': get_int('levelNumber'),
        'levelName': get_str('levelName'),
        'difficulty': get_str('difficulty'),
        'activeCreature': get_int('activeCreature'),
        'abilityUses': get_int('abilityUses'),
        'sourceCell': get_vec2('sourceCell'),
        'sinkCell': get_vec2('sinkCell'),
        'maxMoves': get_int('maxMoves'),
        'targetMovesFor3Stars': get_int('targetMovesFor3Stars'),
        'pipeTypes': get_array('pipeTypes'),
        'initialRotations': get_array('initialRotations'),
        'solutionRotations': get_array('solutionRotations'),
        'valves': get_section('valves'),
        'gates': get_section('gates'),
        'boosters': get_section('boosters'),
        'oxygenLeaks': get_section('oxygenLeaks'),
        'tremors': get_section('tremors'),
        'diversions': get_section('diversions'),
        'beacons': get_section('beacons'),
        'ancientRunes': get_section('ancientRunes'),
        'energyRelics': get_section('energyRelics'),
        'ancientSeals': get_section('ancientSeals'),
    }

# Check diffs between CoralReef/Level_01..12 and root Level_01..12
print("=== Mirror Check ===")
for i in range(1, 13):
    a = f'Assets/Resources/Levels/CoralReef/Level_{i:02d}.asset'
    b = f'Assets/Resources/Levels/Level_{i:02d}.asset'
    print(f'Coral L{i:02d} vs Root L{i:02d}:', 'IDENTICAL' if filecmp.cmp(a, b) else 'DIFFERENT')
for i in range(1, 13):
    a = f'Assets/Resources/Levels/DeepOcean/Level_{i:02d}.asset'
    b = f'Assets/Resources/Levels/Level_{i+12:02d}.asset'
    print(f'Deep L{i:02d} vs Root L{i+12:02d}:', 'IDENTICAL' if filecmp.cmp(a, b) else 'DIFFERENT')

# Print detailed layout & specials for sample levels + all specials
BASE = [
    [False, True, False, True],   # 0 Straight
    [False, False, True, True],   # 1 Elbow
    [True, True, False, True],    # 2 T
    [True, True, True, True],     # 3 Cross
]
def sym(pt, rot):
    if pt < 0: return '.'
    if pt == 0: return '─' if rot%2==0 else '│'
    if pt == 1: return ['┐','┘','└','┌'][rot%4]
    if pt == 2: return ['┴','├','┬','┤'][rot%4]
    if pt == 3: return '┼'
    return '?'

for folder in ['CoralReef', 'DeepOcean', 'LostCity']:
    print(f'\n==================== {folder} ====================')
    for i in range(1, 13):
        p = f'Assets/Resources/Levels/{folder}/Level_{i:02d}.asset'
        d = parse_level(p)
        print(f'\n--- {folder} L{i:02d}: {d["levelName"]} (max={d["maxMoves"]}, 3*={d["targetMovesFor3Stars"]}, src={d["sourceCell"]}, snk={d["sinkCell"]}) ---')
        for r in range(4, -1, -1):
            row_init = ''
            row_sol = ''
            for c in range(9):
                idx = r*9 + c
                pt = d['pipeTypes'][idx]
                ir = d['initialRotations'][idx]
                sr = d['solutionRotations'][idx]
                ch_i = sym(pt, ir)
                ch_s = sym(pt, sr)
                if (c, r) == d['sourceCell']: ch_i = ch_s = 'S'
                if (c, r) == d['sinkCell']: ch_i = ch_s = 'E'
                row_init += ch_i + ' '
                row_sol += ch_s + ' '
            print(f'y={r}: INIT [ {row_init}]   SOL [ {row_sol}]')
        for k in ['valves','gates','boosters','oxygenLeaks','tremors','diversions','beacons','ancientRunes','energyRelics','ancientSeals']:
            if d[k] and d[k] != '[]':
                print(f'  {k}: {d[k]}')
