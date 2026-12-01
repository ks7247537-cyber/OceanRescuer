import os, re, heapq
from collections import deque

BASE_OPENINGS = [
    [False, True, False, True],   # 0: Straight (Right, Left at rot 0)
    [False, False, True, True],   # 1: Elbow (Down, Left at rot 0)
    [True, True, False, True],    # 2: TJunction (Up, Right, Left at rot 0)
    [True, True, True, True]      # 3: Cross
]
DIRS = [(0, 1), (1, 0), (0, -1), (-1, 0)] # 0:Up, 1:Right, 2:Down, 3:Left
OPP = [2, 3, 0, 1]

def has_op(pt, rot, d):
    if pt < 0 or pt > 3: return False
    return BASE_OPENINGS[pt][(d - rot + 4) % 4]

def rot_cost(pt, r0, r1):
    if pt < 0 or pt == 3: return 0
    if pt == 0: return 0 if (r0 % 2) == (r1 % 2) else 1
    return (r1 - r0 + 4) % 4

def parse_asset(path):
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
        return [int(x.strip()) for x in re.findall(r'-?\d+', m.group(1))] if m else []
    
    # Parse lists of objects
    def parse_list(section):
        m = re.search(rf'^\s*{section}:\s*(\[\])?\n((?:\s+-[\s\S]*?)?)(?=^\s*[a-zA-Z0-9_]+:|\Z)', text, re.M)
        if not m or m.group(1) == '[]': return []
        items = []
        blocks = re.split(r'\n\s+- ', '\n' + m.group(2))
        for b in blocks[1:]:
            obj = {}
            for line in b.split('\n'):
                if ':' in line:
                    k, v = line.split(':', 1)
                    k = k.strip(); v = v.strip()
                    vm = re.match(r'\{x:\s*(-?\d+),\s*y:\s*(-?\d+)\}', v)
                    if vm: obj[k] = (int(vm.group(1)), int(vm.group(2)))
                    elif v in ('true', 'false'): obj[k] = (v == 'true')
                    elif re.match(r'^-?\d+$', v): obj[k] = int(v)
                    else: obj[k] = v
            items.append(obj)
        return items

    return {
        'levelNumber': get_int('levelNumber'),
        'levelName': get_str('levelName'),
        'maxMoves': get_int('maxMoves'),
        'target3': get_int('targetMovesFor3Stars'),
        'activeCreature': get_int('activeCreature'),
        'abilityUses': get_int('abilityUses'),
        'src': get_vec2('sourceCell'),
        'snk': get_vec2('sinkCell'),
        'types': get_array('pipeTypes'),
        'inits': get_array('initialRotations'),
        'sols': get_array('solutionRotations'),
        'valves': parse_list('valves'),
        'gates': parse_list('gates'),
        'runes': parse_list('ancientRunes'),
        'seals': parse_list('ancientSeals'),
        'relics': parse_list('energyRelics'),
    }

def min_moves_ignoring_gates(d):
    # Dijkstra / shortest path in rotation-cost space (ignoring gates/valves to find LOWER BOUND!)
    # Notice: any node can take a needed rotation! Wait: in a simple shortest-path relaxation, 
    # if we just want minimum moves along ANY simple path from src to snk where no tile contradicts itself:
    w, h = 9, 5
    src, snk = d['src'], d['snk']
    types, inits = d['types'], d['inits']
    
    # We can find the true minimum move path using branch-and-bound / A* over partial path assignments
    # state: (cost, curr_pos, path_tuple, required_rot_dict)
    # Since a simple path only visits each tile once, each tile along the path has fixed entry/exit dirs!
    # Wait: what if a T-junction/Cross is used? It just needs openings in entry & exit!
    best_cost = 999
    best_path = None
    
    def dfs(pos, req_dirs_map, visited, cost_so_far):
        nonlocal best_cost, best_path
        if cost_so_far >= best_cost:
            return
        if pos == snk:
            # verify snk exits to Right (1) or just verify snk rotation with Right (1)
            idx = pos[1]*w + pos[0]
            pt = types[idx]
            req = set(req_dirs_map[pos]) | {1}
            # find min rot for snk
            c_snk = 999
            for r in range(4):
                if all(has_op(pt, r, dr) for dr in req):
                    c_snk = min(c_snk, rot_cost(pt, inits[idx], r))
            if c_snk < 999:
                # wait: cost_so_far already checked intermediate tiles, we evaluate exact sum at end
                total = 0
                for p, rset in req_dirs_map.items():
                    pidx = p[1]*w + p[0]
                    ppt = types[pidx]
                    if p == src or p == snk:
                        continue
                    mc = 999
                    for r in range(4):
                        if all(has_op(ppt, r, dr) for dr in rset):
                            mc = min(mc, rot_cost(ppt, inits[pidx], r))
                    total += mc
                if total < best_cost:
                    best_cost = total
                    best_path = list(visited)
            return

        cx, cy = pos
        for d_out in range(4):
            # if pos == src, src is locked! Check src actual openings!
            idx = cy*w + cx
            if pos == src and not has_op(types[idx], inits[idx], d_out):
                continue
            nx, ny = cx + DIRS[d_out][0], cy + DIRS[d_out][1]
            nxt = (nx, ny)
            if not (0 <= nx < w and 0 <= ny < h) or nxt in visited:
                continue
            nidx = ny*w + nx
            npt = types[nidx]
            if npt < 0: continue
            if nxt == snk and not has_op(npt, inits[nidx], OPP[d_out]):
                continue
            
            # compute incremental min cost for curr pos (if not src)
            inc = 0
            new_req = dict(req_dirs_map)
            if pos != src:
                rset = set(new_req[pos]) | {d_out}
                new_req[pos] = rset
                mc_old = min((rot_cost(types[idx], inits[idx], r) for r in range(4) if all(has_op(types[idx], r, dr) for dr in req_dirs_map[pos])), default=999)
                mc_new = min((rot_cost(types[idx], inits[idx], r) for r in range(4) if all(has_op(types[idx], r, dr) for dr in rset)), default=999)
                if mc_new >= 999: continue
                inc = mc_new - mc_old
            
            # check nxt can accept OPP[d_out]
            nxt_rset = {OPP[d_out]}
            if nxt == snk: nxt_rset.add(1)
            mc_nxt = min((rot_cost(npt, inits[nidx], r) for r in range(4) if all(has_op(npt, r, dr) for dr in nxt_rset)), default=999)
            if mc_nxt >= 999: continue
            if nxt != snk:
                inc += mc_nxt
            new_req[nxt] = nxt_rset
            
            dfs(nxt, new_req, visited + [nxt], cost_so_far + inc)

    dfs(src, {src: set()}, [src], 0)
    return best_cost, best_path

for folder in ['CoralReef', 'DeepOcean', 'LostCity']:
    print(f'\n=== {folder} CURRENT LOWER-BOUND AUDIT ===')
    for i in range(1, 13):
        d = parse_asset(f'Assets/Resources/Levels/{folder}/Level_{i:02d}.asset')
        best_c, best_p = min_moves_ignoring_gates(d)
        print(f"L{i:02d} {d['levelName']:22s} | maxMoves={d['maxMoves']:2d} | 3*={d['target3']:2d} | PurePipeMinMoves={best_c:2d} | pathLen={len(best_p) if best_p else 0}")
