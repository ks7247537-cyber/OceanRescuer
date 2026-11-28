# Extreme Difficulty Specification - Coral Reef (World 0)
# All levels designed with multi-decision branching, no trivial direct paths, and tight move margins.

EXTREME_CORAL_REEF = [
    # L01: Sunken Shallows (Easy - 2-Tier Ladder Network) - Source (0,2), Sink (8,2)
    # No straight row 2! Flow must fork at (1,2) into Upper Arch and Lower Canal.
    # Lower canal hits closed trap at (5,1), forcing Upper Arch (1,3)->(2,3)->(3,3)->(4,3)->(5,3)->(6,3)->(7,3)->(7,2)->(8,2).
    {
        'levelNumber': 1, 'levelName': 'Sunken Shallows', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (7, 2), (8, 2)],
            [(1, 2), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (6, 2), (7, 2)]
        ],
        'valves': [], 'gates': []
    },
    # L02: Clownfish Cove (Easy - Sinuous S-Maze) - Source (0,1), Sink (8,1)
    # Weaves between rows 1, 2, and 3. Competing upper bypass dead-ends.
    {
        'levelNumber': 2, 'levelName': 'Clownfish Cove', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 1),
        'paths': [
            [(0, 1), (1, 1), (1, 2), (2, 2), (3, 2), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (7, 1), (8, 1)],
            [(1, 2), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2)],
            [(3, 2), (4, 2), (5, 2)],
            [(2, 2), (2, 1), (3, 1)]
        ],
        'valves': [], 'gates': []
    },
    # L03: Turtle Shoals (Easy - Valve Route Dilemma) - Source (0,1), Sink (8,3)
    # Valve at (4,2). Direct upper route bypasses valve (missing requirement).
    {
        'levelNumber': 3, 'levelName': 'Turtle Shoals', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3)],
            [(3, 1), (4, 1), (5, 1), (5, 2)],
            [(2, 2), (3, 2), (4, 2)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': []
    },
    # L04: Anemone Path (Moderate - Directional Valve Flow) - Source (0,2), Sink (8,2)
    # Directional Valve at (4,2) allows flow ONLY Right (1). Decoy tries to enter from Down.
    {
        'levelNumber': 4, 'levelName': 'Anemone Path', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(1, 2), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (4, 2)],
            [(4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': []
    },
    # L05: Coral Lagoon (Moderate - Breakable Rock & Valve Dual Chamber) - Source (0,2), Sink (8,2)
    # Breakable Rock at (4,2). Valve at (4,3). Must route through (4,3) to fill lagoon.
    {
        'levelNumber': 5, 'levelName': 'Coral Lagoon', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [{'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L06: Reef Crossing (Moderate - Cross-Intersection Labyrinth) - Source (0,1), Sink (8,2)
    # Cross at (3,2) and (5,2). Valve at (2,1). Breakable Rock at (4,2).
    {
        'levelNumber': 6, 'levelName': 'Reef Crossing', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 1), (4, 1), (5, 1), (5, 2)],
            [(2, 2), (3, 2), (4, 2)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [{'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L07: Seahorse Garden (Hard - Dual Inked Hazards & 2 Valves) - Source (0,2), Sink (8,1)
    # 2 Valves at (3,3) and (5,1). 2 Inked Hazards at (3,2) and (5,2).
    {
        'levelNumber': 7, 'levelName': 'Seahorse Garden', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 1),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 2), (3, 2), (4, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (3, 2), 'gateType': 'InkedHazard', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (5, 2), 'gateType': 'InkedHazard', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L08: Shell Island (Hard - Tri-Branch Atoll) - Source (0,2), Sink (8,2)
    # North atoll valve at (4,3), South atoll valve at (4,1). Center rock at (4,2).
    {
        'levelNumber': 8, 'levelName': 'Shell Island', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [
            {'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (4, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L09: Atoll Labyrinth (Hard - Electric Gate Multi-Branch) - Source (0,1), Sink (8,2)
    # Electric Gate at (4,2). Valve 1 at (2,3), Valve 2 at (5,1).
    {
        'levelNumber': 9, 'levelName': 'Atoll Labyrinth', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [
            {'gridPos': (2, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [{'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L10: Whale Pass (Very Hard - Deep Channel Dual Hazard) - Source (0,1), Sink (8,2)
    # 2 Valves, Breakable Rock at (4,2), Electric Gate at (6,3).
    {
        'levelNumber': 10, 'levelName': 'Whale Pass', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (7, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L11: Triton's Reef (Very Hard - Triple-Junction Matrix) - Source (0,1), Sink (8,3)
    # 3 decision junctions, 2 valves, 2 gates, 4 cross rungs.
    {
        'levelNumber': 11, 'levelName': "Triton's Reef", 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L12: The Great Barrier (Coral Climax - Master Matrix Circuit) - Source (0,3), Sink (8,1)
    # 28 interconnected pipes spanning rows 0, 1, 2, 3, 4!
    # True multi-stage routing: Source (0,3)->Row 1 Valve 1 at (3,1)->Row 3 Valve 2 at (5,3)->Sink (8,1).
    {
        'levelNumber': 12, 'levelName': 'The Great Barrier', 'difficulty': 'Very Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(1, 3), (1, 2), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)],
            [(5, 3), (5, 2), (5, 1)],
            [(2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1)]
        ],
        'valves': [
            {'gridPos': (5, 3), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1},
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 1), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    }
]
