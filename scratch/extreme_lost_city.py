# Extreme Difficulty Specification - Lost City (World 2)
# Ancient Runes, Temple Doors, Stone Bridges, Seals, Relics, and Multi-Stage Dependencies.

EXTREME_LOST_CITY = [
    # L01: Sunken Promenade (Easy - 2-Way Sinuous Forum) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 1, 'levelName': 'Sunken Promenade', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1)],
            [(4, 3), (4, 2), (4, 1)],
            [(1, 3), (1, 2), (2, 2)]
        ],
        'valves': [], 'gates': []
    },
    # L02: Rune of the Tides (Easy - Rune Energizing Dependency) - Source (0,1), Sink (8,3)
    {
        'levelNumber': 2, 'levelName': 'Rune of the Tides', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (3, 2), (4, 2)],
            [(4, 2), (5, 2), (6, 2), (6, 3)],
            [(3, 1), (3, 2), (3, 3), (4, 3)]
        ],
        'valves': [], 'gates': [],
        'ancientRunes': [{'gridPos': (4, 2), 'runeId': 0, 'runeName': 'Rune of the Tides'}]
    },
    # L03: Sanctuary Portal (Easy - Dual Column Aqueduct) - Source (0,2), Sink (8,1)
    {
        'levelNumber': 3, 'levelName': 'Sanctuary Portal', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 2), 'sinkCell': (8, 1),
        'paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (5, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [], 'gates': [],
        'ancientRunes': [{'gridPos': (4, 2), 'runeId': 0, 'runeName': 'Portal Rune'}]
    },
    # L04: Pedestal of the Sun (Moderate - Solar Seal Security) - Source (0,3), Sink (8,1)
    {
        'levelNumber': 4, 'levelName': 'Pedestal of the Sun', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)],
            [(3, 2), (3, 1), (4, 1), (5, 1), (6, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [], 'gates': [],
        'ancientSeals': [{'gridPos': (4, 1), 'linkedDoorPos': (-1, -1), 'sealName': 'Solar Seal'}]
    },
    # L05: Chamber of Relics (Moderate - Rune -> Door -> Golden Trident Relic) - Source (0,0), Sink (8,4)
    # Path 2 branches to Rune at (4,3), unsealing TempleDoor at (7,2)!
    {
        'levelNumber': 5, 'levelName': 'Chamber of Relics', 'difficulty': 'Moderate',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'paths': [
            [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
            [(2, 0), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)],
            [(4, 0), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3)],
            [(3, 1), (3, 2), (4, 2)],
            [(5, 1), (5, 2), (5, 3)]
        ],
        'valves': [],
        'gates': [{'gridPos': (7, 2), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': 0}],
        'ancientRunes': [{'gridPos': (4, 3), 'runeId': 0, 'runeName': 'Relic Rune'}],
        'energyRelics': [{'gridPos': (4, 0), 'relicName': 'Sunken Golden Trident', 'bonusMoves': 3}]
    },
    # L06: The Aqueduct Chasm (Moderate - Bridge Key Rune -> Stone Bridge) - Source (0,3), Sink (8,1)
    # Path 1 branches at (2,3) down to (4,0) to energize Bridge Key Rune, lowering Stone Bridge at (4,3)!
    {
        'levelNumber': 6, 'levelName': 'The Aqueduct Chasm', 'difficulty': 'Moderate',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (6, 1)],
            [(4, 3), (4, 2), (4, 1), (5, 1), (6, 1)],
            [(3, 3), (3, 2), (3, 1), (3, 0)],
            [(5, 3), (5, 2), (5, 1), (5, 0)]
        ],
        'valves': [],
        'gates': [{'gridPos': (4, 3), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0}],
        'ancientRunes': [{'gridPos': (4, 0), 'runeId': 0, 'runeName': 'Bridge Key Rune'}]
    },
    # L07: Twin Rune Corridor (Hard - Dual Sequential Runes & Doors) - Source (0,1), Sink (8,3)
    # Rune 0 at (2,3) opens Door 0 at (3,1). Rune 1 at (6,3) opens Door 1 at (7,1)!
    {
        'levelNumber': 7, 'levelName': 'Twin Rune Corridor', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)],
            [(4, 3), (4, 2), (4, 1)],
            [(3, 3), (3, 2), (3, 1)],
            [(5, 3), (5, 2), (5, 1)]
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
    # L08: Sunken Vault (Hard - Vault Seal & Sacred Chalice Relic) - Source (0,4), Sink (8,0)
    # Vault Seal at (3,0) opens Temple Door at (7,0). Sacred Chalice at (4,4) grants +3 bonus moves!
    {
        'levelNumber': 8, 'levelName': 'Sunken Vault', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(3, 4), (3, 3), (3, 2), (3, 1), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],
            [(5, 4), (5, 3), (5, 2), (5, 1), (5, 0)],
            [(1, 4), (1, 3), (2, 3), (3, 3)],
            [(4, 3), (4, 2), (4, 1), (4, 0)]
        ],
        'valves': [],
        'gates': [{'gridPos': (7, 0), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1}],
        'ancientSeals': [{'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Vault Seal'}],
        'energyRelics': [{'gridPos': (4, 4), 'relicName': 'Sacred Chalice', 'bonusMoves': 3}]
    },
    # L09: Bridge of the Ancients (Hard - Stone Bridge + Archive Seal Chain) - Source (0,1), Sink (8,3)
    # Rune at (2,3) lowers Bridge at (3,1). Seal at (5,3) unlocks Door at (6,1)!
    {
        'levelNumber': 9, 'levelName': 'Bridge of the Ancients', 'difficulty': 'Hard',
        'activeCreature': 1, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3)],
            [(2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3)],
            [(5, 3), (5, 2), (5, 1)],
            [(3, 3), (3, 2), (3, 1)],
            [(4, 3), (4, 2), (4, 1)]
        ],
        'valves': [],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'StoneBridge', 'isOpen': False, 'requiredRuneId': 0},
            {'gridPos': (6, 1), 'gateType': 'TempleDoor', 'isOpen': False, 'requiredRuneId': -1}
        ],
        'ancientRunes': [{'gridPos': (2, 3), 'runeId': 0, 'runeName': 'Aqueduct Rune'}],
        'ancientSeals': [{'gridPos': (5, 3), 'linkedDoorPos': (6, 1), 'sealName': 'Archive Seal'}]
    },
    # L10: Temple of the Ancients (Very Hard - Guardian Rune + Sanctum Seal + Orb of Tides) - Source (0,3), Sink (8,0)
    # Rune at (4,1) opens Door at (4,3). Seal at (5,0) opens Door at (7,1)!
    {
        'levelNumber': 10, 'levelName': 'Temple of the Ancients', 'difficulty': 'Very Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 3), 'sinkCell': (8, 0),
        'paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (5, 3), (6, 3), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(3, 3), (3, 2), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1)],
            [(4, 1), (4, 0), (5, 0), (6, 0), (7, 0)],
            [(2, 3), (2, 2), (3, 2)],
            [(5, 3), (5, 2), (5, 1)]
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
    # L11: Celestial Aqueduct (Very Hard - Dual Runes + Bridge + Door + Relic) - Source (0,0), Sink (8,4)
    # Rune at (3,2) lowers Bridge at (4,0). Rune at (4,4) opens Door at (7,2). Upper Relic at (5,2)!
    {
        'levelNumber': 11, 'levelName': 'Celestial Aqueduct', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'paths': [
            [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
            [(3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)],
            [(4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (7, 4)],
            [(1, 0), (1, 1), (2, 1), (3, 1)],
            [(5, 2), (5, 3), (5, 4)]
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
    # L12: The Grand Sanctuary (Lost City Climax - Master Ancient Citadel) - Source (0,4), Sink (8,0)
    # Master Citadel: 28 pipes across rows 0..4.
    # 3 Gates: Bridge at (4,4), Door at (4,2), Door at (7,2).
    # 2 Runes: Rune at (2,2), Rune at (5,2). 1 Seal: Citadel Seal at (3,0). 1 Crown Relic at (4,0).
    {
        'levelNumber': 12, 'levelName': 'The Grand Sanctuary', 'difficulty': 'Very Hard',
        'activeCreature': 0, 'abilityUses': 2,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(2, 4), (2, 3), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2)],
            [(3, 2), (3, 1), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],
            [(1, 4), (1, 3), (2, 3)],
            [(4, 4), (4, 3), (4, 2)],
            [(5, 4), (5, 3), (5, 2)],
            [(4, 2), (4, 1), (4, 0)]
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
