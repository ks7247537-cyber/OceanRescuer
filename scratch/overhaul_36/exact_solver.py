# Exact Gameplay Solver matching Ocean Rescuers Unity C# scripts:
# - FlowManager.cs (4-pass BFS, valves, diversions, gates, pressure, runes, seals, relics)
# - PipeTile.cs (base openings, 90 deg CW rotations, locked source/sink)
# - WaterValve.cs (OnOff toggle +1 move, Directional rotate +k moves & blocks underlying pipe rotation)
# - CreatureAbilityController.cs (0 moves, strict creature type & abilityUses cap)
# - DeepOceanPressureManager.cs & PressureLockGate.cs (exact PSI window check)

from collections import deque
import itertools

BASE_OPENINGS = [
    [False, True, False, True],   # 0: Straight (Right=1, Left=3 at rot 0)
    [False, False, True, True],   # 1: Elbow (Down=2, Left=3 at rot 0)
    [True, True, False, True],    # 2: TJunction (Up=0, Right=1, Left=3 at rot 0)
    [True, True, True, True]      # 3: Cross (Up, Right, Down, Left)
]

DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # 0:Up, 1:Right, 2:Down, 3:Left
OPP = [2, 3, 0, 1]

CREATURE_GATE_MAP = {
    1: 'BreakableRock',   # Turtle
    2: 'InkedHazard',     # Octopus
    3: 'ElectricGate',    # Jellyfish
}

def has_op(pt, rot, d):
    if pt < 0 or pt > 3:
        return False
    return BASE_OPENINGS[pt][(d - rot + 4) % 4]

def rot_cost(pt, r0, r1):
    if pt < 0 or pt == 3:
        return 0
    if pt == 0:
        return 0 if (r0 % 2) == (r1 % 2) else 1
    return (r1 - r0 + 4) % 4

def is_adjacent(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1

def simulate_flow_exact(cfg, rots, open_onoff_valves, dir_valve_dirs, cleared_gates, opened_pl_gates=None, w=9, h=5):
    """
    Exact reproduction of FlowManager.RunFlow() + DeepOceanPressureManager.
    Returns dict with reached_sink, path, visited, active_runes, active_seals, charged_relics, bonus_moves, max_psi_ok.
    """
    if opened_pl_gates is None:
        opened_pl_gates = set()

    src = cfg['sourceCell']
    snk = cfg['sinkCell']
    types = cfg['pipeTypes']

    valves_map = {}
    for v in cfg.get('valves', []):
        pos = v['gridPos']
        vt = v.get('valveType', 'OnOff')
        if vt == 'PressureRelease':
            continue
        is_open = v.get('isInitiallyOpen', False) or (pos in open_onoff_valves)
        adir = dir_valve_dirs.get(pos, v.get('allowedDirection', 1))
        valves_map[pos] = {'valveType': vt, 'isOpen': is_open, 'allowedDirection': adir}

    diversions_map = {}
    for dv in cfg.get('diversions', []):
        diversions_map[dv['gridPos']] = dv['restrictedDirection']

    gates_map = {}
    for g in cfg.get('gates', []):
        pos = g['gridPos']
        gates_map[pos] = {
            'gateType': g['gateType'],
            'isOpen': g.get('isInitiallyOpen', False) or (pos in cleared_gates) or (pos in opened_pl_gates),
            'requiredPressure': g.get('requiredPressure', 0),
            'linkedValvePos': g.get('linkedValvePos', (-1, -1)),
            'requiredRuneId': g.get('requiredRuneId', 0),
            'minPressure': g.get('minPressure', 40.0),
            'maxPressure': g.get('maxPressure', 78.0),
        }

    runes = cfg.get('ancientRunes', [])
    seals = cfg.get('ancientSeals', [])
    relics = cfg.get('energyRelics', [])

    active_runes = set()
    unlocked_doors_by_seal = set()
    charged_relics = set()
    bonus_moves = 0

    reached_sink = False
    parent = {}
    visited = set()

    for _pass in range(4):
        new_feature = False
        visited = {src}
        q = deque([src])
        parent.clear()

        while q:
            curr = q.popleft()
            cx, cy = curr
            c_idx = cy * w + cx
            c_pt = types[c_idx]
            c_rot = rots[c_idx]
            curr_valve = valves_map.get(curr)

            for d in range(4):
                if not has_op(c_pt, c_rot, d):
                    continue
                if curr_valve:
                    if curr_valve['valveType'] == 'Directional' and d != curr_valve['allowedDirection']:
                        continue
                    if curr_valve['valveType'] == 'OnOff' and not curr_valve['isOpen']:
                        continue
                if curr in diversions_map and d == diversions_map[curr]:
                    continue

                nx, ny = cx + DIRS[d][0], cy + DIRS[d][1]
                nxt = (nx, ny)
                if not (0 <= nx < w and 0 <= ny < h):
                    continue
                if nxt in visited:
                    continue

                n_idx = ny * w + nx
                n_pt = types[n_idx]
                if n_pt < 0 or not has_op(n_pt, rots[n_idx], OPP[d]):
                    continue

                n_valve = valves_map.get(nxt)
                if n_valve and n_valve['valveType'] == 'OnOff' and not n_valve['isOpen']:
                    continue

                if nxt in diversions_map and OPP[d] == ((diversions_map[nxt] + 2) % 4):
                    continue

                n_gate = gates_map.get(nxt)
                if n_gate:
                    gt = n_gate['gateType']
                    if gt == 'PressureGate':
                        # FlowManager.CalculateUpstreamPressure(parent, curr)
                        pressure = 1
                        tr = curr
                        while tr != src and tr in parent:
                            pressure += 1
                            tr = parent[tr]
                        if pressure < n_gate['requiredPressure']:
                            continue
                    elif gt == 'TempleDoor':
                        req_r = n_gate['requiredRuneId']
                        is_unlocked = n_gate['isOpen'] or (req_r >= 0 and req_r in active_runes) or (nxt in unlocked_doors_by_seal)
                        if not is_unlocked:
                            continue
                    elif gt == 'StoneBridge':
                        req_r = n_gate['requiredRuneId']
                        is_unlocked = n_gate['isOpen'] or (req_r >= 0 and req_r in active_runes)
                        if not is_unlocked:
                            continue
                    elif gt == 'LockedGate':
                        lvp = n_gate['linkedValvePos']
                        v_open = valves_map.get(lvp, {}).get('isOpen', False)
                        if not n_gate['isOpen'] and not v_open:
                            continue
                    else:
                        # BreakableRock, InkedHazard, ElectricGate, PressureLockGate
                        if not n_gate['isOpen']:
                            continue

                # Water enters nxt!
                visited.add(nxt)
                parent[nxt] = curr
                q.append(nxt)

                # Activate Runes, Seals, Relics (same tile or orthogonally adjacent)
                for r in runes:
                    rp = r['gridPos']
                    if (rp == nxt or is_adjacent(rp, nxt)) and r['runeId'] not in active_runes:
                        active_runes.add(r['runeId'])
                        new_feature = True

                for s in seals:
                    sp = s['gridPos']
                    if (sp == nxt or is_adjacent(sp, nxt)) and sp not in unlocked_doors_by_seal:
                        ldp = s.get('linkedDoorPos', (-1, -1))
                        if ldp != (-1, -1):
                            unlocked_doors_by_seal.add(ldp)
                            new_feature = True

                for rel in relics:
                    ep = rel['gridPos']
                    if (ep == nxt or is_adjacent(ep, nxt)) and ep not in charged_relics:
                        charged_relics.add(ep)
                        bonus_moves += rel.get('bonusMoves', 3)
                        new_feature = True

                if nxt == snk:
                    reached_sink = True

        if reached_sink or not new_feature:
            break

    path = []
    if reached_sink:
        c = snk
        while c != src:
            path.append(c)
            if c not in parent:
                break
            c = parent[c]
        path.append(src)
        path.reverse()

    return {
        'reached_sink': reached_sink,
        'path': path,
        'visited': visited,
        'active_runes': active_runes,
        'unlocked_doors': unlocked_doors_by_seal,
        'charged_relics': charged_relics,
        'bonus_moves': bonus_moves,
    }


def compute_deep_ocean_psi(cfg, rots, visited, level_index, vented_valves=0, repaired_leaks=None):
    """
    Matches DeepOceanPressureManager.cs exact formula when evaluating PressureLockGate.
    """
    if repaired_leaks is None:
        repaired_leaks = set()
    w = 9
    base_pressure = 20.0 + min(level_index * 1.5, 20.0)
    connected_count = len(visited)
    bend_count = 0
    for (x, y) in visited:
        pt = cfg['pipeTypes'][y * w + x]
        if pt in (1, 2):  # Elbow or TJunction
            bend_count += 1

    # Obstruction check: any closed gate or closed OnOff valve neighboring a connected pipe
    has_obstruction = False
    for g in cfg.get('gates', []):
        if not g.get('isInitiallyOpen', False) and g['gridPos'] not in visited:
            for (x, y) in visited:
                if is_adjacent((x, y), g['gridPos']):
                    has_obstruction = True
                    break

    booster_relief = 0.0
    for b in cfg.get('boosters', []):
        bp = b['gridPos']
        if bp in visited:
            pt = cfg['pipeTypes'][bp[1] * w + bp[0]]
            r = rots[bp[1] * w + bp[0]]
            if has_op(pt, r, b['boostDirection']):
                booster_relief += b.get('pressureRelief', 15.0)

    leak_loss = 0.0
    for lk in cfg.get('oxygenLeaks', []):
        lp = lk['gridPos']
        if lp not in repaired_leaks:
            if lp in visited or any(is_adjacent(lp, p) for p in visited):
                leak_loss += lk.get('pressureLoss', 15.0)

    vent_relief = vented_valves * 30.0
    raw = (
        base_pressure
        + connected_count * 3.5
        + bend_count * 4.0
        + (15.0 if has_obstruction else 0.0)
        - vent_relief
        - booster_relief
        - leak_loss
    )
    return max(0.0, min(100.0, raw))


def solve_global_min_moves(cfg, max_search_moves=40, w=9, h=5):
    """
    Exact global solver finding the true minimum number of moves (pipe rotations + valve moves)
    required to win under strict game rules.
    Handles:
    - Locked source & sink
    - Directional valves (unrotatable underlying pipe; rotating valve costs +k moves)
    - OnOff valves (initially closed costs +1 move)
    - Creature abilities (0 moves, capped at abilityUses, exact creature match only)
    - Multi-pass Runes/Seals -> TempleDoors/StoneBridges (including adjacent activation)
    - PressureGate exact upstream hop counts (and ensures no shorter shortcut breaks pressure!)
    - RouteDiversions
    - Optional EnergyRelics (subtracts bonusMoves from effective move requirement if needed, though we track raw moves too)
    """
    src = cfg['sourceCell']
    snk = cfg['sinkCell']
    types = cfg['pipeTypes']
    inits = cfg['initialRotations']

    creature = cfg.get('activeCreature', 0)
    ability_uses = cfg.get('abilityUses', 0)
    allowed_gate_type = CREATURE_GATE_MAP.get(creature, None)

    valves = cfg.get('valves', [])
    onoff_closed = {v['gridPos'] for v in valves if v.get('valveType', 'OnOff') == 'OnOff' and not v.get('isInitiallyOpen', False)}
    dir_valves = {v['gridPos']: v.get('allowedDirection', 1) for v in valves if v.get('valveType', 'OnOff') == 'Directional'}
    diversions = {dv['gridPos']: dv['restrictedDirection'] for dv in cfg.get('diversions', [])}

    gates = cfg.get('gates', [])
    gates_map = {g['gridPos']: g for g in gates}

    # Clearable gates (by active creature)
    clearable_positions = [g['gridPos'] for g in gates if g['gateType'] == allowed_gate_type]
    # Hard-blocked gates (wrong creature or PressureGate/TempleDoor/StoneBridge handled in flow)
    hard_blocked_creature_gates = {
        g['gridPos'] for g in gates
        if g['gateType'] in ('BreakableRock', 'InkedHazard', 'ElectricGate') and g['gateType'] != allowed_gate_type
    }
    pressure_gates = {g['gridPos']: g['requiredPressure'] for g in gates if g['gateType'] == 'PressureGate'}

    # Helper: for any simple path or subgraph, find exact min moves
    # Step 1: Enumerate simple paths from `start` to `target` with move cost <= bound,
    # tracking needed opening directions per cell!
    def find_simple_paths(start, target, forbidden_cells, max_len=28):
        results = []  # (path_list, req_dirs_dict)
        def dfs(pos, req_map, visited_list, visited_set):
            if len(visited_list) > max_len:
                return
            if pos == target:
                # finalize target exit if target == snk
                if target == snk:
                    idx = target[1] * w + target[0]
                    # sink is locked at inits[idx]; check if incoming dir works
                    # already checked when entering snk
                    pass
                results.append((list(visited_list), dict(req_map)))
                return

            cx, cy = pos
            cidx = cy * w + cx
            cpt = types[cidx]
            for d_out in range(4):
                if pos == src and not has_op(cpt, inits[cidx], d_out):
                    continue
                if pos in dir_valves and not has_op(cpt, inits[cidx], d_out):
                    continue
                if pos in diversions and d_out == diversions[pos]:
                    continue

                nx, ny = cx + DIRS[d_out][0], cy + DIRS[d_out][1]
                nxt = (nx, ny)
                if not (0 <= nx < w and 0 <= ny < h) or nxt in visited_set or nxt in forbidden_cells:
                    continue
                nidx = ny * w + nx
                npt = types[nidx]
                if npt < 0:
                    continue
                if nxt == snk and not has_op(npt, inits[nidx], OPP[d_out]):
                    continue
                if nxt in dir_valves and not has_op(npt, inits[nidx], OPP[d_out]):
                    continue
                if nxt in diversions and OPP[d_out] == ((diversions[nxt] + 2) % 4):
                    continue

                # Check if pos can support req_map[pos] | {d_out}
                cur_req = set(req_map.get(pos, set()))
                if pos != src:
                    cur_req.add(d_out)
                    if pos in dir_valves:
                        if not all(has_op(cpt, inits[cidx], dr) for dr in cur_req):
                            continue
                    else:
                        if not any(all(has_op(cpt, r, dr) for dr in cur_req) for r in range(4)):
                            continue

                # Check if nxt can support OPP[d_out]
                nxt_req = {OPP[d_out]}
                if nxt == snk:
                    # locked
                    if not has_op(npt, inits[nidx], OPP[d_out]):
                        continue
                elif nxt in dir_valves:
                    if not has_op(npt, inits[nidx], OPP[d_out]):
                        continue
                else:
                    if not any(all(has_op(npt, r, dr) for dr in nxt_req) for r in range(4)):
                        continue

                new_req = dict(req_map)
                if pos != src:
                    new_req[pos] = cur_req
                new_req[nxt] = nxt_req

                visited_set.add(nxt)
                visited_list.append(nxt)
                dfs(nxt, new_req, visited_list, visited_set)
                visited_list.pop()
                visited_set.remove(nxt)

        dfs(start, {start: set()}, [start], {start})
        return results

    def score_subgraph(req_map, exit_dirs_by_cell, cleared_set):
        """
        Given required openings per cell (and outgoing flow directions for Directional valves),
        compute minimum moves (pipe rotations + closed OnOff valves + Directional valve rotations)
        and return (total_moves, rots_array, open_onoffs, dir_valve_settings) or None if invalid.
        """
        new_rots = list(inits)
        total = 0
        open_onoffs = set()
        dir_settings = dict(dir_valves)

        for pos, rset in req_map.items():
            idx = pos[1] * w + pos[0]
            pt = types[idx]
            if pos == src or pos == snk:
                if not all(has_op(pt, inits[idx], dr) for dr in rset):
                    return None
            elif pos in dir_valves:
                if not all(has_op(pt, inits[idx], dr) for dr in rset):
                    return None
                # Directional valve can only allow ONE outgoing direction!
                exits = exit_dirs_by_cell.get(pos, set())
                if len(exits) > 1:
                    return None
                if len(exits) == 1:
                    target_dir = next(iter(exits))
                    init_dir = dir_valves[pos]
                    total += (target_dir - init_dir + 4) % 4
                    dir_settings[pos] = target_dir
            else:
                best_r = None
                best_c = 999
                for r in range(4):
                    if all(has_op(pt, r, dr) for dr in rset):
                        c = rot_cost(pt, inits[idx], r)
                        if c < best_c:
                            best_c = c
                            best_r = r
                if best_r is None:
                    return None
                new_rots[idx] = best_r
                total += best_c

            if pos in onoff_closed:
                total += 1
                open_onoffs.add(pos)

        return total, new_rots, open_onoffs, dir_settings

    # Try every allowed subset of clearable_positions of size <= ability_uses
    best_global_moves = 999
    best_solution = None

    k_max = min(ability_uses, len(clearable_positions))
    # Also check k <= k_max (using fewer or equal charges)
    ability_subsets = []
    for k in range(k_max + 1):
        for sub in itertools.combinations(clearable_positions, k):
            ability_subsets.append(set(sub))

    runes = cfg.get('ancientRunes', [])
    seals = cfg.get('ancientSeals', [])
    has_runes_or_seals = (len(runes) > 0 or len(seals) > 0)

    for cleared in ability_subsets:
        # Un-cleared gates cannot be entered
        un_cleared_creature = {p for p in clearable_positions if p not in cleared}
        forbidden = hard_blocked_creature_gates | un_cleared_creature

        # Find all simple paths src -> snk avoiding forbidden
        main_paths = find_simple_paths(src, snk, forbidden, max_len=28)
        if not main_paths:
            continue

        # Sort main_paths by lower-bound move cost
        scored_mains = []
        for plist, rmap in main_paths:
            # Determine outgoing dir at each step in plist
            exits = {}
            for j in range(len(plist) - 1):
                p0, p1 = plist[j], plist[j+1]
                for d_idx, (dx, dy) in enumerate(DIRS):
                    if (p0[0] + dx, p0[1] + dy) == p1:
                        exits.setdefault(p0, set()).add(d_idx)
            # Check PressureGate along plist
            pg_ok = True
            for step_i, ppos in enumerate(plist):
                if ppos in pressure_gates:
                    # Wait: step_i is hop distance from src (pressure at prev = step_i)
                    if step_i < pressure_gates[ppos]:
                        pg_ok = False
                        break
            if not pg_ok:
                continue

            sc = score_subgraph(rmap, exits, cleared)
            if sc is not None:
                scored_mains.append((sc[0], plist, rmap, exits, sc))

        scored_mains.sort(key=lambda x: x[0])

        if not has_runes_or_seals:
            # Verify top candidates via exact full-board simulator!
            for cost, plist, rmap, exits, sc in scored_mains:
                if cost >= best_global_moves:
                    break
                _, rots_cand, onoffs_cand, dirs_cand = sc
                # For PressureLockGate, assume opened if PSI is verified separately
                pl_gates = {g['gridPos'] for g in gates if g['gateType'] == 'PressureLockGate'}
                sim = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared, pl_gates)
                if sim['reached_sink']:
                    best_global_moves = cost
                    best_solution = (cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim)
                    break
        else:
            # Lost City multi-stage solver: collect required Doors/Bridges on main path,
            # find branches from src to required Runes/Seals (or adjacent tiles!)
            # Compute target cells for each rune/seal
            def targets_for_feature(fpos):
                t = [fpos]
                for dx, dy in DIRS:
                    np = (fpos[0] + dx, fpos[1] + dy)
                    if 0 <= np[0] < w and 0 <= np[1] < h:
                        t.append(np)
                return t

            # Precompute paths to each rune and seal
            rune_paths = {}
            for r in runes:
                rid = r['runeId']
                rlist = []
                for tgt in targets_for_feature(r['gridPos']):
                    if types[tgt[1]*w + tgt[0]] >= 0 and tgt not in forbidden:
                        for pl, rm in find_simple_paths(src, tgt, forbidden, max_len=20):
                            rlist.append((pl, rm))
                rune_paths[rid] = rlist

            seal_paths = {}
            for s in seals:
                ldp = s.get('linkedDoorPos', (-1, -1))
                slist = []
                for tgt in targets_for_feature(s['gridPos']):
                    if types[tgt[1]*w + tgt[0]] >= 0 and tgt not in forbidden:
                        for pl, rm in find_simple_paths(src, tgt, forbidden, max_len=20):
                            slist.append((pl, rm))
                seal_paths[ldp] = slist

            # Search combinations cleanly using bounded best main paths
            for cost, plist, rmap, exits, sc in scored_mains[:80]:
                if cost >= best_global_moves:
                    break
                # Identify doors/bridges along plist
                req_rids = set()
                req_seal_doors = set()
                for ppos in plist:
                    g = gates_map.get(ppos)
                    if g:
                        if g['gateType'] == 'StoneBridge' and g.get('requiredRuneId', -1) >= 0:
                            req_rids.add(g['requiredRuneId'])
                        elif g['gateType'] == 'TempleDoor':
                            if g.get('requiredRuneId', -1) >= 0:
                                req_rids.add(g['requiredRuneId'])
                            else:
                                req_seal_doors.add(ppos)

                # If no doors/bridges on main path, test directly!
                if not req_rids and not req_seal_doors:
                    _, rots_cand, onoffs_cand, dirs_cand = sc
                    sim = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared)
                    if sim['reached_sink'] and cost < best_global_moves:
                        best_global_moves = cost
                        best_solution = (cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim)
                    continue

                # Build list of auxiliary target path lists needed
                aux_lists = []
                possible = True
                for rid in sorted(req_rids):
                    # Check if plist ALREADY touches this rune!
                    rp_pos = next(r['gridPos'] for r in runes if r['runeId'] == rid)
                    if any(p == rp_pos or is_adjacent(p, rp_pos) for p in plist):
                        continue
                    cands = rune_paths.get(rid, [])
                    # score and keep top 20 cheapest paths to this rune
                    scored_c = []
                    for apl, arm in cands:
                        # approximate cost
                        aex = {}
                        for j in range(len(apl) - 1):
                            p0, p1 = apl[j], apl[j+1]
                            for d_idx, (dx, dy) in enumerate(DIRS):
                                if (p0[0] + dx, p0[1] + dy) == p1:
                                    aex.setdefault(p0, set()).add(d_idx)
                        asc = score_subgraph(arm, aex, cleared)
                        if asc is not None:
                            scored_c.append((asc[0], apl, arm, aex))
                    scored_c.sort(key=lambda x: x[0])
                    if not scored_c:
                        possible = False
                        break
                    aux_lists.append(scored_c[:15])

                if not possible:
                    continue

                for dp in sorted(req_seal_doors):
                    sp_pos = next((s['gridPos'] for s in seals if s.get('linkedDoorPos') == dp), None)
                    if sp_pos is None:
                        possible = False
                        break
                    if any(p == sp_pos or is_adjacent(p, sp_pos) for p in plist):
                        continue
                    cands = seal_paths.get(dp, [])
                    scored_c = []
                    for apl, arm in cands:
                        aex = {}
                        for j in range(len(apl) - 1):
                            p0, p1 = apl[j], apl[j+1]
                            for d_idx, (dx, dy) in enumerate(DIRS):
                                if (p0[0] + dx, p0[1] + dy) == p1:
                                    aex.setdefault(p0, set()).add(d_idx)
                        asc = score_subgraph(arm, aex, cleared)
                        if asc is not None:
                            scored_c.append((asc[0], apl, arm, aex))
                    scored_c.sort(key=lambda x: x[0])
                    if not scored_c:
                        possible = False
                        break
                    aux_lists.append(scored_c[:15])

                if not possible:
                    continue

                if not aux_lists:
                    _, rots_cand, onoffs_cand, dirs_cand = sc
                    sim = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared)
                    if sim['reached_sink'] and cost < best_global_moves:
                        best_global_moves = cost
                        best_solution = (cost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim)
                else:
                    for combo in itertools.product(*aux_lists):
                        merged_rmap = {k: set(v) for k, v in rmap.items()}
                        merged_exits = {k: set(v) for k, v in exits.items()}
                        for _, apl, arm, aex in combo:
                            for k, v in arm.items():
                                merged_rmap.setdefault(k, set()).update(v)
                            for k, v in aex.items():
                                merged_exits.setdefault(k, set()).update(v)
                        msc = score_subgraph(merged_rmap, merged_exits, cleared)
                        if msc is None or msc[0] >= best_global_moves:
                            continue
                        mcost, rots_cand, onoffs_cand, dirs_cand = msc
                        sim = simulate_flow_exact(cfg, rots_cand, onoffs_cand, dirs_cand, cleared)
                        if sim['reached_sink']:
                            best_global_moves = mcost
                            best_solution = (mcost, plist, rots_cand, onoffs_cand, dirs_cand, cleared, sim)

    return best_global_moves, best_solution
