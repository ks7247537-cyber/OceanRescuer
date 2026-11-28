import os, sys, re
from puzzle_designer import solve_bfs, calc_min_moves

# Base openings:
# 0: Straight (H=0, V=1)
# 1: Elbow (0=Down/Left, 1=Up/Left, 2=Up/Right, 3=Down/Right)
# 2: TJunction (0=Up/Right/Left, 1=Up/Right/Down, 2=Right/Down/Left, 3=Up/Down/Left)
# 3: Cross (all 4)

# ─────────────────────────────────────────────────────────────────────────────
# Helper to build level data from a grid description
# ─────────────────────────────────────────────────────────────────────────────
def make_level(src, snk, tiles, valves=None, gates=None, boosters=None, leaks=None, tremors=None, runes=None, relics=None, seals=None):
    # tiles: dict of (x, y) -> (pipe_type, sol_rot)
    pts = [-1] * 45
    srots = [0] * 45
    for (x, y), (pt, sr) in tiles.items():
        idx = y * 9 + x
        pts[idx] = pt
        srots[idx] = sr
    
    # Ensure src & snk
    pts[src[1] * 9 + src[0]] = 0
    srots[src[1] * 9 + src[0]] = 0 # Horizontal
    pts[snk[1] * 9 + snk[0]] = 0
    srots[snk[1] * 9 + snk[0]] = 0 # Horizontal

    # Initial scrambled rotations
    irots = list(srots)
    for idx, pt in enumerate(pts):
        if pt < 0: continue
        x, y = idx % 9, idx // 9
        if (x, y) == src or (x, y) == snk:
            continue
        scramble = ((x * 3 + y * 7 + pt * 2) % 3) + 1
        if pt == 0:
            irots[idx] = (srots[idx] + 1) % 2
        else:
            irots[idx] = (srots[idx] + scramble) % 4

    return {
        "src": src, "snk": snk,
        "pts": pts, "irots": irots, "srots": srots,
        "valves": valves or [],
        "gates": gates or [],
        "boosters": boosters or [],
        "leaks": leaks or [],
        "tremors": tremors or [],
        "runes": runes or [],
        "relics": relics or [],
        "seals": seals or []
    }

print("make_level helper ready.")
