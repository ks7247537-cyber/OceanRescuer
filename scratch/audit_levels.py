import os, re

def parse_level_asset(path):
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    def get_int(key, default=0):
        m = re.search(rf'^\s*{key}:\s*(-?\d+)', text, re.M)
        return int(m.group(1)) if m else default
    def get_float(key, default=0.0):
        m = re.search(rf'^\s*{key}:\s*(-?[\d.]+)', text, re.M)
        return float(m.group(1)) if m else default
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
        m2 = re.search(rf'^\s*{key}:\s*([0-9a-fA-F]+)', text, re.M)
        if m2 and m2.group(1).strip():
            h = m2.group(1).strip()
            vals = []
            for i in range(0, len(h), 8):
                chunk = h[i:i+8]
                val = int.from_bytes(bytes.fromhex(chunk), 'little', signed=True)
                vals.append(val)
            return vals
        return []

    def count_block_items(section_name):
        m = re.search(rf'^\s*{section_name}:\s*(\[\])?\n((?:\s+-[\s\S]*?)?)(?=^\s*[a-zA-Z0-9_]+:|\Z)', text, re.M)
        if not m or m.group(1) == '[]':
            return []
        block = m.group(2)
        items = re.findall(r'^\s+- (.*(?:\n\s{4,}.*)*)', block, re.M)
        return items

    return {
        'path': path,
        'levelNumber': get_int('levelNumber'),
        'levelName': get_str('levelName'),
        'worldName': get_str('worldName'),
        'difficulty': get_str('difficulty'),
        'activeCreature': get_int('activeCreature'),
        'abilityUses': get_int('abilityUses'),
        'cols': get_int('cols', 9),
        'rows': get_int('rows', 5),
        'sourceCell': get_vec2('sourceCell'),
        'sinkCell': get_vec2('sinkCell'),
        'maxMoves': get_int('maxMoves'),
        'targetMovesFor3Stars': get_int('targetMovesFor3Stars'),
        'pipeTypes': get_array('pipeTypes'),
        'initialRotations': get_array('initialRotations'),
        'solutionRotations': get_array('solutionRotations'),
        'abyssalDarkness': get_float('abyssalDarkness'),
        'valves': count_block_items('valves'),
        'gates': count_block_items('gates'),
        'boosters': count_block_items('boosters'),
        'oxygenLeaks': count_block_items('oxygenLeaks'),
        'tremors': count_block_items('tremors'),
        'diversions': count_block_items('diversions'),
        'beacons': count_block_items('beacons'),
        'ancientRunes': count_block_items('ancientRunes'),
        'energyRelics': count_block_items('energyRelics'),
        'ancientSeals': count_block_items('ancientSeals'),
    }

creatures = ['Clownfish', 'Turtle', 'Octopus', 'Jellyfish']
for folder in ['CoralReef', 'DeepOcean', 'LostCity']:
    print(f'\n=== {folder} ===')
    for i in range(1, 13):
        p = f'Assets/Resources/Levels/{folder}/Level_{i:02d}.asset'
        d = parse_level_asset(p)
        active = sum(1 for x in d['pipeTypes'] if x >= 0)
        s_cnt = sum(1 for x in d['pipeTypes'] if x == 0)
        e_cnt = sum(1 for x in d['pipeTypes'] if x == 1)
        t_cnt = sum(1 for x in d['pipeTypes'] if x == 2)
        c_cnt = sum(1 for x in d['pipeTypes'] if x == 3)
        cr = creatures[d['activeCreature']] if 0 <= d['activeCreature'] < 4 else str(d['activeCreature'])
        extras = []
        if d['valves']: extras.append(f"V={len(d['valves'])}")
        if d['gates']: extras.append(f"G={len(d['gates'])}")
        if d['boosters']: extras.append(f"B={len(d['boosters'])}")
        if d['oxygenLeaks']: extras.append(f"L={len(d['oxygenLeaks'])}")
        if d['tremors']: extras.append(f"Tr={len(d['tremors'])}")
        if d['diversions']: extras.append(f"Div={len(d['diversions'])}")
        if d['beacons']: extras.append(f"Bc={len(d['beacons'])}")
        if d['ancientRunes']: extras.append(f"Rn={len(d['ancientRunes'])}")
        if d['energyRelics']: extras.append(f"Rl={len(d['energyRelics'])}")
        if d['ancientSeals']: extras.append(f"Sl={len(d['ancientSeals'])}")
        if d['abyssalDarkness'] > 0: extras.append(f"Dk={d['abyssalDarkness']}")
        print(f"L{i:02d} {d['levelName']:22s} | {d['difficulty']:9s} | src={d['sourceCell']} snk={d['sinkCell']} | max={d['maxMoves']:2d} 3*={d['targetMovesFor3Stars']:2d} | act={active:2d} (S{s_cnt}/E{e_cnt}/T{t_cnt}/X{c_cnt}) | {cr}({d['abilityUses']}) | {' '.join(extras)}")
