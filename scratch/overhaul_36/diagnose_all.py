import os, sys
from collections import deque
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from exact_solver import DIRS, OPP, has_op, simulate_flow_exact, solve_global_min_moves, is_adjacent, compute_deep_ocean_psi
from build_and_verify_36 import build_grid_from_spec
from spec_coral_reef import CORAL_REEF_SPECS
from spec_deep_ocean import DEEP_OCEAN_SPECS
from spec_lost_city import LOST_CITY_SPECS

def puzzle_solution_helper_bfs(cfg, rots, w=9, h=5):
    """Exact replica of PuzzleSolutionHelper.CalculateSolutionPath(LevelData)."""
    src = cfg['sourceCell']
    snk = cfg['sinkCell']
    types = cfg['pipeTypes']
    visited = {src}
    q = deque([[src]])
    while q:
        path = q.popleft()
        curr = path[-1]
        if curr == snk:
            return path
        c_idx = curr[1] * w + curr[0]
        c_pt = types[c_idx]
        c_rot = rots[c_idx]
        for d in range(4):
            if not has_op(c_pt, c_rot, d):
                continue
            nx, ny = curr[0] + DIRS[d][0], curr[1] + DIRS[d][1]
            nxt = (nx, ny)
            if not (0 <= nx < w and 0 <= ny < h) or nxt in visited:
                continue
            n_idx = ny * w + nx
            n_pt = types[n_idx]
            if not has_op(n_pt, rots[n_idx], OPP[d]):
                continue
            visited.add(nxt)
            q.append(path + [nxt])
    return []

def check_world(w_idx, w_name, specs):
    print(f"\n=== {w_name} Diagnostic ===")
    for s in specs:
        cfg = build_grid_from_spec(s, w_idx)
        min_moves, sol = solve_global_min_moves(cfg)
        if sol is None:
            print(f"L{s['levelNumber']:02d}: UNSOLVABLE!")
            continue
        cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim = sol
        cfg['solutionRotations'] = list(rots_cand)

        issues = []
        # 1. Check Directional & OnOff valves
        for v in cfg.get('valves', []):
            if v['valveType'] == 'Directional':
                vp = v['gridPos']
                init_d = v['allowedDirection']
                sol_d = dirs_cand.get(vp, init_d)
                d_cost = (sol_d - init_d + 4) % 4
                if vp not in sim['visited']:
                    issues.append(f"DirValve@{vp} NOT visited!")
                elif d_cost == 0:
                    issues.append(f"DirValve@{vp} pre-aligned (0 moves)")
            elif v['valveType'] == 'OnOff' and not v.get('isInitiallyOpen', False):
                vp = v['gridPos']
                if vp not in onoffs_cand:
                    issues.append(f"OnOffValve@{vp} BYPASSED!")

        # 2. Check Runes & Seals
        for r in cfg.get('ancientRunes', []):
            if r['runeId'] not in sim['active_runes']:
                issues.append(f"Rune{r['runeId']}@{r['gridPos']} NOT activated!")
        for sl in cfg.get('ancientSeals', []):
            ldp = sl['linkedDoorPos']
            if ldp not in sim['unlocked_doors']:
                issues.append(f"Seal@{sl['gridPos']} NOT activated!")

        # 3. Check EnergyRelics
        for rl in cfg.get('energyRelics', []):
            if rl['gridPos'] not in sim['charged_relics']:
                issues.append(f"Relic@{rl['gridPos']} skipped")

        # 4. Check PressureGates & PressureLockGates
        for g in cfg.get('gates', []):
            if g['gateType'] == 'PressureGate' and g['gridPos'] not in sim['visited']:
                issues.append(f"PressureGate@{g['gridPos']} BYPASSED!")
            if g['gateType'] == 'PressureLockGate':
                if g['gridPos'] not in sim['visited']:
                    issues.append(f"PressureLockGate@{g['gridPos']} BYPASSED!")
                else:
                    lvl_idx = s['levelNumber'] - 1
                    sim_pre = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared, opened_pl_gates=set())
                    repaired = {lk['gridPos'] for lk in cfg.get('oxygenLeaks', [])}
                    psi_nv = compute_deep_ocean_psi(cfg, rots_cand, sim_pre['visited'], lvl_idx, vented_valves=0, repaired_leaks=repaired)
                    psi_v = compute_deep_ocean_psi(cfg, rots_cand, sim_pre['visited'], lvl_idx, vented_valves=1, repaired_leaks=repaired)
                    if psi_nv <= g['maxPressure']:
                        issues.append(f"PLock noVent={psi_nv:.1f}<=max({g['maxPressure']})")
                    if not (g['minPressure'] <= psi_v <= g['maxPressure']):
                        issues.append(f"PLock vent={psi_v:.1f} outside [{g['minPressure']}-{g['maxPressure']}]")

        # 5. Check solutionRotations exact flow & PuzzleSolutionHelper BFS
        pl_gates = {g['gridPos'] for g in cfg.get('gates', []) if g['gateType'] == 'PressureLockGate'}
        sim_sol = simulate_flow_exact(cfg, cfg['solutionRotations'], onoffs_cand, dirs_cand, cleared, opened_pl_gates=pl_gates)
        if not sim_sol['reached_sink']:
            issues.append("solutionRotations does NOT reach sink!")
        hint_path = puzzle_solution_helper_bfs(cfg, cfg['solutionRotations'])
        if not hint_path:
            issues.append("PuzzleSolutionHelper BFS empty!")

        # 6. Check active pipe count & creature ability use
        pipes = sum(1 for x in cfg['pipeTypes'] if x >= 0)
        print(f"L{s['levelNumber']:02d} ({s['difficulty']:9s}): GlobalMin={min_moves:2d} | 3*={min_moves:2d} | Max={min_moves+s.get('margin',2):2d} | Pipes={pipes:2d} | Cleared={len(cleared)} | {'; '.join(issues) if issues else 'OK'}")

check_world(0, 'Coral Reef', CORAL_REEF_SPECS)
check_world(1, 'Deep Ocean', DEEP_OCEAN_SPECS)
check_world(2, 'Lost City', LOST_CITY_SPECS)
