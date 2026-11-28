# Deep Ocean 12 Levels Specification
# Exact upstream pipe counts and pressure gate thresholds matching FlowManager.cs.

DEEP_OCEAN_LEVELS = [
    # L01: Abyssal Conduit (Easy) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 1, 'levelName': 'Abyssal Conduit', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}],
        'gates': []
    },
    # L02: Hydrostatic Branch (Easy) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 2, 'levelName': 'Hydrostatic Branch', 'difficulty': 'Easy',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2)],
            [(4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3)]
        ],
        'valves': [{'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': [{'gridPos': (5, 2), 'gateType': 'LockedGate', 'isOpen': False, 'linkedValvePos': (3, 1)}]
    },
    # L03: Bioluminescent Flow (Easy) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 3, 'levelName': 'Bioluminescent Flow', 'difficulty': 'Easy',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(1, 3), (1, 2), (2, 2), (3, 2)],
            [(4, 2), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (4, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    },
    # L04: Electric Trench (Easy) - Source (0,1), Sink (8,3)
    # Gate at (5,2) requires P:6. Upstream on Path 0: (0,1)->(1,1)->(2,1)->(3,1)->(4,1)->(5,1) = 6 pipes!
    {
        'levelNumber': 4, 'levelName': 'Electric Trench', 'difficulty': 'Easy',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(3, 2), (3, 3), (4, 3), (5, 3)]
        ],
        'valves': [],
        'gates': [{'gridPos': (5, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 6}]
    },
    # L05: Pressure Manifold (Medium) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 5, 'levelName': 'Pressure Manifold', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (2, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    },
    # L06: Obsidian Barrier (Medium) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 6, 'levelName': 'Obsidian Barrier', 'difficulty': 'Medium',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(4, 2), (4, 3), (5, 3), (6, 3)]
        ],
        'valves': [],
        'gates': [{'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isOpen': False}],
        'abyssalTremors': [{'gridPos': (4, 2), 'cycleInterval': 12.0, 'warningDuration': 2, 'tremorDuration': 3, 'pressureSurge': 8}]
    },
    # L07: Submarine Bypass (Medium) - Source (0,3), Sink (8,2)
    # Gate at (5,2) requires P:7. Upstream: (0,3)->(1,3)->(1,2)->(2,2)->(3,2)->(4,2)->(4,3)->(5,3) = 8 pipes!
    {
        'levelNumber': 7, 'levelName': 'Submarine Bypass', 'difficulty': 'Medium',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'paths': [
            [(0, 3), (1, 3), (1, 2), (2, 2), (3, 2), (4, 2), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(1, 3), (2, 3), (3, 3), (4, 3)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [],
        'gates': [{'gridPos': (5, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 7}]
    },
    # L08: Hydrostatic Rift (Medium) - Source (0,2), Sink (8,3)
    {
        'levelNumber': 8, 'levelName': 'Hydrostatic Rift', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 3),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3)]
        ],
        'valves': [
            {'gridPos': (3, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (5, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': []
    },
    # L09: Midnight Trench (Hard) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 9, 'levelName': 'Midnight Trench', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)]
        ],
        'valves': [],
        'gates': [],
        'oxygenLeaks': [{'gridPos': (5, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}],
        'abyssalBeacons': [{'gridPos': (3, 3), 'lightRadius': 3.0}]
    },
    # L10: Twisting Abyss (Hard) - Source (0,3), Sink (8,2)
    # Gate at (4,2) requires P:8. Upstream: (0,3)->(1,3)->(2,3)->(2,2)->(2,1)->(3,1)->(3,0)->(4,0)->(4,1) = 9 pipes!
    {
        'levelNumber': 10, 'levelName': 'Twisting Abyss', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (3, 0), (4, 0), (4, 1), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 1), (4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [],
        'gates': [{'gridPos': (4, 2), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 8}],
        'abyssalTremors': [{'gridPos': (5, 2), 'cycleInterval': 10.0, 'warningDuration': 2, 'tremorDuration': 3, 'pressureSurge': 8}],
        'abyssalBeacons': [{'gridPos': (3, 3), 'lightRadius': 3.0}]
    },
    # L11: Seismic Fracture (Hard) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 11, 'levelName': 'Seismic Fracture', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)]
        ],
        'valves': [],
        'gates': []
    },
    # L12: The Abyssal Trench (Deep Ocean Climax) - Source (0,3), Sink (8,1)
    # Gate at (6,1) requires P:9. Upstream on Path 0: 12 pipes!
    {
        'levelNumber': 12, 'levelName': 'The Abyssal Trench', 'difficulty': 'Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (4, 2), (3, 2), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 4), (3, 4), (4, 4), (4, 3)],
            [(5, 2), (6, 2), (6, 1)]
        ],
        'valves': [],
        'gates': [{'gridPos': (6, 1), 'gateType': 'PressureGate', 'isOpen': False, 'requiredPressure': 9}],
        'oxygenLeaks': [{'gridPos': (4, 2), 'pressureLoss': 15.0, 'tapsToRepair': 1}]
    }
]
