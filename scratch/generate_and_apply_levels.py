import os
import re
from puzzle_designer import solve_bfs, calc_min_moves
from build_all_36_levels import build_route

# ─────────────────────────────────────────────────────────────────────────────
# Level specifications
# ─────────────────────────────────────────────────────────────────────────────

LEVELS_CONFIG = {
    # ── World 0: Coral Reef ──────────────────────────────────────────────────
    ("CoralReef", 1): {
        "name": "Sunken Shallows", "diff": "Easy", "cr": 0, "ab": 2,
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 1, 0, 0), (6, 1, 0, 0)],
        "3*": 10, "max": 20
    },
    ("CoralReef", 2): {
        "name": "Clownfish Cove", "diff": "Easy", "cr": 0, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [],
        "3*": 10, "max": 22
    },
    ("CoralReef", 3): {
        "name": "Turtle Shoals", "diff": "Easy", "cr": 1, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(3, 2, 0, 1), (5, 1, 0, 1)],
        "3*": 12, "max": 24
    },
    ("CoralReef", 4): {
        "name": "Anemone Path", "diff": "Easy", "cr": 1, "ab": 2,
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 1, 1, 0), (6, 3, 1, 2)],
        "3*": 14, "max": 26
    },
    ("CoralReef", 5): {
        "name": "Coral Lagoon", "diff": "Medium", "cr": 1, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (3, 3), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (7, 3), (8, 3)],
        "decoys": [(3, 0, 0, 1), (5, 1, 0, 1), (2, 2, 1, 0), (6, 3, 1, 1)],
        "3*": 16, "max": 28
    },
    ("CoralReef", 6): {
        "name": "Reef Crossing", "diff": "Medium", "cr": 1, "ab": 2,
        "waypoints": [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(1, 2, 1, 0), (5, 0, 0, 1), (7, 2, 0, 0)],
        "3*": 18, "max": 28
    },
    ("CoralReef", 7): {
        "name": "Seahorse Garden", "diff": "Medium", "cr": 2, "ab": 2,
        "waypoints": [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 2, 1, 1), (5, 2, 0, 0), (6, 1, 1, 2)],
        "3*": 20, "max": 32
    },
    ("CoralReef", 8): {
        "name": "Shell Island", "diff": "Medium", "cr": 2, "ab": 2,
        "waypoints": [(0, 3), (1, 3), (1, 2), (2, 2), (3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (7, 2), (7, 1), (8, 1)],
        "decoys": [(1, 1, 1, 0), (4, 2, 0, 0), (7, 3, 1, 1)],
        "3*": 22, "max": 32
    },
    ("CoralReef", 9): {
        "name": "Atoll Labyrinth", "diff": "Hard", "cr": 2, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (5, 1), (6, 1), (7, 1), (7, 2), (8, 2)],
        "decoys": [(1, 3, 1, 3), (3, 2, 0, 0), (5, 3, 0, 1), (7, 0, 0, 1)],
        "3*": 24, "max": 36
    },
    ("CoralReef", 10): {
        "name": "Whale Pass", "diff": "Hard", "cr": 3, "ab": 2,
        "waypoints": [(0, 4), (1, 4), (2, 4), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 2, 1, 0), (5, 2, 0, 1), (6, 0, 0, 1)],
        "3*": 26, "max": 38
    },
    ("CoralReef", 11): {
        "name": "Triton's Reef", "diff": "Hard", "cr": 3, "ab": 2,
        "waypoints": [(0, 0), (0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(1, 2, 1, 2), (3, 3, 1, 1), (5, 2, 0, 1), (7, 3, 0, 0)],
        "3*": 28, "max": 40
    },
    ("CoralReef", 12): {
        "name": "The Great Barrier", "diff": "Hard", "cr": 0, "ab": 2,
        "waypoints": [(0, 2), (1, 2), (1, 1), (2, 1), (3, 1), (3, 2), (3, 3), (4, 3), (5, 3), (5, 2), (5, 1), (6, 1), (7, 1), (7, 2), (8, 2)],
        "decoys": [(1, 3, 1, 1), (3, 0, 0, 1), (5, 4, 1, 0), (7, 3, 1, 3)],
        "3*": 32, "max": 44
    },

    # ── World 1: Deep Ocean ──────────────────────────────────────────────────
    ("DeepOcean", 1): {
        "name": "Abyssal Conduit", "diff": "Easy", "cr": 0, "ab": 2,
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 2, 1, 0), (4, 3, 0, 0), (6, 3, 1, 1)],
        "3*": 12, "max": 24
    },
    ("DeepOcean", 2): {
        "name": "Hydrostatic Branch", "diff": "Easy", "cr": 1, "ab": 2,
        "waypoints": [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
        "decoys": [(1, 1, 0, 1), (4, 2, 1, 0), (6, 2, 0, 1)],
        "3*": 14, "max": 26
    },
    ("DeepOcean", 3): {
        "name": "Bioluminescent Flow", "diff": "Easy", "cr": 1, "ab": 2,
        "waypoints": [(0, 4), (1, 4), (2, 4), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (6, 1), (6, 0), (7, 0), (8, 0)],
        "decoys": [(2, 2, 1, 1), (4, 4, 0, 0), (6, 3, 1, 0)],
        "3*": 14, "max": 26
    },
    ("DeepOcean", 4): {
        "name": "Electric Trench", "diff": "Easy", "cr": 1, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 4), (8, 4)],
        "decoys": [(1, 2, 0, 1), (3, 3, 1, 2), (6, 2, 0, 0)],
        "3*": 16, "max": 28
    },
    ("DeepOcean", 5): {
        "name": "Pressure Manifold", "diff": "Medium", "cr": 2, "ab": 2,
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (3, 2), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 0), (7, 0), (8, 0)],
        "decoys": [(1, 2, 0, 0), (4, 2, 0, 1), (5, 2, 1, 0)],
        "3*": 18, "max": 30
    },
    ("DeepOcean", 6): {
        "name": "Obsidian Barrier", "diff": "Medium", "cr": 2, "ab": 2,
        "waypoints": [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (6, 4), (7, 4), (8, 4)],
        "decoys": [(2, 1, 1, 2), (4, 1, 0, 0), (5, 3, 1, 1)],
        "3*": 20, "max": 32
    },
    ("DeepOcean", 7): {
        "name": "Submarine Bypass", "diff": "Medium", "cr": 2, "ab": 2,
        "waypoints": [(0, 4), (1, 4), (2, 4), (3, 4), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(1, 3, 0, 1), (4, 4, 0, 0), (6, 4, 1, 0)],
        "3*": 22, "max": 34
    },
    ("DeepOcean", 8): {
        "name": "Hydrostatic Rift", "diff": "Medium", "cr": 3, "ab": 2,
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 3), (6, 4), (7, 4), (8, 4)],
        "decoys": [(2, 3, 1, 1), (4, 2, 0, 0), (7, 3, 0, 1)],
        "3*": 22, "max": 34
    },
    ("DeepOcean", 9): {
        "name": "Midnight Trench", "diff": "Hard", "cr": 3, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 1), (6, 1), (7, 1), (7, 0), (8, 0)],
        "decoys": [(1, 2, 1, 2), (3, 0, 0, 1), (6, 2, 1, 0)],
        "3*": 24, "max": 36
    },
    ("DeepOcean", 10): {
        "name": "Twisting Abyss", "diff": "Hard", "cr": 3, "ab": 2,
        "waypoints": [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(1, 2, 0, 0), (3, 2, 1, 1), (5, 2, 1, 2), (7, 2, 0, 0)],
        "3*": 26, "max": 38
    },
    ("DeepOcean", 11): {
        "name": "Seismic Fracture", "diff": "Hard", "cr": 3, "ab": 2,
        "waypoints": [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (7, 2), (8, 2)],
        "decoys": [(2, 2, 0, 1), (4, 3, 1, 0), (6, 1, 1, 1)],
        "3*": 28, "max": 40
    },
    ("DeepOcean", 12): {
        "name": "The Abyssal Trench", "diff": "Hard", "cr": 0, "ab": 2,
        "waypoints": [(0, 4), (1, 4), (2, 4), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (5, 1), (6, 1), (6, 0), (7, 0), (8, 0)],
        "decoys": [(1, 3, 1, 0), (3, 4, 0, 0), (5, 3, 0, 1), (7, 1, 1, 2)],
        "3*": 30, "max": 44
    },

    # ── World 2: Lost City (L03 rework & L01 3* fix) ──────────────────────────
    ("LostCity", 3): {
        "name": "Sunken Plaza", "diff": "Medium", "cr": 1, "ab": 2,
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
        "decoys": [(2, 2, 1, 0), (4, 1, 0, 0), (6, 2, 1, 1)],
        "3*": 20, "max": 30
    }
}

print(f"Total levels configured to update: {len(LEVELS_CONFIG)}")

def parse_asset_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    return content

def update_yaml_field(content, field_name, new_val):
    pattern = rf'({field_name}:\s*).*'
    return re.sub(pattern, rf'\g<1>{new_val}', content)

def update_yaml_vector2(content, field_name, x, y):
    pattern = rf'({field_name}:\s*\{{x:\s*)[-\d]+(,\s*y:\s*)[-\d]+(\}})'
    return re.sub(pattern, rf'\g<1>{x}\g<2>{y}\g<3>', content)

def update_yaml_int_list(content, field_name, int_list):
    # Find field_name:\n  - ... up to next top-level field (line without leading indentation or field)
    # Match from field_name: to either next field or end
    pattern = rf'({field_name}:\n)((\s*-\s*[-\d]+\n)+)'
    formatted = "".join(f"  - {val}\n" for val in int_list)
    if re.search(pattern, content):
        return re.sub(pattern, rf'\g<1>{formatted}', content)
    else:
        # If empty list (e.g. initialRotations: [])
        empty_pattern = rf'({field_name}:\s*\[\]\n)'
        if re.search(empty_pattern, content):
            return re.sub(empty_pattern, f"{field_name}:\n{formatted}", content)
        raise ValueError(f"Could not find list {field_name} in content")

# Test validation
all_layouts = {}
for (world, lvl_num), cfg in LEVELS_CONFIG.items():
    pts, irots, srots = build_route(cfg["waypoints"], decoys=cfg["decoys"])
    src = cfg["waypoints"][0]
    snk = cfg["waypoints"][-1]
    
    # Check solution
    sol_ok, path = solve_bfs(9, 5, pts, srots, src, snk)
    init_ok, _ = solve_bfs(9, 5, pts, irots, src, snk)
    min_m = calc_min_moves(pts, irots, srots, set(cfg["waypoints"]))
    
    if not sol_ok:
        raise ValueError(f"FAILED SOLVABILITY: {world} L{lvl_num}")
    if init_ok:
        raise ValueError(f"INITIAL IS ALREADY SOLVED: {world} L{lvl_num}")
    if min_m > cfg["3*"]:
        print(f"Adjusting 3* for {world} L{lvl_num}: min={min_m} was 3*={cfg['3*']}")
        cfg["3*"] = min_m + 2
        cfg["max"] = max(cfg["max"], cfg["3*"] + 10)
        
    layout_key = (tuple(pts), tuple(srots))
    if layout_key in all_layouts:
        prev = all_layouts[layout_key]
        raise ValueError(f"DUPLICATE LAYOUT DETECTED: {world} L{lvl_num} matches {prev}")
    all_layouts[layout_key] = f"{world} L{lvl_num}"
    
    cfg["pts"] = pts
    cfg["irots"] = irots
    cfg["srots"] = srots
    cfg["src"] = src
    cfg["snk"] = snk
    cfg["min_m"] = min_m

print("All configured levels successfully passed mathematical verification!")
