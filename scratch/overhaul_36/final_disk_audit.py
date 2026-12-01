import os, sys, re, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from collections import deque
from exact_solver import (
    DIRS, OPP, has_op, simulate_flow_exact, compute_deep_ocean_psi, solve_global_min_moves
)

VALVE_NAMES = {0: 'OnOff', 1: 'Directional', 2: 'PressureRelease'}
GATE_NAMES = {
    0: 'LockedGate', 1: 'PressureGate', 2: 'ElectricGate',
    3: 'BreakableRock', 4: 'InkedHazard', 5: 'PressureLockGate',
    6: 'TempleDoor', 7: 'StoneBridge'
}

def parse_xy(s):
    m = re.search(r'x:\s*(-?\d+),\s*y:\s*(-?\d+)', s)
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)

def parse_unity_level_yaml(path):
    raw_text = open(path, 'r', encoding='utf-8').read()
    assert '\n  []' not in raw_text, f'Invalid indented [] block in {path}!'
    lines = raw_text.splitlines()

    try:
        import yaml
        yaml_body = '\n'.join(l for l in lines if not l.startswith('%') and not l.startswith('---'))
        parsed_std = yaml.safe_load(yaml_body)
        assert isinstance(parsed_std, dict) and 'MonoBehaviour' in parsed_std, f'PyYAML failed in {path}'
    except ImportError:
        pass

    data = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        m_scalar = re.match(r'^  (\w+):\s*(.*)$', line)
        if m_scalar:
            k, v = m_scalar.group(1), m_scalar.group(2).strip()
            if k in ('pipeTypes', 'initialRotations', 'solutionRotations'):
                arr = []
                i += 1
                while i < len(lines) and lines[i].startswith('  - '):
                    arr.append(int(lines[i][4:].strip()))
                    i += 1
                data[k] = arr
                continue
            elif k in ('valves', 'gates', 'boosters', 'oxygenLeaks', 'tremors', 'diversions', 'beacons', 'ancientRunes', 'energyRelics', 'ancientSeals'):
                items = []
                if v == '[]':
                    i += 1
                    data[k] = items
                    continue
                i += 1
                while i < len(lines) and (lines[i].startswith('  - ') or lines[i].startswith('    ')):
                    if lines[i].startswith('  - '):
                        if lines[i].strip() == '- []':
                            i += 1
                            break
                        cur = {}
                        rest = lines[i][4:].strip()
                        if ':' in rest:
                            sk, sv = rest.split(':', 1)
                            cur[sk.strip()] = parse_xy(sv) if '{x:' in sv else sv.strip()
                        items.append(cur)
                    elif lines[i].startswith('    ') and items:
                        sk, sv = lines[i].strip().split(':', 1)
                        sv = sv.strip()
                        if '{x:' in sv:
                            items[-1][sk.strip()] = parse_xy(sv)
                        else:
                            try:
                                if '.' in sv:
                                    items[-1][sk.strip()] = float(sv)
                                else:
                                    items[-1][sk.strip()] = int(sv)
                            except ValueError:
                                items[-1][sk.strip()] = sv
                    i += 1
                data[k] = items
                continue
            else:
                if '{x:' in v:
                    data[k] = parse_xy(v)
                else:
                    try:
                        data[k] = float(v) if '.' in v else int(v)
                    except ValueError:
                        data[k] = v
        i += 1

    # Map enums matching C# LevelData deserialization
    for v in data.get('valves', []):
        if isinstance(v.get('valveType'), int):
            v['valveType'] = VALVE_NAMES[v['valveType']]
        v['isInitiallyOpen'] = bool(v.get('isInitiallyOpen', 0))
    for g in data.get('gates', []):
        if isinstance(g.get('gateType'), int):
            g['gateType'] = GATE_NAMES[g['gateType']]
        g['isInitiallyOpen'] = bool(g.get('isInitiallyOpen', 0))
        g['isConcealed'] = bool(g.get('isConcealed', 0))
    for lk in data.get('oxygenLeaks', []):
        lk['isConcealed'] = bool(lk.get('isConcealed', 0))
    return data

def hint_bfs_reachable(cfg):
    w, h = cfg['cols'], cfg['rows']
    src, snk = cfg['sourceCell'], cfg['sinkCell']
    types, rots = cfg['pipeTypes'], cfg['solutionRotations']
    vis = {src}
    q = deque([src])
    while q:
        cx, cy = q.popleft()
        if (cx, cy) == snk:
            return True
        idx = cy * w + cx
        for d in range(4):
            if not has_op(types[idx], rots[idx], d):
                continue
            nx, ny = cx + DIRS[d][0], cy + DIRS[d][1]
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in vis:
                nidx = ny * w + nx
                if has_op(types[nidx], rots[nidx], OPP[d]):
                    vis.add((nx, ny))
                    q.append((nx, ny))
    return False

def run_audit():
    worlds = [('CoralReef', 'Coral Reef'), ('DeepOcean', 'Deep Ocean'), ('LostCity', 'Lost City')]
    seen_topologies = {}
    all_pass = True

    for folder, wname in worlds:
        print(f'\n[DISK AUDIT] {wname} ({folder})')
        prev_mins = []
        for lvl in range(1, 13):
            p = f'Assets/Resources/Levels/{folder}/Level_{lvl:02d}.asset'
            cfg = parse_unity_level_yaml(p)

            # Assert mirror match for Worlds 0 and 1
            if folder == 'CoralReef':
                mp = f'Assets/Resources/Levels/Level_{lvl:02d}.asset'
                assert open(p, 'rb').read() == open(mp, 'rb').read(), f'Mirror mismatch {p} vs {mp}'
            elif folder == 'DeepOcean':
                mp = f'Assets/Resources/Levels/Level_{lvl+12:02d}.asset'
                assert open(p, 'rb').read() == open(mp, 'rb').read(), f'Mirror mismatch {p} vs {mp}'

            assert len(cfg['pipeTypes']) == 45, f'{p}: len pipeTypes != 45'
            assert len(cfg['initialRotations']) == 45
            assert len(cfg['solutionRotations']) == 45

            # Check uniqueness of pipeTypes+initialRotations+gates+valves+source+sink
            sig = hashlib.md5(str((
                cfg['sourceCell'], cfg['sinkCell'], cfg['pipeTypes'], cfg['initialRotations'],
                [(g['gridPos'], g['gateType']) for g in cfg['gates']],
                [(v['gridPos'], v['valveType']) for v in cfg['valves']]
            )).encode()).hexdigest()
            if sig in seen_topologies:
                print(f'  [FAIL] Duplicate layout with {seen_topologies[sig]}!')
                all_pass = False
            seen_topologies[sig] = f'{folder} L{lvl:02d}'

            gmin, sol = solve_global_min_moves(cfg)
            if sol is None:
                print(f'  [FAIL] L{lvl:02d} unsolvable from disk YAML!')
                all_pass = False
                continue

            hint_ok = hint_bfs_reachable(cfg)
            ok_3s = (cfg['targetMovesFor3Stars'] == gmin)
            ok_max = (cfg['maxMoves'] >= gmin and cfg['maxMoves'] <= gmin + 2)
            ok_psi = True
            psi_str = ''
            pl_gates = [g for g in cfg['gates'] if g['gateType'] == 'PressureLockGate']
            if pl_gates:
                cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim = sol
                sim_pre = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared, opened_pl_gates=set())
                rep = {lk['gridPos'] for lk in cfg['oxygenLeaks']}
                nv = compute_deep_ocean_psi(cfg, rots_cand, sim_pre['visited'], lvl - 1, vented_valves=0, repaired_leaks=rep)
                v1 = compute_deep_ocean_psi(cfg, rots_cand, sim_pre['visited'], lvl - 1, vented_valves=1, repaired_leaks=rep)
                ok_psi = (nv > pl_gates[0]['maxPressure']) and (pl_gates[0]['minPressure'] <= v1 <= pl_gates[0]['maxPressure'])
                psi_str = f' | PSI({nv:.1f}->{v1:.1f} vs [{pl_gates[0]["minPressure"]}-{pl_gates[0]["maxPressure"]}])'

            status = 'PASS' if (hint_ok and ok_3s and ok_max and ok_psi) else 'FAIL'
            if status != 'PASS':
                all_pass = False
            prev_mins.append(gmin)
            print(
                f'  L{lvl:02d} {cfg["levelName"]:22s} | Min={gmin:2d} | 3*={cfg["targetMovesFor3Stars"]:2d} | '
                f'Max={cfg["maxMoves"]:2d} | Hint={hint_ok} | {status}{psi_str}'
            )
        print(f'  -> AvgMin={sum(prev_mins)/12:.2f}, MaxMin={max(prev_mins)}, UniqueTotal={len(seen_topologies)}')

    print('\nFINAL_DISK_AUDIT:', 'ALL_36_PASS' if all_pass else 'FAILED')

if __name__ == '__main__':
    run_audit()
