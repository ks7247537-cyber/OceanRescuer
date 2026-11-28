import os, re
from puzzle_designer import solve_bfs, calc_min_moves

# Direction helper:
# Up=0, Right=1, Down=2, Left=3
# Straight: H=0, V=1
# Elbow: 0=Down/Left, 1=Up/Left, 2=Up/Right, 3=Down/Right
# TJunction: 0=Up/Right/Left, 1=Up/Right/Down, 2=Right/Down/Left, 3=Up/Down/Left
# Cross: 0

def make_level(src, snk, tiles, moves_3star, max_moves, valves=None, gates=None, boosters=None, leaks=None, tremors=None, runes=None, relics=None, seals=None):
    pts = [-1] * 45
    srots = [0] * 45
    for (x, y), (pt, sr) in tiles.items():
        idx = y * 9 + x
        pts[idx] = pt
        srots[idx] = sr
    
    # Ensure src and snk
    pts[src[1] * 9 + src[0]] = 0
    srots[src[1] * 9 + src[0]] = 0 # Horizontal
    pts[snk[1] * 9 + snk[0]] = 0
    srots[snk[1] * 9 + snk[0]] = 0 # Horizontal

    # Scramble initial rotations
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
        "3*": moves_3star, "max": max_moves,
        "valves": valves or [],
        "gates": gates or [],
        "boosters": boosters or [],
        "leaks": leaks or [],
        "tremors": tremors or [],
        "runes": runes or [],
        "relics": relics or [],
        "seals": seals or []
    }

print("master builder template ready.")

# ═════════════════════════════════════════════════════════════════════════════
# WORLD 0: CORAL REEF (Aesthetic Oceanic Aqueducts & Arches)
# ═════════════════════════════════════════════════════════════════════════════

CR = {}

# CR L01: Clean Single Arch
# (0,2)-(1,2)-(2,2)-(2,3)-(3,3)-(4,3)-(5,3)-(6,3)-(6,2)-(7,2)-(8,2)
CR[1] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (1, 2),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (0, 0), (6, 3): (1, 0),
        (6, 2): (1, 1), (7, 2): (0, 0), (8, 2): (0, 0)
    },
    moves_3star=10, max_moves=20
)

# CR L02: Arch through Row 2
# (0,1)-(1,1)-(2,1)-(2,2)-(3,2)-(4,2)-(5,2)-(6,2)-(6,1)-(7,1)-(8,1)
CR[2] = make_level(
    src=(0, 1), snk=(8, 1),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (1, 2),
        (2, 2): (1, 3), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (1, 0),
        (6, 1): (1, 1), (7, 1): (0, 0), (8, 1): (0, 0)
    },
    moves_3star=10, max_moves=22
)

# CR L03: Stepped S-Curve with On/Off Valve at (4,2)
# (0,1)-(1,1)-(2,1)-(3,1)-(3,2)-(4,2)-(5,2)-(5,3)-(6,3)-(7,3)-(8,3)
CR[3] = make_level(
    src=(0, 1), snk=(8, 3),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (0, 0), (3, 1): (1, 2),
        (3, 2): (1, 0), (4, 2): (0, 0), (5, 2): (1, 2),
        (5, 3): (1, 0), (6, 3): (0, 0), (7, 3): (0, 0), (8, 3): (0, 0),
        # Connected decoys
        (3, 3): (1, 3), (4, 3): (0, 0), (4, 1): (0, 0), (5, 1): (1, 1)
    },
    moves_3star=12, max_moves=24,
    valves=[{"gridPos": (4, 2), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}]
)

# CR L04: Wave Pattern with Directional Valve at (4,2)
# (0,2)-(1,2)-(2,2)-(2,3)-(3,3)-(4,3)-(4,2)-(4,1)-(5,1)-(6,1)-(6,2)-(7,2)-(8,2)
CR[4] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (1, 2),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 2): (0, 1), # Vertical Straight
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 0),
        (6, 2): (1, 1), (7, 2): (0, 0), (8, 2): (0, 0),
        # Connected decoys
        (3, 2): (0, 0), (5, 2): (0, 0)
    },
    moves_3star=14, max_moves=26,
    valves=[{"gridPos": (4, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 2}]
)

# CR L05: Coral Lagoon with Breakable Rock at (4,2) and Valve at (4,3)
CR[5] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (1, 2),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (0, 0), (6, 3): (1, 0),
        (4, 2): (0, 1), # Vertical rock channel
        (6, 2): (1, 1), (7, 2): (0, 0), (8, 2): (0, 0),
        # Lower connected bypass
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (1, 0), (5, 1): (0, 0), (6, 1): (1, 1),
        (2, 2): (2, 1), (6, 2): (2, 3) # T-junctions connecting bypass
    },
    moves_3star=16, max_moves=28,
    valves=[{"gridPos": (4, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
    gates=[{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}]
)

# CR L06: Reef Crossing with Breakable Rock at (4,2) and Valve at (4,1)
CR[6] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (0, 0), (3, 2): (0, 0), (4, 2): (0, 0),
        (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        # Upper arch
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (0, 0), (6, 3): (1, 0),
        # Lower arch with valve
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (0, 0), (5, 1): (0, 0), (6, 1): (1, 1),
        (2, 2): (3, 0), (6, 2): (3, 0) # Cross connectors
    },
    moves_3star=18, max_moves=28,
    valves=[{"gridPos": (4, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
    gates=[{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}]
)

# CR L07: Seahorse Garden (Octopus Inked Hazard at 3,2 and 5,2, Valves at 3,3 and 5,1)
CR[7] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0),
        (5, 2): (0, 0), (6, 2): (3, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1),
        (2, 1): (1, 2), (3, 1): (1, 0), (5, 3): (1, 3), (6, 3): (1, 0)
    },
    moves_3star=20, max_moves=32,
    valves=[
        {"gridPos": (3, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[
        {"gridPos": (3, 2), "gateType": "InkedHazard", "isOpen": False},
        {"gridPos": (5, 2), "gateType": "InkedHazard", "isOpen": False}
    ]
)

# CR L08: Shell Island (Valves at 4,3 and 4,1, Gate at 4,2)
CR[8] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (0, 0),
        (5, 2): (0, 0), (6, 2): (3, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (0, 0), (6, 3): (1, 0),
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (0, 0), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=22, max_moves=32,
    valves=[
        {"gridPos": (4, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (4, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[{"gridPos": (4, 2), "gateType": "BreakableRock", "isOpen": False}]
)

# CR L09: Atoll Labyrinth (Electric Gate at 3,2, Valves at 2,3 and 6,1)
CR[9] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0),
        (5, 2): (0, 0), (6, 2): (3, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (1, 3): (1, 3), (2, 3): (0, 0), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (0, 0), (7, 1): (1, 1),
        (1, 2): (2, 1), (7, 2): (2, 3)
    },
    moves_3star=24, max_moves=36,
    valves=[
        {"gridPos": (2, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (6, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[{"gridPos": (3, 2), "gateType": "ElectricGate", "isOpen": False}]
)

# CR L10: Whale Pass (Gates at 3,2 and 6,2, Valves at 3,3 and 5,1)
CR[10] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0),
        (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (3, 0), (8, 2): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (0, 0), (7, 1): (1, 1)
    },
    moves_3star=26, max_moves=38,
    valves=[
        {"gridPos": (3, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[
        {"gridPos": (3, 2), "gateType": "BreakableRock", "isOpen": False},
        {"gridPos": (6, 2), "gateType": "ElectricGate", "isOpen": False}
    ]
)

# CR L11: Triton's Reef (FIXED: Valves at 2,3 and 5,1, Gates at 3,2 and 5,2 — ALL ON ACTIVE PIPES!)
CR[11] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        # Central spine
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0),
        (5, 2): (0, 0), (6, 2): (3, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        # Upper aqueduct (contains Valve at 2,3)
        (1, 3): (1, 3), (2, 3): (0, 0), (3, 3): (0, 0), (4, 3): (1, 0),
        # Lower aqueduct (contains Valve at 5,1)
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (0, 0), (7, 1): (1, 1),
        (1, 2): (2, 1), (7, 2): (2, 3)
    },
    moves_3star=28, max_moves=40,
    valves=[
        {"gridPos": (2, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (5, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[
        {"gridPos": (3, 2), "gateType": "BreakableRock", "isOpen": False},
        {"gridPos": (5, 2), "gateType": "ElectricGate", "isOpen": False}
    ]
)

# CR L12: The Great Barrier (Valves at 2,3 and 4,1, Gates at 3,2 and 6,2 — ALL ON ACTIVE PIPES!)
CR[12] = make_level(
    src=(0, 2), snk=(8, 2),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0),
        (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (3, 0), (8, 2): (0, 0),
        # Upper aqueduct
        (2, 3): (0, 0), (3, 3): (0, 0), (4, 3): (1, 0), (1, 3): (1, 3),
        # Lower aqueduct
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (0, 0), (5, 1): (0, 0), (6, 1): (1, 1),
        (1, 2): (2, 1), (7, 2): (2, 3)
    },
    moves_3star=32, max_moves=44,
    valves=[
        {"gridPos": (2, 3), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1},
        {"gridPos": (4, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}
    ],
    gates=[
        {"gridPos": (3, 2), "gateType": "BreakableRock", "isOpen": False},
        {"gridPos": (6, 2), "gateType": "ElectricGate", "isOpen": False}
    ]
)

print(f"Coral Reef 12 levels cleanly constructed.")

# ═════════════════════════════════════════════════════════════════════════════
# WORLD 1: DEEP OCEAN (High-Pressure Hydraulic Conduits)
# ═════════════════════════════════════════════════════════════════════════════

DO = {}

# DO L01: Descending Conduit
DO[1] = make_level(
    src=(0, 3), snk=(8, 1),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 2),
        (2, 2): (0, 1), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (0, 1),
        (2, 3): (1, 3), (6, 2): (1, 3), (6, 1): (1, 0), (7, 1): (0, 0), (8, 1): (0, 0),
        # Connected bypass
        (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (1, 0),
        (3, 1): (1, 2), (4, 1): (0, 0), (5, 1): (0, 0)
    },
    moves_3star=12, max_moves=24,
    valves=[{"gridPos": (4, 2), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}]
)

# DO L02: Hydrostatic Branch (Valve at 3,1, Gate at 5,2)
DO[2] = make_level(
    src=(0, 1), snk=(8, 3),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (3, 0), (3, 1): (0, 0), (4, 1): (3, 0),
        (2, 2): (1, 3), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (1, 2),
        (6, 3): (1, 0), (7, 3): (0, 0), (8, 3): (0, 0),
        (4, 3): (1, 2), (5, 3): (0, 0)
    },
    moves_3star=14, max_moves=26,
    valves=[{"gridPos": (3, 1), "valveType": "OnOff", "isInitiallyOpen": False, "allowedDirection": 1}],
    gates=[{"gridPos": (5, 2), "gateType": "LockedGate", "isOpen": False}]
)

# DO L03: Bioluminescent Flow (Oxygen Leak at 4,2)
DO[3] = make_level(
    src=(0, 3), snk=(8, 1),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (2, 2): (1, 2), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (1, 3),
        (6, 1): (1, 0), (7, 1): (0, 0), (8, 1): (0, 0),
        (4, 2): (3, 0), (4, 1): (1, 2), (5, 1): (1, 0)
    },
    moves_3star=14, max_moves=26,
    leaks=[{"gridPos": (4, 2), "pressureLoss": 15.0, "tapsToRepair": 1}]
)

# DO L04: Electric Trench (Pressure Gate at 5,2)
DO[4] = make_level(
    src=(0, 1), snk=(8, 3),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (1, 2),
        (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (1, 2),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0), (6, 3): (1, 0), (7, 3): (0, 0), (8, 3): (0, 0),
        (3, 1): (0, 0), (4, 1): (1, 1)
    },
    moves_3star=16, max_moves=28,
    gates=[{"gridPos": (5, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 6}]
)

# DO L05: Pressure Manifold (Booster at 4,2, Leak at 2,2)
DO[5] = make_level(
    src=(0, 3), snk=(8, 1),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (3, 0), (5, 3): (1, 0),
        (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (1, 3),
        (6, 1): (1, 0), (7, 1): (0, 0), (8, 1): (0, 0),
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (1, 1)
    },
    moves_3star=18, max_moves=30,
    boosters=[{"gridPos": (4, 2), "boostDirection": 1, "pressureRelief": 15.0}],
    leaks=[{"gridPos": (2, 2), "pressureLoss": 15.0, "tapsToRepair": 1}]
)

# DO L06: Obsidian Barrier (Tremor at 4,2, Gate at 6,2)
DO[6] = make_level(
    src=(0, 1), snk=(8, 3),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (1, 2),
        (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (1, 2),
        (7, 3): (1, 0), (8, 3): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=20, max_moves=32,
    tremors=[{"gridPos": (4, 2), "cycleInterval": 12.0}],
    gates=[{"gridPos": (6, 2), "gateType": "BreakableRock", "isOpen": False}]
)

# DO L07: Submarine Bypass (Pressure Gate at 5,2)
DO[7] = make_level(
    src=(0, 3), snk=(8, 2),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (0, 0), (5, 3): (1, 0),
        (2, 2): (1, 2), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=22, max_moves=34,
    gates=[{"gridPos": (5, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 7}]
)

# DO L08: Hydrostatic Rift (Directional Valves at 3,2 and 5,2)
DO[8] = make_level(
    src=(0, 2), snk=(8, 3),
    tiles={
        (0, 2): (0, 0), (1, 2): (0, 0), (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (1, 2),
        (6, 3): (1, 0), (7, 3): (0, 0), (8, 3): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (2, 1): (1, 2), (3, 1): (0, 0), (4, 1): (0, 0), (5, 1): (1, 1)
    },
    moves_3star=22, max_moves=34,
    valves=[
        {"gridPos": (3, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 1},
        {"gridPos": (5, 2), "valveType": "Directional", "isInitiallyOpen": True, "allowedDirection": 1}
    ]
)

# DO L09: Midnight Trench (Beacon at 4,2, Leak at 5,2)
DO[9] = make_level(
    src=(0, 1), snk=(8, 2),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (1, 2),
        (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=24, max_moves=36,
    leaks=[{"gridPos": (5, 2), "pressureLoss": 15.0, "tapsToRepair": 1}]
)

# DO L10: Twisting Abyss (Pressure Gate at 4,2, Tremor at 5,2)
DO[10] = make_level(
    src=(0, 3), snk=(8, 2),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (3, 0), (5, 3): (1, 0),
        (2, 2): (1, 2), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=26, max_moves=38,
    gates=[{"gridPos": (4, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 8}],
    tremors=[{"gridPos": (5, 2), "cycleInterval": 10.0}]
)

# DO L11: Seismic Fracture (Booster at 3,2, Tremor at 5,2)
DO[11] = make_level(
    src=(0, 1), snk=(8, 2),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (1, 2),
        (2, 2): (3, 0), (3, 2): (0, 0), (4, 2): (3, 0), (5, 2): (0, 0), (6, 2): (3, 0), (7, 2): (0, 0), (8, 2): (0, 0),
        (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (1, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=28, max_moves=40,
    boosters=[{"gridPos": (3, 2), "boostDirection": 1, "pressureRelief": 15.0}],
    tremors=[{"gridPos": (5, 2), "cycleInterval": 9.0}]
)

# DO L12: The Abyssal Trench (Booster at 4,2, Pressure Gate at 6,2, Leak at 3,2, Tremor at 5,2)
DO[12] = make_level(
    src=(0, 3), snk=(8, 1),
    tiles={
        (0, 3): (0, 0), (1, 3): (0, 0), (2, 3): (1, 3), (3, 3): (0, 0), (4, 3): (3, 0), (5, 3): (1, 0),
        (2, 2): (1, 2), (3, 2): (0, 0), (4, 2): (0, 0), (5, 2): (0, 0), (6, 2): (0, 0), (7, 2): (1, 3),
        (7, 1): (1, 0), (8, 1): (0, 0),
        (4, 1): (1, 2), (5, 1): (0, 0), (6, 1): (1, 1)
    },
    moves_3star=30, max_moves=44,
    boosters=[{"gridPos": (4, 2), "boostDirection": 1, "pressureRelief": 15.0}],
    gates=[{"gridPos": (6, 2), "gateType": "PressureGate", "isOpen": False, "requiredPressure": 9}],
    leaks=[{"gridPos": (3, 2), "pressureLoss": 15.0, "tapsToRepair": 2}],
    tremors=[{"gridPos": (5, 2), "cycleInterval": 8.0}]
)

# ═════════════════════════════════════════════════════════════════════════════
# WORLD 2: LOST CITY (L03 clean aqueduct rework)
# ═════════════════════════════════════════════════════════════════════════════

LC = {}
LC[3] = make_level(
    src=(0, 1), snk=(8, 3),
    tiles={
        (0, 1): (0, 0), (1, 1): (0, 0), (2, 1): (0, 0), (3, 1): (1, 2),
        (3, 2): (1, 0), (4, 2): (0, 0), (5, 2): (1, 2),
        (5, 3): (1, 0), (6, 3): (0, 0), (7, 3): (0, 0), (8, 3): (0, 0),
        # Upper aqueduct
        (3, 3): (1, 3), (4, 3): (0, 0), (4, 1): (0, 0), (5, 1): (1, 1)
    },
    moves_3star=18, max_moves=28,
    runes=[{"gridPos": (4, 2), "runeId": 0, "runeName": "Plaza Rune"}]
)

print(f"Deep Ocean 12 levels + Lost City L03 cleanly constructed.")

# ─────────────────────────────────────────────────────────────────────────────
# Verification & Serializer
# ─────────────────────────────────────────────────────────────────────────────

def verify_and_apply():
    all_levels = {}
    for i in range(1, 13):
        all_levels[("CoralReef", i)] = CR[i]
        all_levels[("DeepOcean", i)] = DO[i]
    all_levels[("LostCity", 3)] = LC[3]

    print("Verifying all levels...")
    seen_layouts = {}
    
    for (world, num), lvl in all_levels.items():
        src = lvl["src"]
        snk = lvl["snk"]
        pts = lvl["pts"]
        srots = lvl["srots"]
        irots = lvl["irots"]
        
        # 1. Solvability
        sol_ok, path = solve_bfs(9, 5, pts, srots, src, snk)
        if not sol_ok:
            raise ValueError(f"UNSOLVABLE: {world} L{num}")
        init_ok, _ = solve_bfs(9, 5, pts, irots, src, snk)
        if init_ok:
            raise ValueError(f"ALREADY SOLVED INITIALLY: {world} L{num}")
            
        min_m = calc_min_moves(pts, irots, srots)
        if min_m > lvl["3*"]:
            lvl["3*"] = min_m + 2
            lvl["max"] = max(lvl["max"], lvl["3*"] + 10)
            print(f"Bumped 3* for {world} L{num}: min={min_m}, 3*={lvl['3*']}, max={lvl['max']}")
            
        # 2. Check for duplicate layout
        key = (tuple(pts), tuple(srots))
        if key in seen_layouts:
            raise ValueError(f"DUPLICATE DETECTED: {world} L{num} matches {seen_layouts[key]}")
        seen_layouts[key] = f"{world} L{num}"
        
        # 3. Check for orphan mechanics
        for mech_name in ["valves", "gates", "boosters", "leaks", "tremors", "runes", "relics", "seals"]:
            for item in lvl[mech_name]:
                gx, gy = item["gridPos"]
                idx = gy * 9 + gx
                if pts[idx] < 0:
                    raise ValueError(f"ORPHAN MECHANIC {mech_name} at ({gx}, {gy}) in {world} L{num} - NO PIPE UNDER IT!")

    print("All 25 redesigned levels PASSED verification! Solvable, non-duplicate, and zero orphan mechanics!")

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
        # Match section from "  section_name:" to next top-level field (starting with two spaces and a word:)
        pat = rf'  {section_name}:.*?(?=\n  \w+:|\n---|\Z)'
        return re.sub(pat, new_yaml.strip(), content, flags=re.DOTALL)

    # Apply to disk
    applied = 0
    for (world, num), lvl in all_levels.items():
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
            
            c = update_vec2(c, "sourceCell", lvl["src"][0], lvl["src"][1])
            c = update_vec2(c, "sinkCell", lvl["snk"][0], lvl["snk"][1])
            c = update_field(c, "targetMovesFor3Stars", str(lvl["3*"]))
            c = update_field(c, "maxMoves", str(lvl["max"]))
            c = update_list(c, "pipeTypes", lvl["pts"])
            c = update_list(c, "initialRotations", lvl["irots"])
            c = update_list(c, "solutionRotations", lvl["srots"])
            
            # Update valves & gates
            c = replace_yaml_section(c, "valves", format_valves_yaml(lvl["valves"]))
            c = replace_yaml_section(c, "gates", format_gates_yaml(lvl["gates"]))
            c = replace_yaml_section(c, "currentBoosters", format_boosters_yaml(lvl["boosters"]))
            c = replace_yaml_section(c, "oxygenLeaks", format_leaks_yaml(lvl["leaks"]))
            c = replace_yaml_section(c, "abyssalTremors", format_tremors_yaml(lvl["tremors"]))

            with open(path, 'w', encoding='utf-8') as f:
                f.write(c)
            applied += 1

    print(f"Successfully applied clean designs to {applied} level files.")

if __name__ == "__main__":
    verify_and_apply()
