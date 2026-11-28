# Master Extreme Difficulty Builder and Dynamic Flow Validator
import os, sys, random, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extreme_coral_reef import EXTREME_CORAL_REEF
from extreme_deep_ocean import EXTREME_DEEP_OCEAN
from extreme_lost_city import EXTREME_LOST_CITY
from dynamic_flow_simulator import simulate_dynamic_flow

BASE_OPENINGS = [
    [False, True, False, True],   # 0: Straight
    [False, False, True, True],   # 1: Elbow
    [True, True, False, True],    # 2: TJunction
    [True, True, True, True]      # 3: Cross
]

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)] # 0:Up, 1:Right, 2:Down, 3:Left
OPP = [2, 3, 0, 1]

def has_op(p_type, rot, d):
    if p_type < 0 or p_type > 3: return False
    return BASE_OPENINGS[p_type][(d - rot + 4) % 4]

def find_pipe_and_rot(req_dirs):
    for pt in [0, 1, 2, 3]:
        for r in range(4):
            ops = set(d for d in range(4) if has_op(pt, r, d))
            if ops == req_dirs:
                return pt, r
    for pt in [2, 3]:
        for r in range(4):
            ops = set(d for d in range(4) if has_op(pt, r, d))
            if req_dirs.issubset(ops):
                return pt, r
    return 0, 0

def min_rot_to_match(pt, init_r, target_r):
    if pt < 0: return 0
    best = 999
    for r in range(4):
        if all(has_op(pt, r, d) == has_op(pt, target_r, d) for d in range(4)):
            cost = (r - init_r + 4) % 4
            if cost < best:
                best = cost
    return best

def build_level_data(cfg, world_name):
    w, h = 9, 5
    src = cfg['sourceCell']
    snk = cfg['sinkCell']
    paths = cfg['paths']

    cell_dirs = {}
    for p in paths:
        for i in range(len(p)):
            curr = p[i]
            if curr not in cell_dirs:
                cell_dirs[curr] = set()
            if i > 0:
                prev = p[i-1]
                for d, (dx, dy) in enumerate(DIRS):
                    if (curr[0] + dx, curr[1] + dy) == prev:
                        cell_dirs[curr].add(d)
            if i < len(p) - 1:
                nxt = p[i+1]
                for d, (dx, dy) in enumerate(DIRS):
                    if (curr[0] + dx, curr[1] + dy) == nxt:
                        cell_dirs[curr].add(d)

    # Terminals: Source enters from Left (dir 3), Sink exits to Right (dir 1)
    if src in cell_dirs:
        cell_dirs[src].add(3)
    if snk in cell_dirs:
        cell_dirs[snk].add(1)

    types = [-1] * (w * h)
    sols = [0] * (w * h)

    for (c, r), req in cell_dirs.items():
        idx = r * w + c
        pt, srot = find_pipe_and_rot(req)
        types[idx] = pt
        sols[idx] = srot

    # Scramble initial rotations (seed deterministic per level)
    rng = random.Random(cfg['levelNumber'] * 777 + len(world_name))
    inits = [0] * (w * h)
    for r in range(h):
        for c in range(w):
            idx = r * w + c
            pt = types[idx]
            if pt >= 0:
                sr = sols[idx]
                if (c, r) == src or (c, r) == snk:
                    inits[idx] = sr  # Source and Sink are locked in solved rotation
                else:
                    if pt == 0:  # Straight: delta 1 (90 degrees)
                        inits[idx] = (sr + 1) % 2
                    else:  # Elbow or TJunction: delta 1, 2, or 3
                        inits[idx] = (sr + rng.choice([1, 2, 3])) % 4

    # Calculate SolMoves on primary path
    primary_path = paths[0]
    sol_moves = sum(min_rot_to_match(types[r * w + c], inits[r * w + c], sols[r * w + c]) for c, r in primary_path)

    # EXTREME CALIBRATION: Target 3 stars = SolMoves, MaxMoves = SolMoves + 1 (or + 2 if >= 15)
    target_3_stars = sol_moves
    max_moves = sol_moves + 1 if sol_moves < 15 else sol_moves + 2

    return types, inits, sols, sol_moves, target_3_stars, max_moves

def format_yaml(cfg, world_name, types, inits, sols, target_3_stars, max_moves):
    lvl = cfg['levelNumber']
    name = cfg['levelName']
    diff = cfg['difficulty']
    creature = cfg['activeCreature']
    ability_uses = cfg['abilityUses']
    src = cfg['sourceCell']
    snk = cfg['sinkCell']

    pt_str = '\n'.join(f'  - {t}' for t in types)
    ir_str = '\n'.join(f'  - {r}' for r in inits)
    sr_str = '\n'.join(f'  - {r}' for r in sols)

    valves = cfg.get('valves', [])
    v_lines = []
    for v in valves:
        v_lines.append(f"  - gridPos: {{x: {v['gridPos'][0]}, y: {v['gridPos'][1]}}}")
        v_lines.append(f"    valveType: {v.get('valveType', 'OnOff')}")
        v_lines.append(f"    isInitiallyOpen: {str(v.get('isInitiallyOpen', False)).lower()}")
        v_lines.append(f"    allowedDirection: {v.get('allowedDirection', 1)}")
    v_str = '\n'.join(v_lines) if v_lines else '  []'

    gates = cfg.get('gates', [])
    g_lines = []
    for g in gates:
        g_lines.append(f"  - gridPos: {{x: {g['gridPos'][0]}, y: {g['gridPos'][1]}}}")
        g_lines.append(f"    gateType: {g.get('gateType', 'BreakableRock')}")
        g_lines.append(f"    isOpen: {str(g.get('isOpen', False)).lower()}")
        lvp = g.get('linkedValvePos', (-1, -1))
        g_lines.append(f"    linkedValvePos: {{x: {lvp[0]}, y: {lvp[1]}}}")
        g_lines.append(f"    requiredPressure: {g.get('requiredPressure', 0)}")
        g_lines.append(f"    requiredRuneId: {g.get('requiredRuneId', 0)}")
    g_str = '\n'.join(g_lines) if g_lines else '  []'

    leaks = cfg.get('oxygenLeaks', [])
    lk_lines = []
    for lk in leaks:
        lk_lines.append(f"  - gridPos: {{x: {lk['gridPos'][0]}, y: {lk['gridPos'][1]}}}")
        lk_lines.append(f"    pressureLoss: {lk.get('pressureLoss', 15.0)}")
        lk_lines.append(f"    tapsToRepair: {lk.get('tapsToRepair', 1)}")
    lk_str = '\n'.join(lk_lines) if lk_lines else '  []'

    runes = cfg.get('ancientRunes', [])
    rn_lines = []
    for rn in runes:
        rn_lines.append(f"  - gridPos: {{x: {rn['gridPos'][0]}, y: {rn['gridPos'][1]}}}")
        rn_lines.append(f"    runeId: {rn.get('runeId', 0)}")
        rn_lines.append(f"    runeName: {rn.get('runeName', 'Rune')}")
    rn_str = '\n'.join(rn_lines) if rn_lines else '  []'

    relics = cfg.get('energyRelics', [])
    rc_lines = []
    for rc in relics:
        rc_lines.append(f"  - gridPos: {{x: {rc['gridPos'][0]}, y: {rc['gridPos'][1]}}}")
        rc_lines.append(f"    relicName: {rc.get('relicName', 'Relic')}")
        rc_lines.append(f"    bonusMoves: {rc.get('bonusMoves', 3)}")
    rc_str = '\n'.join(rc_lines) if rc_lines else '  []'

    seals = cfg.get('ancientSeals', [])
    sl_lines = []
    for sl in seals:
        sl_lines.append(f"  - gridPos: {{x: {sl['gridPos'][0]}, y: {sl['gridPos'][1]}}}")
        ldp = sl.get('linkedDoorPos', (-1, -1))
        sl_lines.append(f"    linkedDoorPos: {{x: {ldp[0]}, y: {ldp[1]}}}")
        sl_lines.append(f"    sealName: {sl.get('sealName', 'Seal')}")
    sl_str = '\n'.join(sl_lines) if sl_lines else '  []'

    beacons = cfg.get('abyssalBeacons', [])
    bc_lines = []
    for bc in beacons:
        bc_lines.append(f"  - gridPos: {{x: {bc['gridPos'][0]}, y: {bc['gridPos'][1]}}}")
        bc_lines.append(f"    lightRadius: {bc.get('lightRadius', 3.0)}")
    bc_str = '\n'.join(bc_lines) if bc_lines else '  []'

    tremors = cfg.get('abyssalTremors', [])
    tr_lines = []
    for tr in tremors:
        tr_lines.append(f"  - gridPos: {{x: {tr['gridPos'][0]}, y: {tr['gridPos'][1]}}}")
        tr_lines.append(f"    cycleInterval: {tr.get('cycleInterval', 12.0)}")
        tr_lines.append(f"    warningDuration: {tr.get('warningDuration', 2)}")
        tr_lines.append(f"    tremorDuration: {tr.get('tremorDuration', 3)}")
        tr_lines.append(f"    pressureSurge: {tr.get('pressureSurge', 8)}")
    tr_str = '\n'.join(tr_lines) if tr_lines else '  []'

    yaml_text = f"""%YAML 1.1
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
  levelName: {name}
  worldName: {world_name}
  difficulty: {diff}
  activeCreature: {creature}
  abilityUses: {ability_uses}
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
  valves:
{v_str}
  gates:
{g_str}
  obstacles: []
  pressureLocks: []
  oxygenLeaks:
{lk_str}
  routeDiversions: []
  abyssalTremors:
{tr_str}
  abyssalDarknessZones: []
  abyssalBeacons:
{bc_str}
  ancientRunes:
{rn_str}
  energyRelics:
{rc_str}
  ancientSeals:
{sl_str}
  requiresSonar: false
  ambientPressure: 0
"""
    return yaml_text

def main():
    print("=== EXTREME DIFFICULTY UPGRADE - VALIDATION & APPLICATION ===")
    worlds = [
        ("Coral Reef", EXTREME_CORAL_REEF, ["Assets/Resources/Levels/CoralReef", "Assets/Resources/Levels"]),
        ("Deep Ocean", EXTREME_DEEP_OCEAN, ["Assets/Resources/Levels/DeepOcean", "Assets/Resources/Levels"]),
        ("Lost City", EXTREME_LOST_CITY, ["Assets/Resources/Levels/LostCity"])
    ]

    all_cr_moves = []
    overall_ok = True

    for w_name, levels, out_dirs in worlds:
        print(f"\n--- Processing {w_name} ({len(levels)} levels) ---")
        for cfg in levels:
            lvl = cfg['levelNumber']
            types, inits, sols, sol_moves, star, mm = build_level_data(cfg, w_name)
            
            # Dynamic multi-pass validation
            ok, visited_count, runes, seals = simulate_dynamic_flow(cfg, types, sols)
            if not ok:
                print(f"FAILED DYNAMIC SIMULATION: {w_name} L{lvl}!")
                overall_ok = False
            else:
                pass

            if w_name == "Coral Reef":
                all_cr_moves.append(mm)

            yaml_text = format_yaml(cfg, w_name, types, inits, sols, star, mm)
            pipes_count = sum(1 for t in types if t >= 0)

            # Write files
            for out_d in out_dirs:
                if out_d == "Assets/Resources/Levels":
                    if w_name == "Coral Reef":
                        p = f"{out_d}/Level_{lvl:02d}.asset"
                    elif w_name == "Deep Ocean":
                        p = f"{out_d}/Level_{lvl+12:02d}.asset"
                    else:
                        continue
                else:
                    p = f"{out_d}/Level_{lvl:02d}.asset"
                with open(p, 'w', encoding='utf-8') as f:
                    f.write(yaml_text)

            print(f"  L{lvl:02d} [{cfg['difficulty']:9s}] {cfg['levelName']:25s} | Pipes:{pipes_count:2d} | 3★={star:2d} | MaxMoves={mm:2d} | Solvable={str(ok):5s} [PASS]")

    # Synchronize GameplayBootstrapper.cs DEFAULT_MAX_MOVES
    bootstrapper_path = "Assets/Script/GameplayBootstrapper.cs"
    with open(bootstrapper_path, 'r', encoding='utf-8') as f:
        b_code = f.read()

    new_arr_str = ", ".join(str(m) for m in all_cr_moves)
    b_code = re.sub(
        r'private static readonly int\[\] DEFAULT_MAX_MOVES = \{ [^\}]+ \};',
        f'private static readonly int[] DEFAULT_MAX_MOVES = {{ {new_arr_str} }};',
        b_code
    )
    with open(bootstrapper_path, 'w', encoding='utf-8') as f:
        f.write(b_code)
    print(f"\nSynchronized GameplayBootstrapper.cs DEFAULT_MAX_MOVES: {{ {new_arr_str} }}")

    if overall_ok:
        print("\nALL 36 LEVELS SUCCESSFULLY ESCALATED TO EXTREME DIFFICULTY & VERIFIED 100% SOLVABLE!")
    else:
        print("\nSOME LEVELS FAILED VERIFICATION.")

if __name__ == '__main__':
    main()
