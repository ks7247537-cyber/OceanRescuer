# Coral Reef (World 0) - 12 Unique Puzzle Specifications
# Distinct topologies, purposeful decoys, valve/ability logic, no cross-mesh clutter.
# Target progressive GlobalMin curve: L01(9) -> L02(11) -> L03(13) -> L04(15) -> L05(16) -> L06(18) -> L07(19) -> L08(20) -> L09(22) -> L10(24) -> L11(26) -> L12(29)

CORAL_REEF_SPECS = [
    # L01: Sunken Shallows (Easy - Hard Opener) - Lower-Dip Asymmetric S-Curve & Bait Cutoff
    # Src (0,2), Snk (8,2). Dips down row 1->0 then climbs col 4->row 3 before Sink (8,2) (GeoGap=+2 vs CR L07!).
    {
        'levelNumber': 1, 'levelName': 'Sunken Shallows', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 0,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(1, 2), (1, 3), (2, 3), (3, 3), (3, 4)],  # Upper-left trap
            [(5, 2), (6, 2), (6, 1), (5, 1)],          # Right bait loop stopping before (7,2)
        ],
        'valves': [], 'gates': [],
        'scramble_choices': [3],
        'margin': 2,
    },

    # L02: Clownfish Cove (Easy) - Asymmetric Cove Switchback
    # Src (0,1), Snk (8,3). Bottom decoy reaches (7,2) below (7,3) Elbow (Up+Right), while true route climbs via row 3->4.
    {
        'levelNumber': 2, 'levelName': 'Clownfish Cove', 'difficulty': 'Easy',
        'activeCreature': 0, 'abilityUses': 0,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (3, 3), (4, 3), (4, 2), (5, 2), (5, 3), (5, 4), (6, 4), (7, 4), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],
            [(1, 1), (1, 3), (1, 4), (2, 4)],
        ],
        'valves': [], 'gates': [],
        'scramble_choices': [2, 3, 3],
        'margin': 2,
    },

    # L03: Turtle Shoals (Easy) - Serpentine Closed OnOff Valve & Dual-Rock Choice
    # Src (0,3), Snk (8,1). Turtle (1 use). True route weaves S-curve (Turns >= 6) via (2,1)->(4,1)->(4,2)->(5,2)->(5,1)->(8,1)!
    {
        'levelNumber': 3, 'levelName': 'Turtle Shoals', 'difficulty': 'Easy',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (4, 2), (5, 2), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(2, 3), (3, 3), (4, 3), (4, 4), (5, 4), (6, 4)],  # Upper bait blocked by Rock(3,3) & ElectricGate(5,4)
            [(4, 1), (5, 1), (6, 1)],                          # Lower shortcut blocked by InkedHazard(5,1) (unclearable by Turtle!)
        ],
        'valves': [
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
        ],
        'gates': [
            {'gridPos': (3, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (5, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # True rock
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L04: Anemone Path (Moderate) - Dual Directional Valve Funnel
    # Src (0,2), Snk (8,2). Both Directional Valves lie ON the true route and start misaligned (not 0 cost)!
    {
        'levelNumber': 4, 'levelName': 'Anemone Path', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 2), (1, 2), (2, 2), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3)],
            [(3, 1), (3, 2), (4, 2), (5, 2)],
        ],
        'valves': [
            {'gridPos': (2, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},   # Needs -> 1 (+2 moves)
            {'gridPos': (6, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},   # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (5, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (4, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},  # Blocks upper decoy cleanly
        ],
        'margin': 2,
    },

    # L05: Coral Lagoon (Moderate) - Twin Horseshoe Lagoon & Ability Trap (No Elbow Bypass!)
    # Src (0,1), Snk (8,2). Turtle (1 use). True route drops after Rock(5,2) to (5,1)->(6,1)->(7,1)->(7,2)->(8,2) so upper loop stays separated!
    {
        'levelNumber': 5, 'levelName': 'Coral Lagoon', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 1), (1, 1), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 3), (7, 3), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)],  # Lower highway blocked by InkedHazard(6,1) + below (7,2) Elbow
            [(3, 4), (4, 4), (5, 4)],                                  # Upper rim stub (no neighbor at (5,3)!)
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Bait rock!
            {'gridPos': (6, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},    # Unclearable by Turtle!
            {'gridPos': (5, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Mandatory rock!
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L06: Reef Crossing (Moderate) - Overpass Cross-Junction & Misaligned Valve
    # Src (0,3), Snk (8,2). Cross (3) at (4,2); misaligned Directional Valve at (4,3) -> needs Right(1)!
    {
        'levelNumber': 6, 'levelName': 'Reef Crossing', 'difficulty': 'Moderate',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (3, 1), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(2, 2), (3, 2), (4, 2), (5, 2)],  # Creates Cross at (4,2)! Blocked at (5,2) by ElectricGate + Rock bait at (3,2)
            [(4, 1), (5, 1), (6, 1), (7, 1)],
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (4, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (3, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # True rock
        ],
        'margin': 2,
    },

    # L07: Seahorse Garden (Hard) - Cross-Overpass & Tri-Tier Octopus Ink Choice
    # Src (0,2), Snk (8,1). Octopus (1 use). Cross (3) at (5,2) creates 4-way visual deception!
    {
        'levelNumber': 7, 'levelName': 'Seahorse Garden', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 2), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 2), (1, 2), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2), (5, 2), (5, 3), (6, 3), (7, 3), (7, 2), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (5, 4), (6, 4)],
            [(1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2), (6, 2)],  # Creates Cross at (5,2)! Blocked at (5,1) by Rock!
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (5, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (6, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (3, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Seals lower Cross leg!
            {'gridPos': (4, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L08: Shell Island (Hard) - Perimeter Counter-Clockwise Spiral
    # Src (0,4), Snk (8,0). Octopus (1 use). Misaligned Directional Valve at (6,2) -> needs Down(2)!
    {
        'levelNumber': 8, 'levelName': 'Shell Island', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'true_paths': [
            [(0, 4), (1, 4), (2, 4), (2, 3), (2, 2), (3, 2), (4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (6, 2), (6, 1), (6, 0), (7, 0), (8, 0)],
        ],
        'decoy_paths': [
            [(2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0)],
            [(4, 2), (5, 2)],
            [(1, 4), (1, 3), (1, 2), (1, 1)],
        ],
        'valves': [
            {'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (6, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (2, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (7, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L09: Atoll Labyrinth (Hard) - Twin-Octopus Serpentine Filter (Bottom Decoy Sealed by Rock!)
    # Src (0,1), Snk (8,3). Octopus (2 uses), misaligned Directional Valve at (5,1) -> needs Up(0)!
    {
        'levelNumber': 9, 'levelName': 'Atoll Labyrinth', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3), (6, 3), (6, 4), (7, 4), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(3, 3), (4, 3)],
            [(1, 1), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1)],
            [(2, 2), (3, 2), (4, 2), (5, 2)],  # Creates Cross at (3,2)! Blocked right of (3,2) by ElectricGate(4,2)!
        ],
        'valves': [
            {'gridPos': (1, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (5, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (2, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},   # Blocks West bypass of OnOff(1,3)!
            {'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},   # Seals Cross shortcut!
            {'gridPos': (5, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Unclearable by Octopus!
            {'gridPos': (3, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (6, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (4, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L10: Whale Pass (Very Hard) - Full-Grid Diagonal Ascension
    # Src (0,0), Snk (8,4). Jellyfish (1 use). Misaligned Directional Valve at (5,1) -> needs Right(1)!
    {
        'levelNumber': 10, 'levelName': 'Whale Pass', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'true_paths': [
            [(0, 0), (1, 0), (2, 0), (2, 1), (2, 2), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2), (5, 2), (5, 1), (6, 1), (7, 1), (7, 2), (7, 3), (7, 4), (8, 4)],
        ],
        'decoy_paths': [
            [(2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0)],
            [(4, 4), (5, 4), (6, 4)],
        ],
        'valves': [
            {'gridPos': (1, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 0), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L11: Triton's Reef (Very Hard) - Trident Three-Prong Matrix
    # Src (0,1), Snk (8,3). Jellyfish (2 uses). Misaligned Directional Valves at (4,2)->Down(2) and (6,1)->Up(0)!
    {
        'levelNumber': 11, 'levelName': "Triton's Reef", 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 2,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'true_paths': [
            [(0, 1), (1, 1), (2, 1), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 3), (4, 2), (4, 1), (4, 0), (5, 0), (6, 0), (6, 1), (6, 2), (7, 2), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(2, 2), (3, 2), (4, 2), (5, 2)],
            [(4, 4), (5, 4), (6, 4), (7, 4), (7, 3)],
        ],
        'valves': [
            {'gridPos': (2, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (4, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
            {'gridPos': (6, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (3, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (3, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L12: The Great Barrier (Very Hard - World 0 Finale) - Grand Reef Serpentine Matrix
    # Src (0,3), Snk (8,1). Jellyfish (1 use). Misaligned Directional Valves at (5,2)->Up(0) & (5,4)->Right(1)!
    {
        'levelNumber': 12, 'levelName': 'The Great Barrier', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'true_paths': [
            [(0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(1, 3), (2, 3), (3, 3)],
            [(3, 2), (4, 2), (5, 2)],
            [(3, 0), (3, 1), (4, 1), (5, 1)],
            [(5, 2), (6, 2), (6, 1)],
        ],
        'valves': [
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (5, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (7, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (5, 4), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (2, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (4, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},
            {'gridPos': (4, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (7, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },
]
