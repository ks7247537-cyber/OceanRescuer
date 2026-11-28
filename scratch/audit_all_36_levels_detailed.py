import re

DX = [0, 1, 0, -1]
DY = [1, 0, -1, 0]
OPP = [2, 3, 0, 1]
BASE = {
    0: [False, True, False, True],
    1: [False, False, True, True],
    2: [True, True, False, True],
    3: [True, True, True, True],
}

def has_open(t, r, d):
    if t < 0 or t > 3:
        return False
    return BASE[t][(d - (r % 4) + 4) % 4]

def parse_asset(path):
    txt = open(path, encoding='utf-8').read()
    def get_val(key, cast=str):
        m = re.search(rf'^\s*{key}:\s*(.*)$', txt, re.M)
        return cast(m.group(1).strip()) if m else None
    def get_vec(key):
        m = re.search(rf'^\s*{key}:\s*\{{x:\s*(-?\d+),\s*y:\s*(-?\d+)\}}', txt, re.M)
        return (int(m.group(1)), int(m.group(2))) if m else None
    def get_arr(key):
        m = re.search(rf'^\s*{key}:\n(.*?)(?=\n  [a-zA-Z]|\Z)', txt, re.M | re.S)
        if not m:
            return []
        items = []
        for l in m.group(1).strip().splitlines():
            l = l.strip()
            if l.startswith('-'):
                items.append(int(l[1:].strip()))
        return items

    cols = get_val('cols', int)
    rows = get_val('rows', int)
    src = get_vec('sourceCell')
    snk = get_vec('sinkCell')
    max_moves = get_val('maxMoves', int)
    stars3 = get_val('targetMovesFor3Stars', int)
    pt = get_arr('pipeTypes')
    init = get_arr('initialRotations')
    sol = get_arr('solutionRotations')

    def bfs(rots):
        vis = set([src])
        q = [src]
        parent = {}
        while q:
            cx, cy = q.pop(0)
            if (cx, cy) == snk:
                path = []
                cur = snk
                while cur != src:
                    path.append(cur)
                    cur = parent[cur]
                path.append(src)
                path.reverse()
                return True, path
            ct = pt[cy * cols + cx]
            cr = rots[cy * cols + cx]
            for d in range(4):
                if not has_open(ct, cr, d):
                    continue
                nx, ny = cx + DX[d], cy + DY[d]
                if not (0 <= nx < cols and 0 <= ny < rows):
                    continue
                if (nx, ny) in vis:
                    continue
                nt = pt[ny * cols + nx]
                nr = rots[ny * cols + nx]
                if nt < 0:
                    continue
                if has_open(nt, nr, OPP[d]):
                    vis.add((nx, ny))
                    parent[(nx, ny)] = (cx, cy)
                    q.append((nx, ny))
        return False, []

    init_solved, _ = bfs(init)
    sol_solved, path = bfs(sol)
    min_moves = 0
    for (x, y) in path:
        if (x, y) in (src, snk):
            continue
        idx = y * cols + x
        t = pt[idx]
        ir = init[idx] % 4
        sr = sol[idx] % 4
        if t == 3:
            continue
        elif t == 0:
            if (ir % 2) != (sr % 2):
                min_moves += 1
        else:
            min_moves += (sr - ir + 4) % 4

    non_empty = sum(1 for x in pt if x >= 0)
    return {
        'path': path, 'sol_solved': sol_solved, 'init_solved': init_solved,
        'src': src, 'snk': snk, 'max_moves': max_moves, 'stars3': stars3, 'min_moves': min_moves,
        'non_empty': non_empty, 'types': [pt.count(i) for i in range(4)],
        'pt': pt, 'init': init, 'sol': sol, 'txt': txt
    }

all_layouts = {}
for world in ['CoralReef', 'DeepOcean', 'LostCity']:
    print(f'=== {world} ===')
    for i in range(1, 13):
        p = f'Assets/Resources/Levels/{world}/Level_{i:02d}.asset'
        info = parse_asset(p)
        layout_sig = tuple(info['pt'])
        dup = all_layouts.get(layout_sig)
        all_layouts.setdefault(layout_sig, []).append(f'{world}/L{i:02d}')
        print(f'L{i:02d}: sol={str(info["sol_solved"]):5s} initSolved={str(info["init_solved"]):5s} path={len(info["path"]):2d} tiles={info["non_empty"]:2d} (S,E,T,X)={info["types"]} min={info["min_moves"]:2d} 3*={info["stars3"]:2d} max={info["max_moves"]:2d} src={info["src"]} snk={info["snk"]}')

print('\n=== DUPLICATE LAYOUTS ===')
for sig, names in all_layouts.items():
    if len(names) > 1:
        print('DUPLICATE:', names)
