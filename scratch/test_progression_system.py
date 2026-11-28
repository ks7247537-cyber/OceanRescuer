# Test progression logic mirroring SaveManager.cs

class SaveManagerMock:
    def __init__(self):
        self.prefs = {}
        self.reset_level_progress()

    def reset_level_progress(self):
        self.prefs = {}
        self.prefs["World_Unlocked_0"] = 1
        self.prefs["World_Unlocked_1"] = 0
        self.prefs["World_Unlocked_2"] = 0
        self.prefs["Unlocked_W0_L0"] = 1
        self.prefs["SelectedWorld"] = 0
        self.prefs["SelectedLevel"] = 0

    def is_world_unlocked(self, w):
        if w <= 0: return True
        return self.prefs.get(f"World_Unlocked_{w}", 0) == 1

    def unlock_world(self, w):
        self.prefs[f"World_Unlocked_{w}"] = 1
        self.prefs[f"Unlocked_W{w}_L0"] = 1

    def is_level_unlocked(self, w, l):
        if not self.is_world_unlocked(w): return False
        if w == 0 and l == 0: return True
        return self.prefs.get(f"Unlocked_W{w}_L{l}", 0) == 1

    def unlock_level(self, w, l):
        if l >= 12:
            next_w = w + 1
            if next_w < 3:
                self.unlock_world(next_w)
            return
        self.prefs[f"Unlocked_W{w}_L{l}"] = 1

sm = SaveManagerMock()

# Check initial state
assert sm.is_world_unlocked(0) == True, "Coral Reef should be unlocked"
assert sm.is_level_unlocked(0, 0) == True, "Coral Reef Level 1 should be unlocked"
for l in range(1, 12):
    assert sm.is_level_unlocked(0, l) == False, f"Coral Reef Level {l+1} should be locked"

assert sm.is_world_unlocked(1) == False, "Deep Ocean should be locked"
for l in range(12):
    assert sm.is_level_unlocked(1, l) == False, f"Deep Ocean Level {l+1} should be locked"

assert sm.is_world_unlocked(2) == False, "Lost City should be locked"
for l in range(12):
    assert sm.is_level_unlocked(2, l) == False, f"Lost City Level {l+1} should be locked"

print(">> INITIAL STATE VERIFIED: Only Coral Reef Level 1 is unlocked! Deep Ocean & Lost City are locked.")

# Simulate completing Coral Reef Level 1 to 11
for l in range(0, 11):
    sm.unlock_level(0, l + 1)
    assert sm.is_level_unlocked(0, l + 1) == True, f"Coral Reef Level {l+2} should now be unlocked"
    if l + 2 < 12:
        assert sm.is_level_unlocked(0, l + 2) == False, f"Coral Reef Level {l+3} should still be locked"
    assert sm.is_world_unlocked(1) == False, "Deep Ocean should STILL be locked"

print(">> CORAL REEF PROGRESSION VERIFIED: Levels 1..12 unlocked sequentially. Deep Ocean remained locked.")

# Complete Coral Reef Level 12 (l = 11, unlocks 12)
sm.unlock_level(0, 12)
assert sm.is_world_unlocked(1) == True, "Deep Ocean should now be UNLOCKED!"
assert sm.is_level_unlocked(1, 0) == True, "Deep Ocean Level 1 should now be UNLOCKED!"
for l in range(1, 12):
    assert sm.is_level_unlocked(1, l) == False, f"Deep Ocean Level {l+1} should still be locked"
assert sm.is_world_unlocked(2) == False, "Lost City should STILL be locked"

print(">> DEEP OCEAN UNLOCK VERIFIED: Deep Ocean and its Level 1 unlocked after Coral Reef L12! Lost City is locked.")

# Complete Deep Ocean Levels 1 to 11
for l in range(0, 11):
    sm.unlock_level(1, l + 1)
    assert sm.is_level_unlocked(1, l + 1) == True, f"Deep Ocean Level {l+2} should now be unlocked"
    if l + 2 < 12:
        assert sm.is_level_unlocked(1, l + 2) == False, f"Deep Ocean Level {l+3} should still be locked"
    assert sm.is_world_unlocked(2) == False, "Lost City should STILL be locked"

# Complete Deep Ocean Level 12
sm.unlock_level(1, 12)
assert sm.is_world_unlocked(2) == True, "Lost City should now be UNLOCKED!"
assert sm.is_level_unlocked(2, 0) == True, "Lost City Level 1 should now be UNLOCKED!"
for l in range(1, 12):
    assert sm.is_level_unlocked(2, l) == False, f"Lost City Level {l+1} should still be locked"

print(">> LOST CITY UNLOCK VERIFIED: Lost City and its Level 1 unlocked after Deep Ocean L12!")
print("\n=== ALL PROGRESSION TESTS PASSED 100% PERFECTLY! ===")
