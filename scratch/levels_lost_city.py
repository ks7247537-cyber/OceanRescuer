# Lost City 12 Levels Specification
# Exact Rune and Door prerequisite flow matching FlowManager.cs multi-pass BFS.

LOST_CITY_LEVELS = [
    # L01: Sunken Promenade (Easy) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 1, 'levelName': 'Sunken Promenade', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [], 'gates': []
    },
    # L02: Rune of the Tides (Easy) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 2, 'levelName': 'Rune of the Tides', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2)],
            [(4, 2), (5, 2), (6, 2), (6, 3)]
        ],
        'valves': [], 'gates': [],
        'ancientRunes': [{'gridPos': (4, 2), 'runeId': 0, 'runeName': 'Rune of the Tides'}]
    },
    # L03: Sanctuary Portal (Easy) - Source (0,2), Sink (8,1)
    {
        'levelNumber': 3, 'levelName': 'Sanctuary Portal', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 1),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1)]
        ],
        'valves': [], 'gates': [],
        'ancientRunes': [{'gridPos': (4, 2), 'runeId': 0, 'runeName': 'Portal Rune'}]
    },
    # L04: Pedestal of the Sun (Medium) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 4, 'levelName': 'Pedestal of the Sun', 'difficulty': 'Medium',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [], 'gates': [],
        'ancientSeals': [{'gridPos': (4, 1), 'linkedDoorPos': (-1, -1), 'sealName': 'Solar Seal'}]
    },
    # L05: Chamber of Relics (Medium) - Source (0,0), Sink (8,4)
    # Path 2 branches to Rune at (4,3), unlocking TempleDoor at (7,2)!
    {
        'levelNumber': 5, 'levelName': 'Chamber of Relics', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'paths': [
            [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
            [(2, 0), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)],
            [(4, 0), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3)]
        ],
        'valves': [],
        'gates': [{'gridPos': (7, 2), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 0}],
        'ancientRunes': [{'gridPos': (4, 3), 'runeId': 0, 'runeName': 'Relic Rune'}],
        'energyRelics': [{'gridPos': (4, 0), 'relicName': 'Sunken Golden Trident', 'bonusMoves': 3}]
    },
    # L06: The Aqueduct Chasm (Medium) - Source (0,3), Sink (8,1)
    # Path 1 branches at (2,3) to Rune at (4,0), unlocking StoneBridge at (4,3)!
    {
        'levelNumber': 6, 'levelName': 'The Aqueduct Chasm', 'difficulty': 'Medium',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (6, 1)],
            [(4, 3), (4, 2), (4, 1), (5, 1), (6, 1)]
        ],
        'valves': [],
        'gates': [{'gridPos': (4, 3), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0}],
        'ancientRunes': [{'gridPos': (4, 0), 'runeId': 0, 'runeName': 'Bridge Key Rune'}]
    },
    # L07: Twin Rune Corridor (Medium) - Source (0,1), Sink (8,3)
    # Dual sequential runes and doors:
    # Path 1 reaches Rune 0 at (2,3) (unlocks Door 0 at (3,1)) and Rune 1 at (6,3) (unlocks Door 1 at (7,1))!
    {
        'levelNumber': 7, 'levelName': 'Twin Rune Corridor', 'difficulty': 'Medium',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 1), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 1}
        ],
        'ancientRunes': [
            {'gridPos': (2, 3), 'runeId': 0, 'runeName': 'First Seal Rune'},
            {'gridPos': (6, 3), 'runeId': 1, 'runeName': 'Second Seal Rune'}
        ]
    },
    # L08: Sunken Vault (Hard) - Source (0,4), Sink (8,0)
    # Vault Seal at (3,0) opens Temple Door at (7,0)!
    {
        'levelNumber': 8, 'levelName': 'Sunken Vault', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(3, 4), (3, 3), (3, 2), (3, 1), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],
            [(5, 4), (5, 3), (5, 2), (5, 1), (5, 0)]
        ],
        'valves': [],
        'gates': [{'gridPos': (7, 0), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1}],
        'ancientSeals': [{'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Vault Seal'}],
        'energyRelics': [{'gridPos': (4, 4), 'relicName': 'Sacred Chalice', 'bonusMoves': 3}]
    },
    # L09: Bridge of the Ancients (Hard) - Source (0,1), Sink (8,3)
    # Rune at (2,3) lowers Stone Bridge at (3,1). Seal at (5,3) unlocks Door at (6,1)!
    {
        'levelNumber': 9, 'levelName': 'Bridge of the Ancients', 'difficulty': 'Hard',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)],
            [(5, 3), (5, 2), (5, 1)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (6, 1), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1}
        ],
        'ancientRunes': [{'gridPos': (2, 3), 'runeId': 0, 'runeName': 'Aqueduct Rune'}],
        'ancientSeals': [{'gridPos': (5, 3), 'linkedDoorPos': (6, 1), 'sealName': 'Archive Seal'}]
    },
    # L10: Temple of the Ancients (Hard) - Source (0,3), Sink (8,0)
    # Guardian Rune at (4,1) unlocks Door 0 at (4,3). Sanctum Seal at (5,0) unlocks Door 1 at (7,1)!
    {
        'levelNumber': 10, 'levelName': 'Temple of the Ancients', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 0),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(3, 3), (3, 2), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1)],
            [(4, 1), (4, 0), (5, 0), (6, 0), (7, 0)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 1), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1}
        ],
        'ancientRunes': [{'gridPos': (4, 1), 'runeId': 0, 'runeName': 'Guardian Rune'}],
        'ancientSeals': [{'gridPos': (5, 0), 'linkedDoorPos': (7, 1), 'sealName': 'Sanctum Seal'}],
        'energyRelics': [{'gridPos': (4, 0), 'relicName': 'Orb of Tides', 'bonusMoves': 3}]
    },
    # L11: Celestial Aqueduct (Hard) - Source (0,0), Sink (8,4)
    # Abyss Bridge Rune at (3,2) lowers Bridge at (4,0). Sanctuary Door Rune at (4,4) opens Door at (7,2)!
    {
        'levelNumber': 11, 'levelName': 'Celestial Aqueduct', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'paths': [
            [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
            [(3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)],
            [(4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (7, 4)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (4, 0), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 2), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 1}
        ],
        'ancientRunes': [
            {'gridPos': (3, 2), 'runeId': 0, 'runeName': 'Abyss Bridge Rune'},
            {'gridPos': (4, 4), 'runeId': 1, 'runeName': 'Sanctuary Door Rune'}
        ],
        'energyRelics': [{'gridPos': (5, 2), 'relicName': 'Upper Relic', 'bonusMoves': 3}]
    },
    # L12: The Grand Sanctuary (Lost City Climax) - Source (0,4), Sink (8,0)
    # Master Citadel:
    # Path 1 visits Rune 0 at (2,2) -> lowers Bridge at (4,4).
    # Path 2 visits Citadel Seal at (3,0) -> unlocks Door at (4,2).
    # Path 0 continues across (4,4), down (4,2), to Apex Rune at (5,2) -> unlocks Door at (7,2)!
    {
        'levelNumber': 12, 'levelName': 'The Grand Sanctuary', 'difficulty': 'Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(2, 4), (2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)],
            [(3, 2), (3, 1), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (4, 4), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (4, 2), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1},
            {'gridPos': (7, 2), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 1}
        ],
        'ancientRunes': [
            {'gridPos': (2, 2), 'runeId': 0, 'runeName': 'Aqueduct Rune'},
            {'gridPos': (5, 2), 'runeId': 1, 'runeName': 'Apex Temple Rune'}
        ],
        'ancientSeals': [{'gridPos': (3, 0), 'linkedDoorPos': (4, 2), 'sealName': 'Citadel Seal'}],
        'energyRelics': [{'gridPos': (4, 0), 'relicName': 'Crown of the Sunken Empire', 'bonusMoves': 4}]
    }
]
