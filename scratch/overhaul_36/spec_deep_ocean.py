# Deep Ocean (World 1) - 12 Unique Puzzle Specifications
# Substantially harder than Coral Reef. Combines PressureGates (hydrostatic head), PressureLockGates (PSI window),
# CurrentBoosters (-15 PSI), OxygenLeaks (locked tile + -15 PSI), RouteDiversions, TremorZones, Beacons, and Darkness.

DEEP_OCEAN_SPECS = [
    # L01: Abyssal Conduit (Hard) - Pressure Head Challenge (P:10) & Closed Valve
    # Src (0,3), Snk (8,1). PressureGate(P:10) at (5,2).
    # Short drop (1,3)->(2,3)->(2,2)->(3,2) is blocked by BreakableRock(2,3) & arrives P=6 < 10.
    {
        'levelNumber': 1, 'levelName': 'Abyssal Conduit', 'difficulty': 'Hard',
        'activeCreature': 0, 'abilityUses': 0,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'abyssalDarkness': 0.15,
        'true_paths': [
            [(0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (3, 3), (3, 2), (4, 2), (5, 2), (6, 2), (6, 1), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(1, 3), (2, 3), (2, 2), (3, 2)],
            [(4, 4), (5, 4), (5, 3), (6, 3), (6, 4), (7, 4), (7, 3)],
        ],
        'valves': [
            {'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 3},
        ],
        'gates': [
            {'gridPos': (5, 2), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 10},
            {'gridPos': (2, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
        ],
        'boosters': [],
        'oxygenLeaks': [],
        'diversions': [],
        'tremors': [],
        'beacons': [],
        'scramble_choices': [2, 3, 3],
        'margin': 2,
    },

    # L02: Hydrostatic Branch (Moderate) - Oxygen Leak + Closed Valve + PressureGate (P:11)
    # Src (0,1), Snk (8,3). Octopus (1 use). OxygenLeak at (4,3) locks pipe until tapped twice (tapsToRepair=2)!
    # Direct lower-right shortcut blocked by InkedHazard at (6,1) + disconnected elbow at (7,2).
    {
        'levelNumber': 2, 'levelName': 'Hydrostatic Branch', 'difficulty': 'Moderate',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'abyssalDarkness': 0.20,
        'true_paths': [
            [(0, 1), (1, 1), (1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (5, 3), (6, 3), (6, 2), (7, 2), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (6, 2)],  # Bait path with InkedHazard(5,1) & short P=7 < 11 at (6,2)!
            [(2, 3), (3, 3), (4, 3)],                                  # Tempting straight shortcut (P=6 < 11)!
        ],
        'valves': [
            {'gridPos': (1, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (6, 2), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 11},
            {'gridPos': (5, 1), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},   # Bait hazard
            {'gridPos': (7, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},   # True hazard
        ],
        'boosters': [],
        'oxygenLeaks': [
            {'gridPos': (4, 3), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': False},
        ],
        'diversions': [],
        'tremors': [],
        'beacons': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L03: Bioluminescent Flow (Moderate) - Hydrothermal Vent Diversions & Booster
    # Src (0,2), Snk (8,2). RouteDiversion at (3,2) blocks Up (0); RouteDiversion at (5,2) blocks Down (2).
    # Forces an S-bend dipping down at (3,2)->(3,0) then climbing up through (5,2)->(5,4)->(7,4)->(7,2)->(8,2)!
    {
        'levelNumber': 3, 'levelName': 'Bioluminescent Flow', 'difficulty': 'Moderate',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 2), 'sinkCell': (8, 2),
        'abyssalDarkness': 0.25,
        'true_paths': [
            [(0, 2), (1, 2), (2, 2), (3, 2), (3, 1), (3, 0), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(2, 2), (2, 3), (3, 3), (4, 3), (5, 3)],  # Tempting upper bridge across row 3, blocked at (2,2) by North Thermal Vent!
            [(4, 2), (5, 2), (6, 2)],                  # Creates Cross at (5,2)! Blocked West by ElectricGate(4,2) & East by Rock(6,2)
            [(5, 1), (6, 1)],
        ],
        'valves': [
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (4, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},   # Bait Octopus trap!
            {'gridPos': (7, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},   # Mandatory Octopus target!
            {'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
        ],
        'boosters': [
            {'gridPos': (4, 0), 'boostDirection': 1, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (5, 3), 'pressureLoss': 15.0, 'tapsToRepair': 1, 'isConcealed': False},
        ],
        'diversions': [
            {'gridPos': (2, 2), 'restrictedDirection': 0, 'hazardName': 'North Thermal Vent'},
            {'gridPos': (5, 2), 'restrictedDirection': 1, 'hazardName': 'East Thermal Fissure'},
        ],
        'tremors': [],
        'beacons': [
            {'gridPos': (5, 4), 'beaconName': 'Abyssal Sanctuary Beacon'},
        ],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L04: Electric Trench (Moderate) - High-Head PressureGate (P:12) & Electric Bait
    # Src (0,1), Snk (8,3). Jellyfish (1 use). PressureGate(P:12) at (6,3).
    # Bottom straight across y=1 arrives at (6,3) via (6,1)->(6,2)->(6,3) with only P=8 < 12!
    # True route loops Up-Left -> (1,4)->(3,4)->(3,2)->(4,2)->(5,3)->(6,3)->(8,3)!
    {
        'levelNumber': 4, 'levelName': 'Electric Trench', 'difficulty': 'Moderate',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'abyssalDarkness': 0.30,
        'true_paths': [
            [(0, 1), (1, 1), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (4, 2), (4, 3), (5, 3), (6, 3), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (5, 2), (5, 3)],  # Shorter lower branch (P=7 < 12 at (5,3)->(6,3)!) + Electric bait at (4,1)!
            [(3, 4), (4, 4), (5, 4), (6, 4)],                          # Upper spur
        ],
        'valves': [
            {'gridPos': (3, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
        ],
        'gates': [
            {'gridPos': (6, 3), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 12},
            {'gridPos': (4, 1), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},   # Bait electric gate!
            {'gridPos': (5, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},   # True electric gate!
        ],
        'boosters': [],
        'oxygenLeaks': [],
        'diversions': [],
        'tremors': [],
        'beacons': [],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L05: Pressure Manifold (Hard) - PSI Window PressureLockGate + Current Booster (No Octopus Bypass!)
    # Src (0,3), Snk (8,1). PressureLockGate [42..70 PSI] sits mid-circuit at (4,2)!
    # Decoy (5,1) is BreakableRock (unclearable by Octopus!) so PressureLockGate at (4,2) is 100% MANDATORY.
    {
        'levelNumber': 5, 'levelName': 'Pressure Manifold', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'abyssalDarkness': 0.35,
        'true_paths': [
            [(0, 3), (1, 3), (2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (4, 1), (4, 2), (4, 3), (5, 3), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(2, 3), (3, 3), (4, 3)],
            [(1, 2), (2, 2), (3, 2)],  # Creates Cross at (2,2)! Sealed by ElectricGate(1,2) & BreakableRock(3,2)
            [(4, 1), (5, 1), (6, 1)],
        ],
        'valves': [
            {'gridPos': (4, 1), 'valveType': 'PressureRelease', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (2, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
        ],
        'gates': [
            {'gridPos': (3, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (1, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False},
            {'gridPos': (3, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},
            {'gridPos': (5, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False},  # Unclearable by Octopus!
            {'gridPos': (6, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False},    # True Octopus target!
            {'gridPos': (4, 2), 'gateType': 'PressureLockGate', 'isInitiallyOpen': False, 'minPressure': 42.0, 'maxPressure': 70.0},
        ],
        'boosters': [
            {'gridPos': (3, 0), 'boostDirection': 1, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (5, 3), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': True},
        ],
        'diversions': [],
        'tremors': [],
        'beacons': [],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L06: Obsidian Barrier (Hard) - Concealed Trench & Dual Thermal Vents
    # Src (0,0), Snk (8,4). Jellyfish (1 use). RouteDiversions force zig-zagging diagonal ascent around concealed hazards.
    {
        'levelNumber': 6, 'levelName': 'Obsidian Barrier', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 0), 'sinkCell': (8, 4),
        'abyssalDarkness': 0.40,
        'true_paths': [
            [(0, 0), (1, 0), (2, 0), (2, 1), (3, 1), (3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (4, 3), (4, 2), (5, 2), (6, 2), (6, 3), (6, 4), (7, 4), (8, 4)],
        ],
        'decoy_paths': [
            [(2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0), (7, 1), (7, 2), (7, 3)],  # Bottom-to-right highway blocked by BreakableRock(5,0) & stopped below (7,4) Elbow!
            [(4, 4), (5, 4)],                                                          # Blocked at (5,4) by concealed InkedHazard
        ],
        'valves': [
            {'gridPos': (4, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
            {'gridPos': (6, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (5, 0), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (3, 4), 'boostDirection': 1, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [],
        'diversions': [
            {'gridPos': (3, 2), 'restrictedDirection': 1, 'hazardName': 'East Obsidian Vent'},
        ],
        'tremors': [
            {'gridPos': (4, 2), 'cycleInterval': 12.0, 'warningDuration': 2.5, 'tremorDuration': 3.0, 'pressureSurge': 8.0},
        ],
        'beacons': [
            {'gridPos': (2, 4), 'beaconName': 'Obsidian Ridge Beacon'},
        ],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L07: Submarine Bypass (Very Hard) - Double PressureGate (P:7, P:15), Mandatory Jellyfish & Distinct Ridge Route
    # Src (0,2), Snk (8,4). Jellyfish (1 use) mandatory at ElectricGate(6,4); bait ElectricGate(4,2) softlocks if cleared!
    {
        'levelNumber': 7, 'levelName': 'Submarine Bypass', 'difficulty': 'Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 2), 'sinkCell': (8, 4),
        'abyssalDarkness': 0.45,
        'true_paths': [
            [(0, 2), (1, 2), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (3, 2), (3, 1), (4, 1), (4, 0), (5, 0), (5, 1), (5, 2), (5, 3), (6, 3), (6, 4), (7, 4), (8, 4)],
        ],
        'decoy_paths': [
            [(1, 2), (2, 2), (3, 2)],                                  # Direct P=2 shortcut fails P:7 at (3,2)!
            [(3, 2), (4, 2), (5, 2), (6, 2), (6, 3)],                  # Mid-board Cross(5,2) fails P:15 & sealed by Rock(6,2)!
            [(4, 2), (4, 3), (4, 4), (5, 4)],                          # Upper-center bait loop sealed by ElectricGate(4,2)
        ],
        'valves': [
            {'gridPos': (1, 3), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (5, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (3, 2), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 7},
            {'gridPos': (6, 3), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 15},
            {'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},  # Bait!
            {'gridPos': (6, 4), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},  # Mandatory Jellyfish target!
            {'gridPos': (6, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (2, 4), 'boostDirection': 1, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (4, 0), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': False},  # Non-Cross Elbow requiring rotation!
        ],
        'diversions': [],
        'tremors': [],
        'beacons': [],
        'scramble_choices': [2, 3],
        'margin': 2,
    },

    # L08: Hydrostatic Rift (Expert) - Cross-Rift Vents & Directional Check Matrix
    # Src (0,2), Snk (8,3). Octopus (1 use). Cross at (4,3) + Two RouteDiversions + Two misaligned Directional Valves.
    {
        'levelNumber': 8, 'levelName': 'Hydrostatic Rift', 'difficulty': 'Hard',
        'activeCreature': 2, 'abilityUses': 1,
        'sourceCell': (0, 2), 'sinkCell': (8, 3),
        'abyssalDarkness': 0.50,
        'true_paths': [
            [(0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (6, 3), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(1, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4)],  # Blocked by RouteDiversion at (2,2) forbidding Up + BreakableRock(3,4)!
            [(3, 0), (4, 0), (5, 0), (6, 0), (6, 1), (6, 2)],  # Bottom right decoy blocked by ElectricGate(5,0) & stopped below (6,3)
            [(3, 3), (4, 3), (5, 3)],                          # Creates Cross at (4,3)! Blocked by BreakableRock(3,3) & ElectricGate(5,3)!
        ],
        'valves': [
            {'gridPos': (3, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (4, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (6, 4), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 0},  # Needs -> 2 (+2 moves)
        ],
        'gates': [
            {'gridPos': (3, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (3, 3), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 0), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (4, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [],
        'oxygenLeaks': [
            {'gridPos': (2, 0), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': True},
        ],
        'diversions': [
            {'gridPos': (2, 2), 'restrictedDirection': 0, 'hazardName': 'Rift North Vent'},
            {'gridPos': (6, 3), 'restrictedDirection': 0, 'hazardName': 'Rift South Fissure'},
        ],
        'tremors': [],
        'beacons': [
            {'gridPos': (4, 4), 'beaconName': 'Rift Beacon'},
        ],
        'scramble_choices': [1, 2],
        'margin': 1,
    },

    # L09: Midnight Trench (Expert) - High Darkness Twin-Beacon Switchback (P:16) & Cross-Trench
    # Src (0,4), Snk (8,0). Turtle (1 use), Darkness 0.60, 2 Beacons, Concealed Leak (taps=3), PressureGate(P:16).
    {
        'levelNumber': 9, 'levelName': 'Midnight Trench', 'difficulty': 'Hard',
        'activeCreature': 1, 'abilityUses': 1,
        'sourceCell': (0, 4), 'sinkCell': (8, 0),
        'abyssalDarkness': 0.60,
        'true_paths': [
            [(0, 4), (1, 4), (2, 4), (2, 3), (1, 3), (1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (4, 2), (5, 2), (5, 1), (5, 0), (6, 0), (7, 0), (8, 0)],
        ],
        'decoy_paths': [
            [(2, 4), (3, 4), (4, 4), (4, 3)],
            [(3, 0), (4, 0)],                                  # Lower dead-end bait left of (5,0)
            [(5, 3), (5, 2), (6, 2), (6, 1)],                  # Creates Cross at (5,2)! Sealed by ElectricGate(5,3) & InkedHazard(6,2)
        ],
        'valves': [
            {'gridPos': (3, 1), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (3, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 3},  # Needs -> 1 (+2 moves)
        ],
        'gates': [
            {'gridPos': (6, 0), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 16},
            {'gridPos': (4, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (6, 2), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (1, 1), 'boostDirection': 2, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (2, 3), 'pressureLoss': 15.0, 'tapsToRepair': 3, 'isConcealed': True},
        ],
        'diversions': [],
        'tremors': [],
        'beacons': [
            {'gridPos': (1, 2), 'beaconName': 'West Trench Beacon'},
            {'gridPos': (5, 0), 'beaconName': 'East Trench Beacon'},
        ],
        'scramble_choices': [1, 2],
        'margin': 1,
    },

    # L10: Twisting Abyss (Very Hard) - 17-Hop Head Accumulator (P:17) & Tremor Surge
    # Src (0,3), Snk (8,2). Jellyfish (1 use). PressureGate(P:17) at (6,2). Misaligned DirValve(3,3)->1 (needs 3).
    {
        'levelNumber': 10, 'levelName': 'Twisting Abyss', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 2),
        'abyssalDarkness': 0.60,
        'true_paths': [
            [(0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (4, 4), (4, 3), (3, 3), (2, 3), (2, 2), (2, 1), (2, 0), (3, 0), (4, 0), (4, 1), (5, 1), (5, 2), (6, 2), (7, 2), (8, 2)],
        ],
        'decoy_paths': [
            [(1, 3), (2, 3)],
            [(4, 4), (5, 4), (6, 4), (7, 4), (7, 3), (7, 2)],
        ],
        'valves': [
            {'gridPos': (3, 3), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 1},  # Needs -> 3 (+2 moves)
            {'gridPos': (4, 0), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 0},
        ],
        'gates': [
            {'gridPos': (6, 2), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 17},
            {'gridPos': (6, 4), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (2, 1), 'boostDirection': 2, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (4, 1), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': True},
        ],
        'diversions': [
            {'gridPos': (7, 3), 'restrictedDirection': 2, 'hazardName': 'Abyssal Thermal Plume'},
        ],
        'tremors': [
            {'gridPos': (5, 2), 'cycleInterval': 10.0, 'warningDuration': 2.0, 'tremorDuration': 3.0, 'pressureSurge': 8.0},
        ],
        'beacons': [
            {'gridPos': (3, 0), 'beaconName': 'Abyss Floor Beacon'},
        ],
        'margin': 2,
    },

    # L11: Seismic Fracture (Very Hard) - Dual Gate Hybrid (PressureLockGate mid-stage [42..76] + PressureGate P:16)
    {
        'levelNumber': 11, 'levelName': 'Seismic Fracture', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 1), 'sinkCell': (8, 3),
        'abyssalDarkness': 0.65,
        'true_paths': [
            [(0, 1), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (3, 2), (2, 2), (2, 3), (2, 4), (3, 4), (4, 4), (5, 4), (5, 3), (5, 2), (5, 1), (6, 1), (6, 2), (6, 3), (7, 3), (8, 3)],
        ],
        'decoy_paths': [
            [(1, 1), (2, 1), (3, 1)],
            [(5, 4), (6, 4), (7, 4), (7, 3)],
            [(3, 2), (4, 2), (4, 1), (5, 1)],
        ],
        'valves': [
            {'gridPos': (3, 4), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (2, 2), 'valveType': 'PressureRelease', 'isInitiallyOpen': False, 'allowedDirection': 0},
            {'gridPos': (6, 2), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
        ],
        'gates': [
            {'gridPos': (2, 3), 'gateType': 'PressureLockGate', 'isInitiallyOpen': False, 'minPressure': 42.0, 'maxPressure': 76.0},
            {'gridPos': (6, 1), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 16},
            {'gridPos': (6, 4), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (4, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 2), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (2, 0), 'boostDirection': 1, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (3, 0), 'pressureLoss': 15.0, 'tapsToRepair': 2, 'isConcealed': True},
        ],
        'diversions': [
            {'gridPos': (4, 1), 'restrictedDirection': 1, 'hazardName': 'Seismic Fault'},
        ],
        'tremors': [
            {'gridPos': (5, 1), 'cycleInterval': 10.0, 'warningDuration': 2.0, 'tremorDuration': 3.0, 'pressureSurge': 8.0},
        ],
        'beacons': [],
        'scramble_choices': [1, 2],
        'margin': 2,
    },

    # L12: The Abyssal Trench (Very Hard - World 1 Finale) - Master Pressure Matrix (PressureLockGate [45..76] + P:22)
    # 2 Upstream Boosters (-30 total) + Vent (-30) drop 125.5 PSI -> 65.5 PSI (while noVent=95.5 > 76!), plus misaligned DirValve@(4,1)!
    {
        'levelNumber': 12, 'levelName': 'The Abyssal Trench', 'difficulty': 'Very Hard',
        'activeCreature': 3, 'abilityUses': 1,
        'sourceCell': (0, 3), 'sinkCell': (8, 1),
        'abyssalDarkness': 0.65,
        'true_paths': [
            [(0, 3), (1, 3), (1, 4), (2, 4), (3, 4), (3, 3), (2, 3), (2, 2), (1, 2), (1, 1), (1, 0), (2, 0), (3, 0), (3, 1), (4, 1), (4, 2), (4, 3), (4, 4), (5, 4), (6, 4), (6, 3), (6, 2), (6, 1), (7, 1), (8, 1)],
        ],
        'decoy_paths': [
            [(1, 3), (2, 3)],
            [(3, 2), (4, 2), (5, 2)],  # Creates Cross at (4,2)! Sealed at (3,2) by BreakableRock!
            [(4, 3), (5, 3), (5, 2), (5, 1), (6, 1)],
        ],
        'valves': [
            {'gridPos': (2, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 3},
            {'gridPos': (4, 1), 'valveType': 'Directional', 'isInitiallyOpen': True, 'allowedDirection': 2},  # Needs -> 0 (+2 moves)
            {'gridPos': (2, 0), 'valveType': 'PressureRelease', 'isInitiallyOpen': False, 'allowedDirection': 1},
            {'gridPos': (6, 2), 'valveType': 'OnOff', 'isInitiallyOpen': False, 'allowedDirection': 2},
        ],
        'gates': [
            {'gridPos': (3, 0), 'gateType': 'PressureLockGate', 'isInitiallyOpen': False, 'minPressure': 45.0, 'maxPressure': 76.0},
            {'gridPos': (6, 1), 'gateType': 'PressureGate', 'isInitiallyOpen': False, 'requiredPressure': 22},
            {'gridPos': (3, 2), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 3), 'gateType': 'InkedHazard', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (5, 1), 'gateType': 'BreakableRock', 'isInitiallyOpen': False, 'isConcealed': True},
            {'gridPos': (6, 3), 'gateType': 'ElectricGate', 'isInitiallyOpen': False, 'isConcealed': True},
        ],
        'boosters': [
            {'gridPos': (1, 2), 'boostDirection': 2, 'pressureRelief': 15.0},
            {'gridPos': (3, 4), 'boostDirection': 2, 'pressureRelief': 15.0},
        ],
        'oxygenLeaks': [
            {'gridPos': (1, 0), 'pressureLoss': 15.0, 'tapsToRepair': 3, 'isConcealed': True},
        ],
        'diversions': [
            {'gridPos': (5, 2), 'restrictedDirection': 1, 'hazardName': 'Abyssal Trench Vent'},
        ],
        'tremors': [
            {'gridPos': (4, 2), 'cycleInterval': 10.0, 'warningDuration': 2.0, 'tremorDuration': 3.0, 'pressureSurge': 8.0},
        ],
        'beacons': [
            {'gridPos': (6, 4), 'beaconName': 'Sanctuary Trench Beacon'},
        ],
        'margin': 1,
    },
]
