# Coral Reef 12 Levels Specification
# Every level has a verified primary path and strategic branching decoy paths.

CORAL_REEF_LEVELS = [
    # L01: Sunken Shallows (Easy) - Source (0,2), Sink (8,2)
    {
        'levelNumber': 1, 'levelName': 'Sunken Shallows', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(4, 2), (4, 1), (3, 1), (2, 1), (2, 2)]
        ],
        'valves': [], 'gates': []
    },
    # L02: Clownfish Cove (Easy) - Source (0,1), Sink (8,1)
    {
        'levelNumber': 2, 'levelName': 'Clownfish Cove', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 1),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(3, 2), (3, 3), (4, 3), (5, 3), (5, 2)]
        ],
        'valves': [], 'gates': []
    },
    # L03: Turtle Shoals (Easy) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 3, 'levelName': 'Turtle Shoals', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(3, 1), (4, 1), (5, 1), (5, 2)],
            [(1, 1), (1, 2), (2, 2), (3, 2)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}],
        'gates': []
    },
    # L04: Anemone Path (Easy) - Source (0,2), Sink (8,2)
    {
        'levelNumber': 4, 'levelName': 'Anemone Path', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)]
        ],
        'valves': [{'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2}],
        'gates': []
    },
    # L05: Coral Lagoon (Medium) - Source (0,2), Sink (8,2)
    {
        'levelNumber': 5, 'levelName': 'Coral Lagoon', 'difficulty': 'Medium',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [{'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L06: Reef Crossing (Medium) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 6, 'levelName': 'Reef Crossing', 'difficulty': 'Medium',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2)],
            [(3, 1), (4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [{'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': True, 'allowedDirection': 1}],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L07: Seahorse Garden (Medium) - Source (0,2), Sink (8,1)
    {
        'levelNumber': 7, 'levelName': 'Seahorse Garden', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 1),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 2), (3, 2), (4, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (3, 2), 'gateType': 'InkedHazard', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (5, 2), 'gateType': 'InkedHazard', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L08: Shell Island (Medium) - Source (0,2), Sink (8,2)
    {
        'levelNumber': 8, 'levelName': 'Shell Island', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)]
        ],
        'valves': [
            {'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [{'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L09: Atoll Labyrinth (Hard) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 9, 'levelName': 'Atoll Labyrinth', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(3, 3), (3, 2), (3, 1)]
        ],
        'valves': [
            {'gridPos': (2, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [{'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}]
    },
    # L10: Whale Pass (Hard) - Source (0,1), Sink (8,2)
    {
        'levelNumber': 10, 'levelName': 'Whale Pass', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (7, 2)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L11: Triton's Reef (Hard) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 11, 'levelName': "Triton's Reef", 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    },
    # L12: The Great Barrier (Coral Climax - Master Circuit) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 12, 'levelName': 'The Great Barrier', 'difficulty': 'Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [
            {'gridPos': (5, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1}
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'BreakableRock', 'isOpen': False, 'linkedValvePos': (-1, -1)},
            {'gridPos': (6, 1), 'gateType': 'ElectricGate', 'isOpen': False, 'linkedValvePos': (-1, -1)}
        ]
    }
]
