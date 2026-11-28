# Dynamic Multi-Pass Flow Simulator matching FlowManager.cs
import os, sys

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

def is_adjacent(p1, p2):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1]) == 1

def simulate_dynamic_flow(cfg, types, rots, w=9, h=5):
    src = cfg['sourceCell']
    snk = cfg['sinkCell']

    # Setup valves
    valves_dict = {}
    for v in cfg.get('valves', []):
        valves_dict[v['gridPos']] = {
            'valveType': v.get('valveType', 'OnOff'),
            'isOpen': v.get('isInitiallyOpen', True), # Assumed opened in solution
            'allowedDirection': v.get('allowedDirection', 1)
        }

    # Setup gates
    gates_dict = {}
    for g in cfg.get('gates', []):
        gates_dict[g['gridPos']] = {
            'gateType': g.get('gateType', 'BreakableRock'),
            'isOpen': g.get('isOpen', False),
            'requiredPressure': g.get('requiredPressure', 0),
            'requiredRuneId': g.get('requiredRuneId', 0),
            'linkedValvePos': g.get('linkedValvePos', (-1, -1))
        }

    runes = cfg.get('ancientRunes', [])
    seals = cfg.get('ancientSeals', [])

    active_runes = set()
    active_seals = set()
    reached_sink = False
    parent = {}

    # Multi-pass BFS matching FlowManager.cs (up to 4 passes)
    for pass_num in range(4):
        new_feature = False
        visited = set([src])
        q = [src]
        parent.clear()

        while q:
            curr = q.pop(0)
            cx, cy = curr
            c_idx = cy * w + cx
            c_pt = types[c_idx]
            c_rot = rots[c_idx]

            curr_valve = valves_dict.get(curr)

            for d in range(4):
                if not has_op(c_pt, c_rot, d):
                    continue

                # Valve check on current tile
                if curr_valve:
                    if curr_valve['valveType'] == 'Directional' and d != curr_valve['allowedDirection']:
                        continue
                    if curr_valve['valveType'] == 'OnOff' and not curr_valve['isOpen']:
                        continue

                nx = cx + DIRS[d][0]
                ny = cy + DIRS[d][1]
                nxt = (nx, ny)

                if nx < 0 or nx >= w or ny < 0 or ny >= h:
                    continue
                if nxt in visited:
                    continue

                n_idx = ny * w + nx
                n_pt = types[n_idx]
                n_rot = rots[n_idx]

                if n_pt < 0 or not has_op(n_pt, n_rot, OPP[d]):
                    continue

                # Neighbor valve check
                n_valve = valves_dict.get(nxt)
                if n_valve and n_valve['valveType'] == 'OnOff' and not n_valve['isOpen']:
                    continue

                # Neighbor gate check
                n_gate = gates_dict.get(nxt)
                if n_gate:
                    gtype = n_gate['gateType']
                    if gtype == 'PressureGate':
                        # Calculate upstream pressure
                        pressure = 1
                        tracer = curr
                        while tracer != src and tracer in parent:
                            pressure += 1
                            tracer = parent[tracer]
                        if pressure < n_gate['requiredPressure']:
                            continue # Blocked by insufficient pressure
                    elif gtype == 'TempleDoor':
                        req_r = n_gate['requiredRuneId']
                        is_unlocked = (req_r in active_runes) or (nxt in active_seals)
                        if not is_unlocked and not n_gate['isOpen']:
                            continue
                    elif gtype == 'StoneBridge':
                        req_r = n_gate['requiredRuneId']
                        is_lowered = req_r in active_runes
                        if not is_lowered and not n_gate['isOpen']:
                            continue
                    elif gtype == 'LockedGate':
                        lvp = n_gate['linkedValvePos']
                        is_v_open = valves_dict.get(lvp, {}).get('isOpen', False)
                        if not is_v_open and not n_gate['isOpen']:
                            continue
                    elif gtype in ['BreakableRock', 'InkedHazard', 'ElectricGate']:
                        # In solution, obstacles are cleared by companion abilities or valves
                        pass

                # Water connects!
                visited.add(nxt)
                parent[nxt] = curr

                # Check Rune activation (on or adjacent)
                for r in runes:
                    rpos = r['gridPos']
                    if (rpos == nxt or is_adjacent(rpos, nxt)) and r['runeId'] not in active_runes:
                        active_runes.add(r['runeId'])
                        new_feature = True

                # Check Seal activation
                for s in seals:
                    spos = s['gridPos']
                    if (spos == nxt or is_adjacent(spos, nxt)) and spos not in active_seals:
                        active_seals.add(s.get('linkedDoorPos', (-1, -1)))
                        new_feature = True

                q.append(nxt)

                if nxt == snk:
                    reached_sink = True

        if reached_sink or not new_feature:
            break

    return reached_sink, len(visited), active_runes, active_seals
