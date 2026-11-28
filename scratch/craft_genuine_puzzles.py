# Master Genuine Puzzle Crafting Script
import os, sys, re, random

# Pipe opening bitmasks: [Up, Right, Down, Left]
# Straight: [False, True, False, True] (Horizontal at rot 0)
# Elbow: [False, False, True, True] (Down & Left at rot 0)
# TJunction: [True, True, False, True] (Up, Right, Left at rot 0)
# Cross: [True, True, True, True]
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

def verify_flow(types, rots, src, snk, w=9, h=5):
    q = [src]
    visited = {src}
    while q:
        cx, cy = q.pop(0)
        c_idx = cy * w + cx
        c_pt = types[c_idx]
        c_rot = rots[c_idx]
        for d in range(4):
            if has_op(c_pt, c_rot, d):
                nx, ny = cx + DIRS[d][0], cy + DIRS[d][1]
                if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in visited:
                    n_idx = ny * w + nx
                    n_pt = types[n_idx]
                    n_rot = rots[n_idx]
                    if n_pt >= 0 and has_op(n_pt, n_rot, OPP[d]):
                        visited.add((nx, ny))
                        q.append((nx, ny))
    return snk in visited, len(visited)
