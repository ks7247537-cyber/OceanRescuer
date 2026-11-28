import os, sys, re
from puzzle_designer import solve_bfs, calc_min_moves

# ─────────────────────────────────────────────────────────────────────────────
# Helper: create grid from lines of string or list of (x, y, pipe_type, sol_rot)
# pipe_type: 0=Straight, 1=Elbow, 2=TJunction, 3=Cross
# ─────────────────────────────────────────────────────────────────────────────

def create_level(source, sink, tiles_dict, valves=None, gates=None, boosters=None, leaks=None, tremors=None, runes=None, relics=None, seals=None):
    cols = 9
    rows = 5
    pipe_types = [-1] * (cols * rows)
    sol_rots = [0] * (cols * rows)
    
    for (x, y), (pt, sr) in tiles_dict.items():
        idx = y * cols + x
        pipe_types[idx] = pt
        sol_rots[idx] = sr

    # Ensure source and sink exist
    sx, sy = source
    tx, ty = sink
    if pipe_types[sy * cols + sx] < 0:
        pipe_types[sy * cols + sx] = 0
        sol_rots[sy * cols + sx] = 0
    if pipe_types[ty * cols + tx] < 0:
        pipe_types[ty * cols + tx] = 0
        sol_rots[ty * cols + tx] = 0

    # Scramble initial rotations
    init_rots = list(sol_rots)
    for idx, pt in enumerate(pipe_types):
        if pt < 0: continue
        cx = idx % cols
        cy = idx // cols
        if (cx, cy) == source or (cx, cy) == sink:
            init_rots[idx] = sol_rots[idx]
            continue
        # Deterministic scramble
        scramble = ((cx * 3 + cy * 7 + pt * 2) % 3) + 1
        if pt == 0:
            init_rots[idx] = (sol_rots[idx] + 1) % 2
        else:
            init_rots[idx] = (sol_rots[idx] + scramble) % 4

    return {
        "source": source,
        "sink": sink,
        "pipe_types": pipe_types,
        "init_rots": init_rots,
        "sol_rots": sol_rots,
        "valves": valves or [],
        "gates": gates or [],
        "boosters": boosters or [],
        "leaks": leaks or [],
        "tremors": tremors or [],
        "runes": runes or [],
        "relics": relics or [],
        "seals": seals or []
    }

print("Level builder helper ready.")
