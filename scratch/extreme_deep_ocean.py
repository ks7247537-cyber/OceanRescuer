# Extreme Difficulty Specification - Deep Ocean (World 1)
# Multi-branching hydraulic networks, pressure thresholds, leak bypasses, and abyssal hazards.

EXTREME_DEEP_OCEAN = [
    # L01: Abyssal Conduit (Easy) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 1, 'levelName': 'Abyssal Conduit', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1)],
            [(1, 3), (1, 2), (2, 2)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': []
    },
    # L02: Hydrostatic Branch (Easy - Valve & Locked Gate Dependency) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 2, 'levelName': 'Hydrostatic Branch', 'difficulty': 'Easy',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2)],
            [(4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3)],
            [(3, 2), (3, 3), (4, 3), (5, 3)]
        ],
        'valves': [{'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': [{'gridPos': (5, 2), 'gateType': 'LockedGate', 'isOpen': False, 'linkedValvePos': (3, 1)}]
    },
    # L03: Bioluminescent Flow (Easy - Oxygen Leak Hazard Routing) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 3, 'levelName': 'Bioluminescent Flow', 'difficulty': 'Easy',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(1, 3), (1, 2), (2, 2), (3, 2)],
            [(3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(4, 2), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (4, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    },
    # L04: Electric Trench (Moderate - Pressure Gate P:6) - Source (0,1), Sink (8,3)
    # Upstream to (5,2) must be >= 6 pipes. Short cuts have 4 or 5 -> blocked!
    {
        'levelNumber': 4, 'levelName': 'Electric Trench', 'difficulty': 'Moderate',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(3, 2), (3, 3), (4, 3), (5, 3)],
            [(1, 1), (1, 2), (2, 2)]
        ],
        'valves': [],
        'gates': [{'gridPos': (5, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 6}]
    },
    # L05: Pressure Manifold (Moderate - 3-Line Submarine Conduits) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 5, 'levelName': 'Pressure Manifold', 'difficulty': 'Moderate',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (2, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    },
    # L06: Obsidian Barrier (Moderate - Tremor Zone & Obstacle Barrier) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 6, 'levelName': 'Obsidian Barrier', 'difficulty': 'Moderate',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(4, 2), (4, 3), (5, 3), (6, 3)],
            [(3, 1), (3, 2), (3, 3)]
        ],
        'valves': [],
        'gates': [{'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isOpen': False}],
        'abyssalTremors': [{'gridPos': (4, 2), 'cycleInterval': 12.0, 'warningDuration': 2, 'tremorDuration': 3, 'pressureSurge': 8}]
    },
    # L07: Submarine Bypass (Hard - High-Pressure Gate P:7) - Source (0,3), Sink (8,2)
    # Upstream to (5,2) must be >= 7 pipes. True path weaves through row 2 to build head!
    {
        'levelNumber': 7, 'levelName': 'Submarine Bypass', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'paths': [
            [(0, 3), (1, 3), (1, 2), (2, 2), (3, 2), (4, 2), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(1, 3), (2, 3), (3, 3), (4, 3)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (2, 1), (3, 1)]
        ],
        'valves': [],
        'gates': [{'gridPos': (5, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 7}]
    },
    # L08: Hydrostatic Rift (Hard - Dual Directional Flow Constraints) - Source (0,2), Sink (8,3)
    {
        'levelNumber': 8, 'levelName': 'Hydrostatic Rift', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 3),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [
            {'gridPos': (3, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (5, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': []
    },
    # L09: Midnight Trench (Hard - Beacon Corridors & Oxygen Leak) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 9, 'levelName': 'Midnight Trench', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (5, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}],
        'abyssalBeacons': [{'gridPos': (3, 3), 'lightRadius': 3.0}]
    },
    # L10: Twisting Abyss (Very Hard - Extreme Pressure P:8 & Tremor Hazard) - Source (0,3), Sink (8,2)
    # Upstream to (4,2) must be >= 8 pipes! True path routes through row 0 deep pocket.
    {
        'levelNumber': 10, 'levelName': 'Twisting Abyss', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (3, 0), (4, 0), (4, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (3, 2), (4, 2)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [],
        'gates': [{'gridPos': (4, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 8}],
        'abyssalTremors': [{'gridPos': (5, 2), 'cycleInterval': 10.0, 'warningDuration': 2, 'tremorDuration': 3, 'pressureSurge': 8}],
        'abyssalBeacons': [{'gridPos': (3, 3), 'lightRadius': 3.0}]
    },
    # L11: Seismic Fracture (Very Hard - 4-Rung Triple Corridor) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 11, 'levelName': 'Seismic Fracture', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [],
        'gates': []
    },
    # L12: The Abyssal Trench (Deep Ocean Climax - Pressure Master Matrix) - Source (0,3), Sink (8,1)
    # Pressure Gate at (6,1) requires P:9! Oxygen Leak at (4,2).
    # Upstream must weave through 12 pipes without taking the leak shortcut!
    {
        'levelNumber': 12, 'levelName': 'The Abyssal Trench', 'difficulty': 'Very Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (4, 2), (3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 4), (3, 4), (4, 4), (4, 3)],
            [(5, 2), (6, 2), (6, 1)],
            [(1, 3), (1, 4), (2, 4)],
            [(3, 1), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1)]
        ],
        'valves': [],
        'gates': [{'gridPos': (6, 1), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 9}],
        'oxygenLeaks': [{'gridPos': (4, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    }
]
