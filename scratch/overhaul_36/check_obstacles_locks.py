import glob, os, re

for p in sorted(glob.glob('Assets/Resources/Levels/**/*.asset', recursive=True)):
    txt = open(p, encoding='utf-8').read()
    ac_m = re.search(r'activeCreature:\s*(\d+)', txt)
    uses_m = re.search(r'abilityUses:\s*(\d+)', txt)
    dark_m = re.search(r'abyssalDarkness:\s*([0-9.]+)', txt)
    ac = int(ac_m.group(1)) if ac_m else -1
    uses = int(uses_m.group(1)) if uses_m else -1
    dark = float(dark_m.group(1)) if dark_m else 0.0

    gates_sec = re.search(r'  gates:(.*?)\n  [a-zA-Z]+:', txt, re.S)
    gates = []
    if gates_sec:
        for blk in re.split(r'\n  - ', gates_sec.group(1)):
            if not blk.strip():
                continue
            gp = re.search(r'gridPos:\s*\{x:\s*(\d+),\s*y:\s*(\d+)\}', blk)
            gt = re.search(r'gateType:\s*(\d+)', blk)
            ic = re.search(r'isConcealed:\s*(\d+)', blk)
            lv = re.search(r'linkedValvePos:\s*\{x:\s*(-?\d+),\s*y:\s*(-?\d+)\}', blk)
            io = re.search(r'isInitiallyOpen:\s*(\d+)', blk)
            rp = re.search(r'requiredPressure:\s*(\d+)', blk)
            if gp and gt:
                gates.append({
                    'pos': (int(gp.group(1)), int(gp.group(2))),
                    'type': int(gt.group(1)),
                    'conc': int(ic.group(1)) if ic else 0,
                    'open': int(io.group(1)) if io else 0,
                    'lv': (int(lv.group(1)), int(lv.group(2))) if lv else (-1, -1),
                    'rp': int(rp.group(1)) if rp else 0,
                })

    valves_sec = re.search(r'  valves:(.*?)\n  [a-zA-Z]+:', txt, re.S)
    valves = []
    if valves_sec:
        for blk in re.split(r'\n  - ', valves_sec.group(1)):
            if not blk.strip():
                continue
            vp = re.search(r'gridPos:\s*\{x:\s*(\d+),\s*y:\s*(\d+)\}', blk)
            vt = re.search(r'valveType:\s*(\d+)', blk)
            if vp and vt:
                valves.append(((int(vp.group(1)), int(vp.group(2))), int(vt.group(1))))

    # GateType: 0=LockedGate, 1=PressureGate, 2=ElectricGate, 3=BreakableRock, 4=InkedHazard, 5=PressureLockGate
    # Creature: 0=Clownfish, 1=Turtle, 2=Octopus, 3=Jellyfish
    req_map = {2: 3, 3: 1, 4: 2}
    issues = []
    conc_leaks = len(re.findall(r'isConcealed:\s*1', txt))
    if conc_leaks > 0:
        issues.append(f'CONCEALED_COUNT={conc_leaks}')
    ability_gates_needed = 0
    for g in gates:
        if g['type'] in req_map and g['open'] == 0:
            if req_map[g['type']] != ac:
                issues.append(f"MISMATCH@{g['pos']}(gt={g['type']},needs={req_map[g['type']]},has={ac})")
            else:
                ability_gates_needed += 1
        if g['type'] == 0 and g['open'] == 0:
            matching_v = [v for v in valves if v[0] == g['lv'] and v[1] == 0]
            any_onoff = [v for v in valves if v[1] == 0]
            if g['lv'] == (-1, -1) and not any_onoff:
                issues.append(f"LOCKED_GATE_NO_VALVE@{g['pos']}")
            elif g['lv'] != (-1, -1) and not matching_v:
                issues.append(f"LOCKED_GATE_BAD_LV@{g['pos']}(lv={g['lv']},valves={valves})")
    if ability_gates_needed > uses:
        issues.append(f"NOT_ENOUGH_USES(need={ability_gates_needed},uses={uses})")
    if issues or dark > 0 or 'DeepOcean' in p:
        rel = os.path.relpath(p, 'Assets/Resources/Levels')
        g_str = [(g['pos'], g['type'], g['conc'], g['open'], g['lv'], g['rp']) for g in gates]
        print(f"{rel}: creature={ac} uses={uses} dark={dark} gates={g_str} valves={valves} => {issues}")
