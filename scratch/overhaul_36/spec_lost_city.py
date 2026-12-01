# Lost City (World 2) - 12 Unique Puzzle Specifications
# Hardest world in Ocean Rescuers: Multi-stage Ancient Runes, Ancient Seals, Temple Doors,
# Stone Bridges, Energy Relics, Misaligned Directional & OnOff Valves, and Companion Obstacles.
# Zero unintended adjacent shortcuts; pedestals sit on dedicated empty tiles fed orthogonally by branch tips.

LOST_CITY_SPECS = [
    # L01: Sunken Promenade (Moderate) - Twin-Wing Rune Gate Introduction
    # Src (0,2), Snk (8,2). Pass 0 branches Up to feed Rune 0 pedestal at (3,4) -> opens TempleDoor at (6,2).
    {
        'levelNumber': 1, 'levelName': 'Sunken Promenade', 'difficulty': 'Moderate',
        'activeCreature': 0, 'abilityUses': 0,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
            [(1, 2), (1, 3), (1, 4), (2, 4)],  # Feeds Rune 0 pedestal at (3,4)
        ],
        'decoy_paths': [
            [(2, 2), (3, 2), (3, 3), (4, 3)],  # Bait center loop
            [(5, 0), (6, 0), (7, 0), (7, 1)],  # Lower right spur below straight (7,2)
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
        ],
        'gates': [
            {'gridPos': (6, 2), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 0},
        ],
        'ancientRunes': [
            {'gridPos': (3, 4), 'runeId': 0, 'runeName': 'Promenade Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L02: Rune of the Tides (Moderate) - Split Chasm Bridge Backtrack
    # Src (0,1), Snk (8,3). Turtle (1 use). Lower leg feeds Rune 0 at (6,0) -> lowers StoneBridge(4,3).
    {
        'levelNumber': 2, 'levelName': 'Rune of the Tides', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)],
            [(2, 1), (3, 1), (4, 1), (5, 1), (5, 0)],  # Feeds Rune 0 pedestal at (6,0)
        ],
        'decoy_paths': [
            [(5, 1), (6, 1), (6, 2)],                  # Bait blocked by InkedHazard(6,1) (Turtle can't clear!)
            [(1, 1), (1, 2), (1, 3), (1, 4)],          # Left climb bait
        ],
        'valves': [
            {'gridPos': (2, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (3, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (6, 0), 'runeId': 0, 'runeName': 'Tidal Chasm Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L03: Sanctuary Portal (Moderate) - Golden Seal Vault & Misaligned Valve
    # Src (0,3), Snk (8,1). Turtle (1 use). Seal at (0,0) unlocks TempleDoor(6,1). Misaligned DirValve(6,3)->0 (needs 2).
    {
        'levelNumber': 3, 'levelName': 'Sanctuary Portal', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (3, 2), (4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(2, 2), (2, 1), (2, 0), (1, 0)],  # Feeds AncientSeal pedestal at (0,0)
        ],
        'decoy_paths': [
            [(2, 3), (3, 3), (3, 4)],          # Left top decoy
            [(3, 2), (3, 1), (4, 1)],          # Mid decoy blocked by ElectricGate(4,1)
        ],
        'valves': [
            {'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (6, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
        ],
        'gates': [
            {'gridPos': (6, 1), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (4, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [],
        'energyRelics': [],
        'ancientSeals': [
            {'gridPos': (0, 0), 'linkedDoorPos': (6, 1), 'sealName': 'Sanctuary Seal'},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L04: Pedestal of the Sun (Moderate) - Solar Rune + Chasm Bridge + Sunstone Relic
    # Src (0,3), Snk (8,1). Turtle (1 use). EnergyRelic (+3 moves) sits directly on lower circuit at (2,0).
    {
        'levelNumber': 4, 'levelName': 'Pedestal of the Sun', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 3), (1, 3), (1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
            [(1, 3), (1, 4), (2, 4), (3, 4), (4, 4)],  # Feeds Rune 0 pedestal at (5,4)
        ],
        'decoy_paths': [
            [(4, 2), (4, 1), (5, 1)],          # Lower bait blocked by InkedHazard(5,1) (gap before (6,1))
            [(6, 2), (7, 2), (7, 3)],          # Right bait blocked by ElectricGate(7,2)
        ],
        'valves': [
            {'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (5, 2), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (5, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (7, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (5, 4), 'runeId': 0, 'runeName': 'Solar Pedestal Rune'},
        ],
        'energyRelics': [
            {'gridPos': (2, 0), 'relicName': 'Sunstone Relic', 'bonusMoves': 3},
        ],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L05: Chamber of Relics (Hard) - 2-Stage Sequential Cascade (Rune 0 -> Bridge -> Seal -> Door -> Sink)
    # Src (0,0), Snk (8,4). Octopus (1 use).
    {
        'levelNumber': 5, 'levelName': 'Chamber of Relics', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'true_paths': [
            [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 4), (8, 4)],
            [(2, 2), (2, 3), (2, 4), (3, 4)],          # Feeds Rune 0 pedestal at (4,4)
            [(5, 2), (5, 1), (5, 0), (6, 0)],          # Feeds Seal pedestal at (7,0) -> unlocks Door(7,3)
        ],
        'decoy_paths': [
            [(1, 1), (0, 1), (0, 2), (0, 3)],          # Left decoy spur
            [(2, 0), (3, 0), (4, 0)],                  # Bottom decoy blocked by BreakableRock(3,0)
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 0 (+1 move)
            {'gridPos': (3, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (3, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (4, 4), 'runeId': 0, 'runeName': 'Relic Vault Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 0), 'relicName': 'Golden Trident', 'bonusMoves': 3},
        ],
        'ancientSeals': [
            {'gridPos': (7, 0), 'linkedDoorPos': (7, 3), 'sealName': 'Chamber Seal'},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L06: The Aqueduct Chasm (Hard) - Parallel Dual-Chasm Bridges & Cross Valve
    # Src (0,3), Snk (8,1). Octopus (1 use). Two StoneBridges at (4,3) (Rune 0) and (6,1) (Rune 1).
    {
        'levelNumber': 6, 'levelName': 'The Aqueduct Chasm', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (6, 0), (7, 0), (7, 1), (8, 1)],
            [(1, 3), (1, 2), (1, 1)],                  # Feeds Rune 0 pedestal at (1,0)
            [(4, 3), (5, 3), (5, 4)],                  # Feeds Rune 1 pedestal at (6,4) -> lowers Bridge 1 at (6,1)
        ],
        'decoy_paths': [
            [(2, 3), (2, 2), (2, 1), (2, 0), (3, 0)],  # Center-bottom decoy blocked by BreakableRock(3,0)
            [(5, 3), (6, 3), (7, 3), (7, 2)],          # Right bait blocked by ElectricGate(7,2)
        ],
        'valves': [
            {'gridPos': (2, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (4, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (7, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (6, 1), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (3, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (7, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (5, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (1, 0), 'runeId': 0, 'runeName': 'West Chasm Rune'},
            {'gridPos': (6, 4), 'runeId': 1, 'runeName': 'East Chasm Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L07: Twin Rune Corridor (Hard) - Sequential Double Lock-and-Key
    # Src (0,1), Snk (8,3). Jellyfish (1 use).
    # Pass 0: Feeds Rune 0 pedestal at (1,4) -> opens Door 0 at (3,1).
    # Pass 1: Branches down to feed Rune 1 pedestal at (8,0) -> opens Door 1 at (7,3)!
    {
        'levelNumber': 7, 'levelName': 'Twin Rune Corridor', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (5, 4), (6, 4), (7, 4), (7, 3), (8, 3)],
            [(1, 1), (1, 2), (1, 3)],                  # Feeds Rune 0 pedestal at (1,4)
            [(5, 1), (5, 0), (6, 0), (7, 0)],          # Feeds Rune 1 pedestal at (8,0) -> opens Door 1 at (7,3)
        ],
        'decoy_paths': [
            [(2, 4), (3, 4), (4, 4)],                  # Upper spur blocked by BreakableRock(3,4)
            [(3, 1), (3, 2), (4, 2), (4, 1)],          # Center trap (stay away from (5,3)!)
            [(5, 3), (6, 3)],                          # Mid bait stopping left of Door(7,3), blocked by BreakableRock(6,3)!
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (6, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
        ],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (3, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (1, 4), 'runeId': 0, 'runeName': 'First Seal Rune'},
            {'gridPos': (8, 0), 'runeId': 1, 'runeName': 'Second Seal Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L08: Sunken Vault (Hard) - Separated Column Seal Matrix & Vault Relic
    # Src (0,4), Snk (8,0). Jellyfish (1 use). Col 6 empty between Seal col 4..5 and Exit col 7!
    {
        'levelNumber': 8, 'levelName': 'Sunken Vault', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'true_paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(1, 4), (1, 3), (1, 2), (1, 1), (1, 0)],          # Feeds Rune 0 pedestal at (0,0)
            [(5, 4), (5, 3), (5, 2), (4, 2), (4, 1), (4, 0)],  # Feeds Seal pedestal at (3,0) -> unlocks Door(7,0)
        ],
        'decoy_paths': [
            [(2, 4), (2, 3), (2, 2), (3, 2)],                  # Bait middle blocked by InkedHazard(3,2)
            [(5, 1), (5, 0)],                                  # Lower stub away from col 7
        ],
        'valves': [
            {'gridPos': (1, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 4), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 4), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 0), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (3, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (7, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 0), 'runeId': 0, 'runeName': 'Vault Bridge Rune'},
        ],
        'energyRelics': [
            {'gridPos': (3, 4), 'relicName': 'Sacred Chalice', 'bonusMoves': 3},
        ],
        'ancientSeals': [
            {'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Vault Key Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L09: Bridge of the Ancients (Hard) - 3-Pass Cross-Chasm Switchback
    # Src (0,1), Snk (8,3). Turtle (1 use). Cross (3) at (3,2)!
    {
        'levelNumber': 9, 'levelName': 'Bridge of the Ancients', 'difficulty': 'Hard',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (5, 2), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
            [(1, 1), (1, 2), (1, 3), (1, 4)],                  # Feeds Rune 0 pedestal at (0,4) -> lowers Bridge(3,1)
            [(3, 2), (3, 3), (3, 4), (4, 4)],                  # Feeds Seal pedestal at (5,4) -> opens Door(6,1)
        ],
        'decoy_paths': [
            [(4, 2), (4, 3)],                                  # Cross decoy stub away from col 1/2
            [(2, 1), (2, 0), (3, 0), (4, 0)],
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (6, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (6, 1), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (4, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 4), 'runeId': 0, 'runeName': 'Aqueduct Chasm Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [
            {'gridPos': (5, 4), 'linkedDoorPos': (6, 1), 'sealName': 'Archive Bridge Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L10: Temple of the Ancients (Very Hard) - Tri-Stage Sanctuary Clockwork (4 Passes)
    # Src (0,3), Snk (8,0). Octopus (1 use). Clean column separation prevents ALL bypasses!
    {
        'levelNumber': 10, 'levelName': 'Temple of the Ancients', 'difficulty': 'Very Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 0),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (5, 1), (5, 0), (6, 0), (7, 0), (8, 0)],
            [(1, 3), (1, 2), (1, 1)],                          # Pass 0: feeds Rune 0 pedestal at (0,1) -> Door 0(3,3)
            [(3, 3), (3, 4), (4, 4), (5, 4)],                  # Pass 1: feeds Rune 1 pedestal at (6,4) -> Bridge(4,2)
            [(4, 2), (3, 2), (2, 2), (2, 1), (2, 0)],          # Pass 2: feeds Seal pedestal at (3,0) -> Door 1(7,0)
        ],
        'decoy_paths': [
            [(6, 0), (6, 1), (6, 2), (7, 2), (7, 1)],          # Right bait blocked by BreakableRock(7,2)
            [(5, 2), (6, 2)],                                  # Mid bridge stub blocked by BreakableRock(6,2)? Keep empty between (5,2) & (7,2)!
        ],
        'valves': [
            {'gridPos': (2, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (2, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 0), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (3, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (4, 2), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (7, 0), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 1), 'runeId': 0, 'runeName': 'Guardian Outer Rune'},
            {'gridPos': (6, 4), 'runeId': 1, 'runeName': 'Sanctum Bridge Rune'},
        ],
        'energyRelics': [
            {'gridPos': (2, 1), 'relicName': 'Orb of Tides', 'bonusMoves': 3},
        ],
        'ancientSeals': [
            {'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Inner Sanctum Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L11: Celestial Aqueduct (Very Hard) - Full 4-Pass Grand Aqueduct
    # Src (0,0), Snk (8,4). Jellyfish (1 use). Full empty-column separation guarantees zero bypasses!
    {
        'levelNumber': 11, 'levelName': 'Celestial Aqueduct', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'true_paths': [
            [(0, 0), (1, 0), (2, 0), (3, 0), (3, 1), (4, 1), (4, 0), (5, 0), (5, 1), (6, 1), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
            [(1, 0), (1, 1), (1, 2), (1, 3)],                  # Pass 0: feeds Rune 0 pedestal at (0,3) -> Bridge(3,0)
            [(3, 1), (3, 2), (3, 3)],                          # Pass 1: feeds Rune 1 pedestal at (3,4) -> Door 1(5,0)
            [(5, 1), (5, 2), (5, 3)],                          # Pass 2: feeds Seal pedestal at (5,4) -> Door 2(7,2)
        ],
        'decoy_paths': [
            [(1, 1), (0, 1), (0, 2)],                          # Bait left spur (stops below Rune 0 pedestal (0,3))
            [(7, 1), (8, 1), (8, 2)],                          # Right spur
        ],
        'valves': [
            {'gridPos': (2, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
            {'gridPos': (5, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (7, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (7, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (3, 0), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (5, 0), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (7, 2), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (6, 0), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 3), 'runeId': 0, 'runeName': 'Starlight Bridge Rune'},
            {'gridPos': (3, 4), 'runeId': 1, 'runeName': 'Aqueduct Gate Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 2), 'relicName': 'Celestial Astrolabe', 'bonusMoves': 3},
        ],
        'ancientSeals': [
            {'gridPos': (5, 4), 'linkedDoorPos': (7, 2), 'sealName': 'Apex Celestial Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L12: The Grand Sanctuary (Very Hard - HARDEST LEVEL IN OCEAN RESCUERS)
    # 4-Stage Master Sanctuary Circuit across all 9 cols & 5 rows with zero unintended shortcuts!
    {
        'levelNumber': 12, 'levelName': 'The Grand Sanctuary', 'difficulty': 'Very Hard',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'true_paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (5, 3), (6, 3), (7, 3), (8, 3), (8, 2), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(1, 4), (1, 3), (1, 2), (0, 2), (0, 1), (0, 0)],  # Pass 0: feeds Rune 0 pedestal at (1,0) -> Bridge(3,4)
            [(3, 4), (3, 3), (3, 2), (3, 1), (3, 0)],          # Pass 1: feeds Rune 1 pedestal at (4,0) -> Door 1(5,4)
            [(5, 3), (5, 2), (5, 1)],                          # Pass 2: feeds Seal pedestal at (5,0) -> Door 2(7,3)
        ],
        'decoy_paths': [
            [(1, 2), (2, 2), (2, 1)],                          # Blocked by ElectricGate(2,1) (gap at (2,0) & (2,3))
            [(6, 3), (6, 4), (7, 4), (8, 4)],                  # Blocked by InkedHazard(6,4) (unclearable by Turtle!)
        ],
        'valves': [
            {'gridPos': (0, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (2, 4), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 4), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (5, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
            {'gridPos': (7, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
        ],
        'gates': [
            {'gridPos': (3, 4), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (5, 4), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (7, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (2, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (7, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # True Turtle target!
        ],
        'ancientRunes': [
            {'gridPos': (1, 0), 'runeId': 0, 'runeName': 'Aqueduct Origin Rune'},
            {'gridPos': (4, 0), 'runeId': 1, 'runeName': 'Apex Sanctuary Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 2), 'relicName': 'Crown of the Sunken Empire', 'bonusMoves': 4},
        ],
        'ancientSeals': [
            {'gridPos': (5, 0), 'linkedDoorPos': (7, 3), 'sealName': 'Grand Citadel Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },
]
