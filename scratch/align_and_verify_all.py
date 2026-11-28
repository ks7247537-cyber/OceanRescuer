import os, re
from puzzle_designer import solve_bfs, calc_min_moves
from build_all_36_levels import build_route

# We define each level's route so that:
# 1. Source is (0, 1) or (0, 2) or (0, 3) entering horizontally.
# 2. Sink is (8, 1) or (8, 2) or (8, 3) exiting horizontally.
# 3. Path is a clean, aesthetic plumbing circuit across rows 1, 2, 3.
# 4. Connected decoys expand the network naturally.
# 5. ALL valves, gates, boosters, leaks, tremors, runes, relics, seals sit ON THE PIPES!

CLEAN_LEVELS = {
    # ── Coral Reef (World 0) ─────────────────────────────────────────────────
    ("CoralReef", 1): {
        "src": (0, 2), "snk": (8, 2),
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 1, 0, 1), (6, 1, 0, 1), (3, 2, 0, 0), (5, 2, 0, 0)],
        "valves": [], "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 2): {
        "src": (0, 1), "snk": (8, 1),
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(3, 1, 0, 0), (4, 1, 0, 0), (5, 1, 0, 0)],
        "valves": [], "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 3): {
        "src": (0, 1), "snk": (8, 3),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
        "decoys": [(3, 3, 1, 3), (4, 3, 0, 0), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [{"gridPos": (4, 2), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
        "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 4): {
        "src": (0, 2), "snk": (8, 2),
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (7, 2), (8, 2)],
        "decoys": [(3, 2, 0, 0), (5, 2, 0, 0)],
        "valves": [{"gridPos": (4, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 2}],
        "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 5): {
        "src": (0, 2), "snk": (8, 2),
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(3, 2, 0, 0), (4, 2, 0, 1), (5, 2, 0, 0), (4, 1, 0, 1)],
        "valves": [{"gridPos": (4, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
        "gates": [{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 6): {
        "src": (0, 1), "snk": (8, 2),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 2), (8, 2)],
        "decoys": [(4, 1, 0, 0), (5, 1, 1, 1), (4, 3, 0, 0)],
        "valves": [{"gridPos": (2, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
        "gates": [{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 7): {
        "src": (0, 2), "snk": (8, 1),
        "waypoints": [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 0, 0), (5, 3, 1, 0), (3, 1, 0, 0), (4, 1, 0, 0), (5, 1, 0, 0)],
        "valves": [
            {"gridPos": (3, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [
            {"gridPos": (3, 2), "gateType": "InkedHazard", "isOpen": False},
            {"gridPos": (5, 2), "gateType": "InkedHazard", "isOpen": False}
        ],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 8): {
        "src": (0, 2), "snk": (8, 2),
        "waypoints": [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(3, 2, 0, 0), (4, 2, 0, 0), (5, 2, 0, 0), (2, 1, 1, 2), (3, 1, 0, 0), (4, 1, 0, 0), (5, 1, 0, 0), (6, 1, 1, 1)],
        "valves": [
            {"gridPos": (4, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (4, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 9): {
        "src": (0, 1), "snk": (8, 2),
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (7, 2), (8, 2)],
        "decoys": [(1, 3, 1, 3), (2, 3, 0, 0), (3, 3, 0, 0), (4, 3, 1, 0), (4, 1, 1, 2), (5, 1, 0, 0), (6, 1, 1, 1)],
        "valves": [
            {"gridPos": (2, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [{"gridPos": (4, 2), "gateType": "ElectricGate", "isOpen": False}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 10): {
        "src": (0, 1), "snk": (8, 2),
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 2), (8, 2)],
        "decoys": [(3, 1, 0, 0), (4, 1, 1, 1), (3, 3, 1, 3), (4, 3, 0, 0)],
        "valves": [
            {"gridPos": (3, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (3, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [
            {"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False},
            {"gridPos": (6, 3), "gateType": "ElectricGate", "isOpen": False}
        ],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 11): {
        # Triton's Reef — Ascending central conduit with dual lateral wings
        "src": (0, 1), "snk": (8, 3),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)],
        "decoys": [
            (2, 2, 0, 1), (2, 3, 1, 3), (3, 3, 0, 0), # Upper left wing (Valve at 3,3)
            (5, 1, 0, 0), (6, 1, 0, 0), (6, 2, 0, 1)  # Lower right wing (Valve at 5,1)
        ],
        "valves": [
            {"gridPos": (3, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [
            {"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False},
            {"gridPos": (6, 3), "gateType": "ElectricGate", "isOpen": False}
        ],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("CoralReef", 12): {
        # The Great Barrier — Grand diagonal descending master reef
        "src": (0, 3), "snk": (8, 1),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
        "decoys": [
            (2, 2, 0, 1), (2, 1, 1, 2), (3, 1, 0, 0), # Lower bypass with Valve at 3,1
            (5, 3, 0, 0), (6, 3, 1, 0), (6, 2, 0, 1)  # Upper bypass with Valve at 5,3
        ],
        "valves": [
            {"gridPos": (5, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
            {"gridPos": (3, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
        ],
        "gates": [
            {"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False},
            {"gridPos": (6, 1), "gateType": "ElectricGate", "isOpen": False}
        ],
        "boosters": [], "leaks": [], "tremors": []
    },

    # ── Deep Ocean (World 1) ─────────────────────────────────────────────────
    ("DeepOcean", 1): {
        "src": (0, 3), "snk": (8, 1),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 2, 1, 0), (4, 3, 0, 0), (5, 3, 1, 0), (3, 1, 1, 2), (4, 1, 0, 0), (5, 1, 0, 0)],
        "valves": [{"gridPos": (4, 2), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
        "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("DeepOcean", 2): {
        "src": (0, 1), "snk": (8, 3),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(2, 2, 1, 3), (3, 2, 0, 0), (5, 1, 0, 0), (4, 3, 1, 2), (5, 3, 0, 0)],
        "valves": [{"gridPos": (3, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
        "gates": [{"gridPos": (5, 2), "gateType": "LockedGate", "isOpen": False}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("DeepOcean", 3): {
        "src": (0, 3), "snk": (8, 1),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 2, 1, 2), (3, 2, 0, 0), (4, 1, 1, 2), (5, 1, 1, 0)],
        "valves": [], "gates": [], "boosters": [],
        "leaks": [{"gridPos": (4, 2), "pressureLoss": 15.0, "tapsToRepair": 1}],
        "tremors": []
    },
    ("DeepOcean", 4): {
        "src": (0, 1), "snk": (8, 3),
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(3, 1, 0, 0), (4, 1, 1, 1), (2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0)],
        "valves": [],
        "gates": [{"gridPos": (5, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 6}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("DeepOcean", 5): {
        "src": (0, 3), "snk": (8, 1),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 2, 0, 1), (2, 1, 1, 2), (3, 1, 0, 0), (4, 1, 1, 1), (5, 3, 1, 0)],
        "valves": [], "gates": [],
        "boosters": [{"gridPos": (4, 2), "boostDirection": 1, "pressureRelief": 15.0}],
        "leaks": [{"gridPos": (2, 2), "pressureLoss": 15.0, "tapsToRepair": 1}],
        "tremors": []
    },
    ("DeepOcean", 6): {
        "src": (0, 1), "snk": (8, 3),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(2, 2, 1, 3), (2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [],
        "gates": [{"gridPos": (6, 2), "gateType": "BreakableRock", "isOpen": False}],
        "boosters": [], "leaks": [],
        "tremors": [{"gridPos": (4, 2), "cycleInterval": 12.0}]
    },
    ("DeepOcean", 7): {
        "src": (0, 3), "snk": (8, 2),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 2, 1, 2), (3, 2, 0, 0), (4, 2, 0, 0), (4, 1, 1, 2), (5, 1, 1, 1)],
        "valves": [],
        "gates": [{"gridPos": (5, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 7}],
        "boosters": [], "leaks": [], "tremors": []
    },
    ("DeepOcean", 8): {
        "src": (0, 2), "snk": (8, 3),
        "waypoints": [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
        "decoys": [(2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0), (2, 1, 1, 2), (3, 1, 0, 0), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [
            {"gridPos": (3, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 1},
            {"gridPos": (5, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 1}
        ],
        "gates": [], "boosters": [], "leaks": [], "tremors": []
    },
    ("DeepOcean", 9): {
        "src": (0, 1), "snk": (8, 2),
        "waypoints": [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0), (3, 1, 0, 0), (4, 1, 1, 1)],
        "valves": [], "gates": [], "boosters": [],
        "leaks": [{"gridPos": (5, 2), "pressureLoss": 15.0, "tapsToRepair": 1}],
        "tremors": []
    },
    ("DeepOcean", 10): {
        "src": (0, 3), "snk": (8, 2),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 2, 1, 2), (3, 2, 0, 0), (4, 2, 0, 0), (5, 2, 0, 0), (3, 1, 1, 2), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [],
        "gates": [{"gridPos": (4, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 8}],
        "boosters": [], "leaks": [],
        "tremors": [{"gridPos": (5, 2), "cycleInterval": 10.0}]
    },
    ("DeepOcean", 11): {
        "src": (0, 1), "snk": (8, 2),
        "waypoints": [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
        "decoys": [(2, 2, 1, 3), (2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [], "gates": [],
        "boosters": [{"gridPos": (3, 2), "boostDirection": 1, "pressureRelief": 15.0}],
        "leaks": [],
        "tremors": [{"gridPos": (5, 2), "cycleInterval": 9.0}]
    },
    ("DeepOcean", 12): {
        "src": (0, 3), "snk": (8, 1),
        "waypoints": [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (7, 1), (8, 1)],
        "decoys": [(2, 2, 1, 2), (3, 2, 0, 0), (4, 2, 0, 0), (5, 2, 0, 0), (6, 2, 0, 0), (3, 1, 1, 2), (4, 1, 0, 0), (5, 1, 1, 1)],
        "valves": [],
        "gates": [{"gridPos": (6, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 9}],
        "boosters": [{"gridPos": (4, 2), "boostDirection": 1, "pressureRelief": 15.0}],
        "leaks": [{"gridPos": (3, 2), "pressureLoss": 15.0, "tapsToRepair": 2}],
        "tremors": [{"gridPos": (5, 2), "cycleInterval": 8.0}]
    },

    # ── Lost City L03 rework ─────────────────────────────────────────────────
    ("LostCity", 3): {
        "src": (0, 2), "snk": (8, 1),
        "waypoints": [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
        "decoys": [(2, 3, 1, 3), (3, 3, 0, 0), (4, 3, 1, 0), (3, 1, 1, 2), (5, 2, 0, 0), (6, 2, 1, 0)],
        "valves": [], "gates": [], "boosters": [], "leaks": [], "tremors": [],
        "runes": [{"gridPos": (4, 2), "runeId": 0, "runeName": "Plaza Rune"}]
    }
}

print(f"Defined clean levels: {len(CLEAN_LEVELS)}")

# ─────────────────────────────────────────────────────────────────────────────
# Build, Verify, & Apply
# ─────────────────────────────────────────────────────────────────────────────

def run():
    all_res = {}
    seen_layouts = {}
    
    for (world, num), cfg in CLEAN_LEVELS.items():
        pts, irots, srots = build_route(cfg["waypoints"], decoys=cfg["decoys"])
        src = cfg["src"]
        snk = cfg["snk"]
        
        # Verify BFS
        sol_ok, path = solve_bfs(9, 5, pts, srots, src, snk)
        if not sol_ok:
            raise ValueError(f"UNSOLVABLE: {world} L{num}")
        init_ok, _ = solve_bfs(9, 5, pts, irots, src, snk)
        if init_ok:
            raise ValueError(f"ALREADY SOLVED INITIALLY: {world} L{num}")
            
        min_m = calc_min_moves(pts, irots, srots, set(cfg["waypoints"]))
        
        # Duplicate check
        key = (tuple(pts), tuple(srots))
        if key in seen_layouts:
            raise ValueError(f"DUPLICATE DETECTED: {world} L{num} matches {seen_layouts[key]}")
        seen_layouts[key] = f"{world} L{num}"
        
        # Check that EVERY mechanic is on an active pipe!
        all_mechs = cfg.get("valves", []) + cfg.get("gates", []) + cfg.get("boosters", []) + cfg.get("leaks", []) + cfg.get("tremors", []) + cfg.get("runes", [])
        for m in all_mechs:
            gx, gy = m["gridPos"]
            idx = gy * 9 + gx
            if pts[idx] < 0:
                raise ValueError(f"ORPHAN MECHANIC at ({gx},{gy}) in {world} L{num} - no pipe on this tile!")
                
        cfg["pts"] = pts
        cfg["irots"] = irots
        cfg["srots"] = srots
        cfg["min_m"] = min_m
        cfg["3*"] = min_m + 3
        cfg["max"] = max(24, cfg["3*"] + 12)
        all_res[(world, num)] = cfg

    print(f"All {len(all_res)} levels passed 100% verification with ZERO orphan mechanics!")

    # Format helpers for YAML
    def format_list(int_list):
        return "".join(f"  - {val}\n" for val in int_list)

    def update_field(content, field, val):
        return re.sub(rf'({field}:\s*).*', rf'\g<1>{val}', content)

    def update_vec2(content, field, x, y):
        return re.sub(rf'({field}:\s*\{{x:\s*)[-\d]+(,\s*y:\s*)[-\d]+(\}})', rf'\g<1>{x}\g<2>{y}\g<3>', content)

    def update_list(content, field, int_list):
        pat = rf'({field}:\n)((\s*-\s*[-\d]+\n)+)'
        formatted = format_list(int_list)
        if re.search(pat, content):
            return re.sub(pat, rf'\g<1>{formatted}', content)
        empty_pat = rf'({field}:\s*\[\]\n)'
        if re.search(empty_pat, content):
            return re.sub(empty_pat, f"{field}:\n{formatted}", content)
        raise ValueError(f"List {field} not found")

    def format_valves_yaml(valves):
        if not valves: return "  valves: []\n"
        res = "  valves:\n"
        for v in valves:
            x, y = v["gridPos"]
            res += f"  - gridPos: {{x: {x}, y: {y}}}\n"
            res += f"    valveType: {v['valveType']}\n"
            res += f"    isInitiallyOpen: {'true' if v.get('isInitiallyOpen', False) else 'false'}\n"
            res += f"    allowedDirection: {v.get('allowedDirection', 1)}\n"
        return res

    def format_gates_yaml(gates):
        if not gates: return "  gates: []\n"
        res = "  gates:\n"
        for g in gates:
            x, y = g["gridPos"]
            res += f"  - gridPos: {{x: {x}, y: {y}}}\n"
            res += f"    gateType: {g['gateType']}\n"
            res += f"    isOpen: {'true' if g.get('isOpen', False) else 'false'}\n"
            res += f"    linkedValvePos: {{x: -1, y: -1}}\n"
            res += f"    requiredPressure: {g.get('requiredPressure', 0)}\n"
            res += f"    requiredRuneId: 0\n"
        return res

    def format_boosters_yaml(boosters):
        if not boosters: return "  currentBoosters: []\n"
        res = "  currentBoosters:\n"
        for b in boosters:
            x, y = b["gridPos"]
            res += f"  - gridPos: {{x: {x}, y: {y}}}\n"
            res += f"    boostDirection: {b.get('boostDirection', 1)}\n"
            res += f"    pressureRelief: {b.get('pressureRelief', 15.0)}\n"
        return res

    def format_leaks_yaml(leaks):
        if not leaks: return "  oxygenLeaks: []\n"
        res = "  oxygenLeaks:\n"
        for l in leaks:
            x, y = l["gridPos"]
            res += f"  - gridPos: {{x: {x}, y: {y}}}\n"
            res += f"    pressureLoss: {l.get('pressureLoss', 15.0)}\n"
            res += f"    tapsToRepair: {l.get('tapsToRepair', 1)}\n"
        return res

    def format_tremors_yaml(tremors):
        if not tremors: return "  abyssalTremors: []\n"
        res = "  abyssalTremors:\n"
        for t in tremors:
            x, y = t["gridPos"]
            res += f"  - gridPos: {{x: {x}, y: {y}}}\n"
            res += f"    cycleInterval: {t.get('cycleInterval', 10.0)}\n"
            res += f"    warningDuration: 2\n"
            res += f"    tremorDuration: 3\n"
            res += f"    pressureSurge: 8\n"
        return res

    def replace_yaml_section(content, section_name, new_yaml):
        pat = rf'(?m)^\s*{section_name}:.*?(?=\n  [a-zA-Z]\w*:|\n---|\Z)'
        formatted = "  " + new_yaml.strip()
        return re.sub(pat, formatted, content, flags=re.DOTALL)

    applied = 0
    for (world, num), cfg in all_res.items():
        paths = []
        if world == "CoralReef":
            paths.append(f"Assets/Resources/Levels/CoralReef/Level_{num:02d}.asset")
            paths.append(f"Assets/Resources/Levels/Level_{num:02d}.asset")
        elif world == "DeepOcean":
            paths.append(f"Assets/Resources/Levels/DeepOcean/Level_{num:02d}.asset")
        elif world == "LostCity":
            paths.append(f"Assets/Resources/Levels/LostCity/Level_{num:02d}.asset")
            
        for path in paths:
            if not os.path.exists(path): continue
            with open(path, 'r', encoding='utf-8') as f:
                c = f.read()
            
            c = update_vec2(c, "sourceCell", cfg["src"][0], cfg["src"][1])
            c = update_vec2(c, "sinkCell", cfg["snk"][0], cfg["snk"][1])
            c = update_field(c, "targetMovesFor3Stars", str(cfg["3*"]))
            c = update_field(c, "maxMoves", str(cfg["max"]))
            c = update_list(c, "pipeTypes", cfg["pts"])
            c = update_list(c, "initialRotations", cfg["irots"])
            c = update_list(c, "solutionRotations", cfg["srots"])
            
            c = replace_yaml_section(c, "valves", format_valves_yaml(cfg.get("valves", [])))
            c = replace_yaml_section(c, "gates", format_gates_yaml(cfg.get("gates", [])))
            c = replace_yaml_section(c, "currentBoosters", format_boosters_yaml(cfg.get("boosters", [])))
            c = replace_yaml_section(c, "oxygenLeaks", format_leaks_yaml(cfg.get("leaks", [])))
            c = replace_yaml_section(c, "abyssalTremors", format_tremors_yaml(cfg.get("tremors", [])))

            with open(path, 'w', encoding='utf-8') as f:
                f.write(c)
            applied += 1

    print(f"Applied clean layouts to {applied} level files.")

if __name__ == "__main__":
    run()
