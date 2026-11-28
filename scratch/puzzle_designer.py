import copy

DX = [0, 1, 0, -1]  # Up=0, Right=1, Down=2, Left=3
DY = [1, 0, -1, 0]
Opposite = [2, 3, 0, 1]

BASE_OPENINGS = {
    0: [False, True, False, True],   # Straight: Right & Left at rot 0
    1: [False, False, True, True],   # Elbow: Down & Left at rot 0
    2: [True, True, False, True],    # TJunction: Up, Right, Left at rot 0
    3: [True, True, True, True]      # Cross: All 4 sides
}

def has_opening(pipe_type, rot, direction):
    if pipe_type < 0:
        return False
    base = BASE_OPENINGS[pipe_type]
    adj = (direction - rot + 4) % 4
    return base[adj]

def is_connected(pt1, rot1, pt2, rot2, dir_from_1_to_2):
    return has_opening(pt1, rot1, dir_from_1_to_2) and has_opening(pt2, rot2, Opposite[dir_from_1_to_2])

def solve_bfs(cols, rows, pipe_types, rotations, source, sink):
    visited = {source: None}
    queue = [source]
    while queue:
        curr = queue.pop(0)
        cx, cy = curr
        pt_curr = pipe_types[cy * cols + cx]
        rot_curr = rotations[cy * cols + cx]
        if pt_curr < 0:
            continue
        for d in range(4):
            if not has_opening(pt_curr, rot_curr, d):
                continue
            nx, ny = cx + DX[d], cy + DY[d]
            if nx < 0 or nx >= cols or ny < 0 or ny >= rows:
                continue
            if (nx, ny) in visited:
                continue
            pt_next = pipe_types[ny * cols + nx]
            rot_next = rotations[ny * cols + nx]
            if pt_next < 0:
                continue
            if not has_opening(pt_next, rot_next, Opposite[d]):
                continue
            visited[(nx, ny)] = curr
            queue.append((nx, ny))
            if (nx, ny) == sink:
                # Reconstruct path
                path = []
                c = sink
                while c is not None:
                    path.append(c)
                    c = visited[c]
                path.reverse()
                return True, path
    return False, []

def calc_min_moves(pipe_types, init_rots, sol_rots, path_cells=None):
    moves = 0
    for idx, pt in enumerate(pipe_types):
        if pt < 0:
            continue
        col = idx % 9
        row = idx // 9
        if path_cells is not None and (col, row) not in path_cells:
            continue
        irot = init_rots[idx]
        srot = sol_rots[idx]
        if pt == 0: # Straight has symmetry 2
            diff = (srot - irot) % 2
            moves += diff
        elif pt == 1 or pt == 2: # Elbow / T has symmetry 4
            diff = (srot - irot) % 4
            moves += diff
        elif pt == 3: # Cross has symmetry 1
            pass
    return moves

print("puzzle_designer loaded.")
