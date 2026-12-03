# Lost City (World 2) - 12 Unique Puzzle Specifications
# Hardest world in Ocean Rescuers: Multi-stage Ancient Runes, Ancient Seals, Temple Doors,
# Stone Bridges, Energy Relics, Misaligned Directional & OnOff Valves, and Companion Obstacles.
# Zero unintended adjacent shortcuts; pedestals sit on dedicated empty tiles fed orthogonally by branch tips.

LOST_CITY_SPECS = [
    # L01: Sunken Promenade (Very Hard) - Serpentine Rune Gate & Cross-Junction Overpass
    # Src (0,2), Snk (8,2). Pass 0 feeds Rune 0 at (3,4) -> TempleDoor(6,2). Cross (X=1) at (2,1).
    {
        'levelNumber': 1, 'levelName': 'Sunken Promenade', 'difficulty': 'Very Hard',
        'activeCreature': 0, 'abilityUses': 0,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2), (6, 2), (6, 3), (7, 3), (7, 2), (8, 2)],
            [(1, 2), (1, 3), (1, 4), (2, 4)],  # Feeds Rune 0 pedestal at (3,4)
        ],
        'decoy_paths': [
            [(1, 1), (2, 1), (3, 1), (3, 2)],  # Creates Cross at (2,1)! Blocked by BreakableRock(1,1) & ElectricGate(3,2)
            [(5, 0), (6, 0), (7, 0)],          # Lower right spur sealed by BreakableRock(6,0)
        ],
        'valves': [
            {'gridPos': (5, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (6, 2), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (1, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (3, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (3, 4), 'runeId': 0, 'runeName': 'Promenade Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L02: Rune of the Tides (Very Hard) - Reverse High-Bridge Ascent, Cross Hub & Twin Bait
    # Src (0,3), Snk (8,3). Turtle (1 use). Cross (3) at (4,2). Distinct mask from CR L02!
    {
        'levelNumber': 2, 'levelName': 'Rune of the Tides', 'difficulty': 'Very Hard',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (8, 3)],
            [(1, 3), (1, 2), (2, 2), (2, 1), (1, 1), (0, 1)],  # Feeds Rune 0 pedestal at (0,0)
        ],
        'decoy_paths': [
            [(3, 2), (4, 2), (5, 2), (5, 3), (6, 3)],          # Cross (4,2) arms sealed by InkedHazard(3,2) & ElectricGate(5,2)!
            [(4, 4), (5, 4), (6, 4), (7, 4)],                  # Upper bait blocked by InkedHazard(5,4)
        ],
        'valves': [
            {'gridPos': (1, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (2, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Mandatory Turtle target!
            {'gridPos': (3, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (0, 0), 'runeId': 0, 'runeName': 'Tidal Chasm Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L03: Sanctuary Portal (Very Hard) - Upper Arch Seal, Cross Hub & Twin Bait Matrix
    # Src (0,1), Snk (8,1). Turtle (1 use). Cross at (3,2). Distinct mask from CR L03 / DO L07 / DO L12!
    {
        'levelNumber': 3, 'levelName': 'Sanctuary Portal', 'difficulty': 'Very Hard',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (2, 2), (3, 2), (4, 2), (4, 1), (5, 1), (6, 1), (7, 1), (8, 1)],
            [(2, 3), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4)],  # Feeds AncientSeal pedestal at (7,4) -> opens Door(6,1)
        ],
        'decoy_paths': [
            [(3, 3), (3, 2), (3, 1), (3, 0), (4, 0), (5, 0)],  # Cross (3,2) vertical arms sealed by InkedHazard(3,3) & ElectricGate(3,1)!
            [(5, 4), (5, 3), (6, 3), (7, 3), (7, 2)],          # Upper-right bait sealed by ElectricGate(6,3)
        ],
        'valves': [
            {'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 4), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (6, 1), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (5, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Mandatory Turtle target!
            {'gridPos': (3, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (3, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [],
        'energyRelics': [],
        'ancientSeals': [
            {'gridPos': (7, 4), 'linkedDoorPos': (6, 1), 'sealName': 'Sanctuary Seal'},
        ],
        'scramble_choices': [1, 2],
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

    # L05: Chamber of Relics (Hard - Expert) - 2-Stage Sequential Cascade + Cross Junction
    # Src (0,0), Snk (8,4). Octopus (1 use). Cross at (2,2).
    {
        'levelNumber': 5, 'levelName': 'Chamber of Relics', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'true_paths': [
            [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (5, 3), (5, 4), (6, 4), (6, 3), (7, 3), (7, 4), (8, 4)],
            [(2, 2), (2, 3), (2, 4)],                  # Feeds Rune 0 pedestal at (1,4)
            [(5, 2), (5, 1), (5, 0), (6, 0)],          # Feeds Seal pedestal at (7,0) -> unlocks Door(7,3)
        ],
        'decoy_paths': [
            [(1, 2), (2, 2)],                          # Creates Cross at (2,2)! Blocked by BreakableRock(1,2)
            [(1, 1), (0, 1), (0, 2), (0, 3)],          # Left decoy spur
            [(2, 0), (3, 0), (4, 0)],                  # Bottom decoy blocked by BreakableRock(3,0)
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 0 (+1 move)
            {'gridPos': (3, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (4, 2), 'gateType': 'StoneBridge', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': -1},
            {'gridPos': (1, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (3, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'ancientRunes': [
            {'gridPos': (1, 4), 'runeId': 0, 'runeName': 'Relic Vault Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 0), 'relicName': 'Golden Trident', 'bonusMoves': 1},
        ],
        'ancientSeals': [
            {'gridPos': (7, 0), 'linkedDoorPos': (7, 3), 'sealName': 'Chamber Seal'},
        ],
        'scramble_choices': [2, 2, 3],
        'margin': 1,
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

    # L07: Twin Rune Corridor (Very Hard) - Serpentine Double Lock-and-Key & Cross Hub
    # Src (0,1), Snk (8,3). Jellyfish (1 use). Cross (3) at (5,3).
    # Pass 0: S-weave to Rune 0 pedestal at (1,4) -> opens Door 0 at (3,1).
    # Pass 1: Serpentine switchback through (4,2)-(4,1)-(5,1) -> Rune 1 at (8,0) -> opens Door 1 at (7,3).
    {
        'levelNumber': 7, 'levelName': 'Twin Rune Corridor', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (3, 1), (3, 2), (4, 2), (4, 1), (5, 1), (5, 2), (5, 3), (5, 4), (6, 4), (7, 4), (7, 3), (8, 3)],
            [(1, 1), (1, 2), (2, 2), (2, 3), (1, 3)],      # S-weave feeding Rune 0 pedestal at (1,4)
            [(5, 1), (5, 0), (6, 0), (7, 0)],              # Feeds Rune 1 pedestal at (8,0) -> opens Door 1 at (7,3)
        ],
        'decoy_paths': [
            [(5, 3), (4, 3), (4, 4), (3, 4)],              # Cross (5,3) West trap blocked by BreakableRock(3,4)
            [(5, 3), (6, 3)],                              # Cross (5,3) East bait left of Door(7,3), blocked by BreakableRock(6,3)!
            [(7, 4), (8, 4)],                              # Bait dead-end right above Sink(8,3)
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (6, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
        ],
        'gates': [
            {'gridPos': (3, 1), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 0},
            {'gridPos': (7, 3), 'gateType': 'TempleDoor', 'isInitiallyOpen': False, 'requiredRuneId': 1},
            {'gridPos': (4, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (1, 4), 'runeId': 0, 'runeName': 'First Seal Rune'},
            {'gridPos': (8, 0), 'runeId': 1, 'runeName': 'Second Seal Rune'},
        ],
        'energyRelics': [],
        'ancientSeals': [],
        'scramble_choices': [2, 3],
        'margin': 1,
    },

    # L08: Sunken Vault (Very Hard) - Serpentine Seal Matrix, Cross Hub & Vault Relic
    # Src (0,4), Snk (8,0). Jellyfish (1 use). Cross (3) at (5,2).
    {
        'levelNumber': 8, 'levelName': 'Sunken Vault', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'true_paths': [
            [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (8, 3), (8, 2), (7, 2), (7, 1), (7, 0), (8, 0)],
            [(1, 4), (1, 3), (0, 3), (0, 2), (1, 2), (1, 1), (0, 1)],  # Switchback feeding Rune 0 pedestal at (0,0)
            [(5, 4), (5, 3), (5, 2), (4, 2), (4, 1), (4, 0)],          # Feeds Seal pedestal at (3,0) -> unlocks Door(7,0)
        ],
        'decoy_paths': [
            [(5, 3), (4, 3), (3, 3), (3, 2)],              # Bait middle blocked by InkedHazard(3,2)
            [(5, 2), (5, 1), (5, 0)],                      # Cross (5,2) South lower vault dead-end
            [(5, 2), (6, 2)],                              # Cross (5,2) East bait blocked before ElectricGate(7,2) by InkedHazard(6,2)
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
            {'gridPos': (6, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (7, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 0), 'runeId': 0, 'runeName': 'Vault Bridge Rune'},
        ],
        'energyRelics': [
            {'gridPos': (3, 4), 'relicName': 'Sacred Chalice', 'bonusMoves': 1},
        ],
        'ancientSeals': [
            {'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Vault Key Seal'},
        ],
        'scramble_choices': [2, 3],
        'margin': 1,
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

    # L10: Temple of the Ancients (Very Hard) - Tri-Stage Serpentine Clockwork + Cross (4 Passes)
    # Src (0,3), Snk (8,0). Octopus (1 use). Cross at (5,1), winding exit via (6,1)->(7,1)->(7,0).
    {
        'levelNumber': 10, 'levelName': 'Temple of the Ancients', 'difficulty': 'Very Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (5, 1), (5, 0), (6, 0), (7, 0), (8, 0), (8, 1), (8, 2), (8, 3)],
            [(1, 3), (1, 2), (1, 1)],                          # Pass 0: feeds Rune 0 pedestal at (0,1) -> Door 0(3,3)
            [(3, 3), (3, 4), (4, 4), (5, 4)],                  # Pass 1: feeds Rune 1 pedestal at (6,4) -> Bridge(4,2)
            [(4, 2), (3, 2), (2, 2), (2, 1), (2, 0)],          # Pass 2: feeds Seal pedestal at (3,0) -> Door 1(7,0)
        ],
        'decoy_paths': [
            [(4, 1), (5, 1), (6, 1), (7, 1)],                  # Creates Cross at (5,1)! Blocked by ElectricGate(4,1) & BreakableRock(6,1)
            [(5, 2), (6, 2), (6, 3)],                          # Mid-right bait blocked by BreakableRock(6,2)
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
            {'gridPos': (4, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 1), 'runeId': 0, 'runeName': 'Guardian Outer Rune'},
            {'gridPos': (6, 4), 'runeId': 1, 'runeName': 'Sanctum Bridge Rune'},
        ],
        'energyRelics': [
            {'gridPos': (2, 1), 'relicName': 'Orb of Tides', 'bonusMoves': 1},
        ],
        'ancientSeals': [
            {'gridPos': (3, 0), 'linkedDoorPos': (7, 0), 'sealName': 'Inner Sanctum Seal'},
        ],
        'scramble_choices': [1, 2, 3],
        'margin': 1,
    },

    # L11: Celestial Aqueduct (Very Hard) - Full 4-Pass Grand Aqueduct + Cross
    # Src (0,0), Snk (8,4). Jellyfish (1 use). Cross at (3,2).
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
            [(2, 2), (3, 2), (4, 2)],                          # Creates Cross at (3,2)! Sealed by BreakableRock(2,2) & InkedHazard(4,2)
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
            {'gridPos': (2, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (4, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (6, 0), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # True!
        ],
        'ancientRunes': [
            {'gridPos': (0, 3), 'runeId': 0, 'runeName': 'Starlight Bridge Rune'},
            {'gridPos': (3, 4), 'runeId': 1, 'runeName': 'Aqueduct Gate Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 2), 'relicName': 'Celestial Astrolabe', 'bonusMoves': 1},
        ],
        'ancientSeals': [
            {'gridPos': (5, 4), 'linkedDoorPos': (7, 2), 'sealName': 'Apex Celestial Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 1,
    },

    # L12: The Grand Sanctuary (Very Hard - HARDEST LEVEL IN OCEAN RESCUERS)
    # 4-Stage Master Sanctuary Circuit + Cross Overpass across all 9 cols & 5 rows!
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
            [(1, 1), (2, 1)],                                  # Lower left bait blocked by ElectricGate(2,1) (gap at (2,0) & (2,2))
            [(2, 3), (3, 3), (4, 3)],                          # Creates Cross at (3,3)! Sealed by ElectricGate(2,3) & InkedHazard(4,3)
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
            {'gridPos': (2, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (4, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (6, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (7, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # True Turtle target!
        ],
        'ancientRunes': [
            {'gridPos': (1, 0), 'runeId': 0, 'runeName': 'Aqueduct Origin Rune'},
            {'gridPos': (4, 0), 'runeId': 1, 'runeName': 'Apex Sanctuary Rune'},
        ],
        'energyRelics': [
            {'gridPos': (5, 2), 'relicName': 'Crown of the Sunken Empire', 'bonusMoves': 1},
        ],
        'ancientSeals': [
            {'gridPos': (5, 0), 'linkedDoorPos': (7, 3), 'sealName': 'Grand Citadel Seal'},
        ],
        'scramble_choices': [1, 2],
        'margin': 1,
    },
]
