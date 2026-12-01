import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from exact_solver import (
    DIRS, OPP, has_op, rot_cost,
    simulate_flow_exact, compute_deep_ocean_psi, solve_global_min_moves
)
from spec_coral_reef import CORAL_REEF_SPECS
from spec_deep_ocean import DEEP_OCEAN_SPECS
from spec_lost_city import LOST_CITY_SPECS

VALVE_ENUM = {'OnOff': 0, 'Directional': 1, 'PressureRelease': 2}
GATE_ENUM = {
    'LockedGate': 0, 'PressureGate': 1, 'ElectricGate': 2,
    'BreakableRock': 3, 'InkedHazard': 4, 'PressureLockGate': 5,
    'TempleDoor': 6, 'StoneBridge': 7
}

def find_pipe_and_rot(req_dirs):
    for pt in [0, 1, 2, 3]:
        for r in range(4):
            ops = {d for d in range(4) if has_op(pt, r, d)}
            if ops == req_dirs:
                return pt, r
    for pt in [2, 3]:
        for r in range(4):
            ops = {d for d in range(4) if has_op(pt, r, d)}
            if req_dirs.issubset(ops):
                return pt, r
    return 0, 0

def build_grid_from_spec(spec, world_idx):
    w, h = 9, 5
    src = spec['sourceCell']
    snk = spec['sinkCell']

    true_dirs = {}
    all_dirs = {}

    def add_path_edges(paths, target_dict):
        for p in paths:
            for i in range(len(p)):
                curr = p[i]
                target_dict.setdefault(curr, set())
                if i > 0:
                    prev = p[i - 1]
                    for d, (dx, dy) in enumerate(DIRS):
                        if (curr[0] + dx, curr[1] + dy) == prev:
                            target_dict[curr].add(d)
                if i < len(p) - 1:
                    nxt = p[i + 1]
                    for d, (dx, dy) in enumerate(DIRS):
                        if (curr[0] + dx, curr[1] + dy) == nxt:
                            target_dict[curr].add(d)

    add_path_edges(spec['true_paths'], true_dirs)
    add_path_edges(spec['true_paths'], all_dirs)
    add_path_edges(spec.get('decoy_paths', []), all_dirs)

    # Terminals: Source enters from Left (3), Sink exits to Right (1)
    true_dirs.setdefault(src, set()).add(3)
    all_dirs.setdefault(src, set()).add(3)
    true_dirs.setdefault(snk, set()).add(1)
    all_dirs.setdefault(snk, set()).add(1)

    types = [-1] * (w * h)
    sols = [0] * (w * h)

    for (c, r), req in all_dirs.items():
        idx = r * w + c
        if (c, r) == src or (c, r) == snk:
            # Force horizontal straight (pt=0, rot=0) at src & snk if compatible; else match true_dirs
            if req.issubset({1, 3}):
                types[idx] = 0
                sols[idx] = 0
            else:
                pt, sr = find_pipe_and_rot(true_dirs.get((c, r), req))
                types[idx] = pt
                sols[idx] = sr
        else:
            # Compute pipe type supporting all_dirs, and rotation aligned with true_dirs (or all_dirs for decoy-only)
            pt, srot = find_pipe_and_rot(req)
            types[idx] = pt
            # If decoy-only tile, rotate away from connecting back accidentally in solutionRotations
            if (c, r) not in true_dirs:
                sols[idx] = (srot + 1) % 4 if pt != 0 else (srot + 1) % 2
            else:
                sols[idx] = srot

    # Directional valve positions keep their pipe fixed at solution orientation
    dir_valve_positions = {v['gridPos'] for v in spec.get('valves', []) if v.get('valveType') == 'Directional'}

    # Scramble initial rotations deterministically
    rng = random.Random(world_idx * 1000 + spec['levelNumber'] * 137 + 42)
    scramble_choices = spec.get('scramble_choices', [1, 2, 3])
    inits = [0] * (w * h)
    for r in range(h):
        for c in range(w):
            idx = r * w + c
            pt = types[idx]
            if pt >= 0:
                sr = sols[idx]
                if (c, r) == src or (c, r) == snk or (c, r) in dir_valve_positions:
                    inits[idx] = sr
                elif pt == 0:
                    inits[idx] = (sr + 1) % 2
                elif pt == 3:
                    inits[idx] = 0
                else:
                    inits[idx] = (sr + rng.choice(scramble_choices)) % 4

    cfg = dict(spec)
    cfg['pipeTypes'] = types
    cfg['initialRotations'] = inits
    cfg['solutionRotations'] = sols
    return cfg


def audit_and_build(apply_files=False):
    worlds = [
        (0, 'Coral Reef', 'CoralReef', CORAL_REEF_SPECS),
        (1, 'Deep Ocean', 'DeepOcean', DEEP_OCEAN_SPECS),
        (2, 'Lost City', 'LostCity', LOST_CITY_SPECS),
    ]

    all_ok = True
    summary_rows = []
    coral_max_moves = []

    for w_idx, w_name, folder, specs in worlds:
        print(f'\n==================== WORLD {w_idx}: {w_name} ====================')
        for spec in specs:
            cfg = build_grid_from_spec(spec, w_idx)
            min_moves, sol_info = solve_global_min_moves(cfg)
            if sol_info is None:
                print(f"  [FAIL] L{spec['levelNumber']:02d} {spec['levelName']} UNSOLVABLE!")
                all_ok = False
                continue

            cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim = sol_info
            # Store exact solved pipe rotations for PuzzleSolutionHelper / Hint / SuperWrench
            # while keeping unused decoy tiles out of shortcuts
            cfg['solutionRotations'] = list(rots_cand)
            margin = spec.get('margin', 2)
            target_3 = min_moves
            max_moves = min_moves + margin
            active_pipes = sum(1 for x in cfg['pipeTypes'] if x >= 0)
            cross_cnt = sum(1 for x in cfg['pipeTypes'] if x == 3)
            t_cnt = sum(1 for x in cfg['pipeTypes'] if x == 2)

            # Check PressureLockGate PSI if present (evaluate AT the moment water reaches the locked PressureLockGate!)
            psi_info = ""
            pl_gates = [g for g in spec.get('gates', []) if g['gateType'] == 'PressureLockGate']
            if pl_gates:
                lvl_idx = spec['levelNumber'] - 1
                sim_before_pl = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared, opened_pl_gates=set())
                psi_no_vent = compute_deep_ocean_psi(cfg, rots_cand, sim_before_pl['visited'], lvl_idx, vented_valves=0, repaired_leaks={lk['gridPos'] for lk in spec.get('oxygenLeaks', [])})
                psi_vent_repaired = compute_deep_ocean_psi(cfg, rots_cand, sim_before_pl['visited'], lvl_idx, vented_valves=1, repaired_leaks={lk['gridPos'] for lk in spec.get('oxygenLeaks', [])})
                in_win = pl_gates[0]['minPressure'] <= psi_vent_repaired <= pl_gates[0]['maxPressure']
                psi_info = f" | PSI(noVent={psi_no_vent:.1f}, vent={psi_vent_repaired:.1f} vs [{pl_gates[0]['minPressure']}-{pl_gates[0]['maxPressure']}] ok={in_win})"

            # Check if EnergyRelics exist
            relic_info = ""
            if spec.get('energyRelics'):
                relic_info = f" | RelicBonus={sim['bonus_moves']}"

            print(
                f"  L{spec['levelNumber']:02d} [{spec['difficulty']:9s}] {spec['levelName']:22s} | "
                f"Pipes={active_pipes:2d}(T={t_cnt:2d},X={cross_cnt}) | PathLen={len(plist):2d} | "
                f"GlobalMin={min_moves:2d} | 3*={target_3:2d} | Max={max_moves:2d} | Cleared={len(cleared)}"
                f"{psi_info}{relic_info}"
            )

            if w_idx == 0:
                coral_max_moves.append(max_moves)

            summary_rows.append((w_idx, w_name, folder, spec, cfg, min_moves, target_3, max_moves))

    if apply_files and all_ok:
        for w_idx, w_name, folder, spec, cfg, min_moves, target_3, max_moves in summary_rows:
            yaml_text = format_exact_unity_yaml(cfg, w_name, target_3, max_moves)
            lvl = spec['levelNumber']
            p_main = f'Assets/Resources/Levels/{folder}/Level_{lvl:02d}.asset'
            with open(p_main, 'w', encoding='utf-8') as f:
                f.write(yaml_text)
            if w_idx == 0:
                with open(f'Assets/Resources/Levels/Level_{lvl:02d}.asset', 'w', encoding='utf-8') as f:
                    f.write(yaml_text)
            elif w_idx == 1:
                with open(f'Assets/Resources/Levels/Level_{lvl+12:02d}.asset', 'w', encoding='utf-8') as f:
                    f.write(yaml_text)
        print(f'\nWrote all 36 level assets! Coral DEFAULT_MAX_MOVES = {coral_max_moves}')


def format_exact_unity_yaml(cfg, world_name, target_3_stars, max_moves):
    lvl = cfg['levelNumber']
    pt_str = '\n'.join(f'  - {t}' for t in cfg['pipeTypes'])
    ir_str = '\n'.join(f'  - {r}' for r in cfg['initialRotations'])
    sr_str = '\n'.join(f'  - {r}' for r in cfg['solutionRotations'])

    def fmt_list_section(name, lines_list):
        if lines_list:
            return f"  {name}:\n" + '\n'.join(lines_list)
        return f"  {name}: []"

    # Valves (exact C# field names + integer enums!)
    valves = cfg.get('valves', [])
    v_lines = []
    for v in valves:
        vt = VALVE_ENUM[v.get('valveType', 'OnOff')] if isinstance(v.get('valveType'), str) else v.get('valveType', 0)
        v_open = 1 if v.get('isInitiallyOpen', False) else 0
        v_lines.append(f"  - gridPos: {{x: {v['gridPos'][0]}, y: {v['gridPos'][1]}}}")
        v_lines.append(f"    valveType: {vt}")
        v_lines.append(f"    isInitiallyOpen: {v_open}")
        v_lines.append(f"    allowedDirection: {v.get('allowedDirection', 1)}")
    v_sec = fmt_list_section('valves', v_lines)

    # Gates (exact C# field names + integer enums!)
    gates = cfg.get('gates', [])
    g_lines = []
    for g in gates:
        gt = GATE_ENUM[g['gateType']] if isinstance(g['gateType'], str) else g['gateType']
        g_open = 1 if g.get('isInitiallyOpen', False) else 0
        g_conc = 1 if g.get('isConcealed', False) else 0
        lvp = g.get('linkedValvePos', (-1, -1))
        g_lines.append(f"  - gridPos: {{x: {g['gridPos'][0]}, y: {g['gridPos'][1]}}}")
        g_lines.append(f"    gateType: {gt}")
        g_lines.append(f"    isInitiallyOpen: {g_open}")
        g_lines.append(f"    requiredPressure: {g.get('requiredPressure', 5)}")
        g_lines.append(f"    linkedValvePos: {{x: {lvp[0]}, y: {lvp[1]}}}")
        g_lines.append(f"    isConcealed: {g_conc}")
        g_lines.append(f"    minPressure: {g.get('minPressure', 40)}")
        g_lines.append(f"    maxPressure: {g.get('maxPressure', 78)}")
        g_lines.append(f"    requiredRuneId: {g.get('requiredRuneId', 0)}")
    g_sec = fmt_list_section('gates', g_lines)

    # Boosters
    boosters = cfg.get('boosters', [])
    b_lines = []
    for b in boosters:
        b_lines.append(f"  - gridPos: {{x: {b['gridPos'][0]}, y: {b['gridPos'][1]}}}")
        b_lines.append(f"    boostDirection: {b.get('boostDirection', 1)}")
        b_lines.append(f"    pressureRelief: {b.get('pressureRelief', 15)}")
    b_sec = fmt_list_section('boosters', b_lines)

    # Oxygen Leaks
    leaks = cfg.get('oxygenLeaks', [])
    lk_lines = []
    for lk in leaks:
        l_conc = 1 if lk.get('isConcealed', False) else 0
        lk_lines.append(f"  - gridPos: {{x: {lk['gridPos'][0]}, y: {lk['gridPos'][1]}}}")
        lk_lines.append(f"    pressureLoss: {lk.get('pressureLoss', 15)}")
        lk_lines.append(f"    tapsToRepair: {lk.get('tapsToRepair', 1)}")
        lk_lines.append(f"    isConcealed: {l_conc}")
    lk_sec = fmt_list_section('oxygenLeaks', lk_lines)

    # Tremors
    tremors = cfg.get('tremors', [])
    tr_lines = []
    for tr in tremors:
        tr_lines.append(f"  - gridPos: {{x: {tr['gridPos'][0]}, y: {tr['gridPos'][1]}}}")
        tr_lines.append(f"    cycleInterval: {tr.get('cycleInterval', 12)}")
        tr_lines.append(f"    warningDuration: {tr.get('warningDuration', 2.5)}")
        tr_lines.append(f"    tremorDuration: {tr.get('tremorDuration', 3)}")
        tr_lines.append(f"    pressureSurge: {tr.get('pressureSurge', 8)}")
    tr_sec = fmt_list_section('tremors', tr_lines)

    # Diversions
    diversions = cfg.get('diversions', [])
    dv_lines = []
    for dv in diversions:
        dv_lines.append(f"  - gridPos: {{x: {dv['gridPos'][0]}, y: {dv['gridPos'][1]}}}")
        dv_lines.append(f"    restrictedDirection: {dv.get('restrictedDirection', 0)}")
        dv_lines.append(f"    hazardName: {dv.get('hazardName', 'Hydrothermal Vent')}")
    dv_sec = fmt_list_section('diversions', dv_lines)

    # Beacons
    beacons = cfg.get('beacons', [])
    bc_lines = []
    for bc in beacons:
        bc_lines.append(f"  - gridPos: {{x: {bc['gridPos'][0]}, y: {bc['gridPos'][1]}}}")
        bc_lines.append(f"    beaconName: {bc.get('beaconName', 'Abyssal Sanctuary Beacon')}")
    bc_sec = fmt_list_section('beacons', bc_lines)

    # Ancient Runes
    runes = cfg.get('ancientRunes', [])
    rn_lines = []
    for rn in runes:
        rn_lines.append(f"  - gridPos: {{x: {rn['gridPos'][0]}, y: {rn['gridPos'][1]}}}")
        rn_lines.append(f"    runeName: {rn.get('runeName', 'Solar Rune')}")
        rn_lines.append(f"    runeId: {rn.get('runeId', 0)}")
    rn_sec = fmt_list_section('ancientRunes', rn_lines)

    # Energy Relics
    relics = cfg.get('energyRelics', [])
    rc_lines = []
    for rc in relics:
        rc_lines.append(f"  - gridPos: {{x: {rc['gridPos'][0]}, y: {rc['gridPos'][1]}}}")
        rc_lines.append(f"    relicName: {rc.get('relicName', 'Sunken Relic')}")
        rc_lines.append(f"    bonusMoves: {rc.get('bonusMoves', 3)}")
    rc_sec = fmt_list_section('energyRelics', rc_lines)

    # Ancient Seals
    seals = cfg.get('ancientSeals', [])
    sl_lines = []
    for sl in seals:
        ldp = sl.get('linkedDoorPos', (-1, -1))
        sl_lines.append(f"  - gridPos: {{x: {sl['gridPos'][0]}, y: {sl['gridPos'][1]}}}")
        sl_lines.append(f"    linkedDoorPos: {{x: {ldp[0]}, y: {ldp[1]}}}")
        sl_lines.append(f"    sealName: {sl.get('sealName', 'Golden Seal')}")
    sl_sec = fmt_list_section('ancientSeals', sl_lines)

    src = cfg['sourceCell']
    snk = cfg['sinkCell']

    return f"""%YAML 1.1
%TAG !u! tag:unity3d.com,2011:
--- !u!114 &11400000
MonoBehaviour:
  m_ObjectHideFlags: 0
  m_CorrespondingSourceObject: {{fileID: 0}}
  m_PrefabInstance: {{fileID: 0}}
  m_PrefabAsset: {{fileID: 0}}
  m_GameObject: {{fileID: 0}}
  m_Enabled: 1
  m_EditorHideFlags: 0
  m_Script: {{fileID: 11500000, guid: a1b2c3d4e5f60718293a4b5c6d7e8f90, type: 3}}
  m_Name: Level_{lvl:02d}
  m_EditorClassIdentifier: 
  levelNumber: {lvl}
  levelName: {cfg['levelName']}
  worldName: {world_name}
  difficulty: {cfg['difficulty']}
  activeCreature: {cfg['activeCreature']}
  abilityUses: {cfg['abilityUses']}
  cols: 9
  rows: 5
  sourceCell: {{x: {src[0]}, y: {src[1]}}}
  sinkCell: {{x: {snk[0]}, y: {snk[1]}}}
  maxMoves: {max_moves}
  targetMovesFor3Stars: {target_3_stars}
  pipeTypes:
{pt_str}
  initialRotations:
{ir_str}
  solutionRotations:
{sr_str}
{v_sec}
{g_sec}
{b_sec}
{lk_sec}
  abyssalDarkness: {cfg.get('abyssalDarkness', 0)}
{tr_sec}
{dv_sec}
{bc_sec}
{rn_sec}
{rc_sec}
{sl_sec}
"""

if __name__ == '__main__':
    apply_flag = '--apply' in sys.argv
    audit_and_build(apply_files=apply_flag)
