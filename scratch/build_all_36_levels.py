import os
import re
import random
from puzzle_designer import solve_bfs, calc_min_moves, BASE_OPENINGS

# ─────────────────────────────────────────────────────────────────────────────
# Helper: Path builder
# Takes a list of waypoints [(x, y), (x, y), ...], computes pipe types and solution rotations
# ─────────────────────────────────────────────────────────────────────────────
def build_route(waypoints, cols=9, rows=5, decoys=None):
    pipe_types = [-1] * (cols * rows)
    sol_rots = [0] * (cols * rows)
    
    # Map cell to incoming and outgoing directions
    # Up=0, Right=1, Down=2, Left=3
    DIR_MAP = {
        (0, 1): 0,   # Up
        (1, 0): 1,   # Right
        (0, -1): 2,  # Down
        (-1, 0): 3   # Left
    }
    
    cell_dirs = {}
    for i in range(len(waypoints)):
        curr = waypoints[i]
        dirs = []
        if i > 0:
            prev = waypoints[i - 1]
            d_in = (prev[0] - curr[0], prev[1] - curr[1])
            dirs.append(DIR_MAP[d_in])
        if i < len(waypoints) - 1:
            nxt = waypoints[i + 1]
            d_out = (nxt[0] - curr[0], nxt[1] - curr[1])
            dirs.append(DIR_MAP[d_out])
        cell_dirs[curr] = dirs

    for cell, dirs in cell_dirs.items():
        cx, cy = cell
        idx = cy * cols + cx
        if len(dirs) == 1:
            # Source or Sink: Straight pipe pointing towards connection
            d = dirs[0]
            pipe_types[idx] = 0 # Straight
            sol_rots[idx] = 0 if d in (1, 3) else 1
        elif len(dirs) == 2:
            d1, d2 = sorted(dirs)
            if (d1, d2) in [(1, 3)]:
                pipe_types[idx] = 0 # Straight Horizontal
                sol_rots[idx] = 0
            elif (d1, d2) in [(0, 2)]:
                pipe_types[idx] = 0 # Straight Vertical
                sol_rots[idx] = 1
            elif (d1, d2) == (2, 3): # Down, Left -> Elbow rot 0
                pipe_types[idx] = 1
                sol_rots[idx] = 0
            elif (d1, d2) == (0, 3): # Up, Left -> Elbow rot 1
                pipe_types[idx] = 1
                sol_rots[idx] = 1
            elif (d1, d2) == (0, 1): # Up, Right -> Elbow rot 2
                pipe_types[idx] = 1
                sol_rots[idx] = 2
            elif (d1, d2) == (1, 2): # Right, Down -> Elbow rot 3
                pipe_types[idx] = 1
                sol_rots[idx] = 3
            else:
                raise ValueError(f"Unknown elbow dirs {dirs} at {cell}")
        elif len(dirs) == 3:
            pipe_types[idx] = 2 # TJunction
            # Base TJunction has Up(0), Right(1), Left(3). Missing Down(2).
            # Rot 0: missing Down(2)
            # Rot 1: missing Left(3)
            # Rot 2: missing Up(0)
            # Rot 3: missing Right(1)
            missing = [d for d in range(4) if d not in dirs][0]
            missing_to_rot = {2: 0, 3: 1, 0: 2, 1: 3}
            sol_rots[idx] = missing_to_rot[missing]
        elif len(dirs) == 4:
            pipe_types[idx] = 3 # Cross
            sol_rots[idx] = 0

    # Add decoy/distractor pipes
    if decoys:
        for cx, cy, pt, rot in decoys:
            idx = cy * cols + cx
            if pipe_types[idx] < 0:
                pipe_types[idx] = pt
                sol_rots[idx] = rot

    # Scramble initial rotations so path is NOT solved initially
    # Rotate each non-source/sink pipe by a deterministic offset (1, 2, or 3)
    init_rots = list(sol_rots)
    for idx, pt in enumerate(pipe_types):
        if pt < 0:
            continue
        cx = idx % cols
        cy = idx // cols
        if (cx, cy) == waypoints[0] or (cx, cy) == waypoints[-1]:
            # Source and Sink are locked and face connection
            init_rots[idx] = sol_rots[idx]
            continue
        # Deterministic scramble
        scramble_offset = ((cx * 3 + cy * 7 + pt * 2) % 3) + 1
        if pt == 0: # Straight symmetry 2
            init_rots[idx] = (sol_rots[idx] + 1) % 2
        else:
            init_rots[idx] = (sol_rots[idx] + scramble_offset) % 4

    return pipe_types, init_rots, sol_rots

print("Path builder ready.")
