#if UNITY_EDITOR
using UnityEditor;
using UnityEngine;

/// <summary>
/// Safe Editor-only progression test tool for Ocean Rescuers.
/// Allows resetting level progress or unlocking levels for QA testing without code changes.
/// </summary>
public static class ProgressionTestEditor
{
    [MenuItem("OceanRescuer/Progression/Reset Level Progress (Only Level 1 Unlocked)")]
    public static void ResetProgress()
    {
        bool confirmed = EditorUtility.DisplayDialog(
            "Reset Level Progress",
            "This will reset all level unlocks and stars back to default.\n\nOnly World 1, Level 1 will remain unlocked.\nCoins and Gems will be preserved.\n\nProceed with reset?",
            "Reset Progress",
            "Cancel"
        );

        if (confirmed)
        {
            SaveManager.ResetLevelProgress(false);
            if (Application.isPlaying)
            {
                Object.FindFirstObjectByType<LevelSelectionManager>()?.RefreshLevelButtons();
                Object.FindFirstObjectByType<WorldSelectionManager>()?.RefreshWorldCards();
            }
            EditorUtility.DisplayDialog(
                "Progress Reset",
                "Level progression has been reset!\n\nOnly Level 1 is now unlocked. Levels 2–12 are locked.",
                "OK"
            );
        }
    }

    [MenuItem("OceanRescuer/Progression/Unlock Level 2 (Direct Test)")]
    public static void UnlockLevel2()
    {
        int world = SaveManager.GetSelectedWorld();
        SaveManager.SaveLevelStars(world, 0, 3);
        SaveManager.UnlockLevel(world, 1);
        if (Application.isPlaying)
        {
            Object.FindFirstObjectByType<LevelSelectionManager>()?.RefreshLevelButtons();
        }
        EditorUtility.DisplayDialog(
            "Level 2 Unlocked",
            $"World {world + 1}: Level 1 awarded 3 stars.\nLevel 2 is now unlocked for testing.",
            "OK"
        );
    }

    [MenuItem("OceanRescuer/Progression/Unlock All Levels (1-12)")]
    public static void UnlockAllLevels()
    {
        bool confirmed = EditorUtility.DisplayDialog(
            "Unlock All Levels",
            "Unlock all 12 levels across all worlds for testing?",
            "Unlock All",
            "Cancel"
        );

        if (confirmed)
        {
            SaveManager.UnlockAllLevels();
            if (Application.isPlaying)
            {
                Object.FindFirstObjectByType<LevelSelectionManager>()?.RefreshLevelButtons();
            }
            EditorUtility.DisplayDialog(
                "All Levels Unlocked",
                "All 12 levels in all worlds have been unlocked for testing.",
                "OK"
            );
        }
    }

    [MenuItem("OceanRescuer/Progression/Print Progress to Console")]
    public static void PrintProgress()
    {
        int world = SaveManager.GetSelectedWorld();
        int level = SaveManager.GetSelectedLevel();
        Debug.Log($"=== Ocean Rescuers Progression Status ===\nSelected World: {world + 1}, Selected Level: {level + 1}, GameCompleted: {SaveManager.IsGameCompleted()}");
        for (int i = 0; i < 12; i++)
        {
            bool unlocked = SaveManager.IsLevelUnlocked(world, i);
            int stars = SaveManager.GetLevelStars(world, i);
            Debug.Log($"  Level {i + 1}: Unlocked={unlocked}, Stars={stars}");
        }
    }

    [MenuItem("OceanRescuer/Progression/Run Full Progression Verification Suite")]
    public static void RunFullProgressionSuite()
    {
        int failures = 0;
        void Check(bool cond, string msg)
        {
            if (!cond)
            {
                failures++;
                Debug.LogError($"[ProgressionTest] FAIL: {msg}");
            }
        }

        // 1. Fresh player state
        SaveManager.ResetLevelProgress(false);
        Check(SaveManager.IsWorldUnlocked(0), "Fresh: World 0 (Coral Reef) should be unlocked");
        Check(!SaveManager.IsWorldUnlocked(1), "Fresh: World 1 (Deep Ocean) should be locked");
        Check(!SaveManager.IsWorldUnlocked(2), "Fresh: World 2 (Lost City) should be locked");
        Check(!SaveManager.IsGameCompleted(), "Fresh: GameCompleted should be false");
        Check(SaveManager.IsLevelUnlocked(0, 0), "Fresh: Coral Reef L1 should be unlocked");
        for (int l = 1; l < 12; l++) Check(!SaveManager.IsLevelUnlocked(0, l), $"Fresh: Coral Reef L{l + 1} should be locked");
        for (int l = 0; l < 12; l++) Check(!SaveManager.IsLevelUnlocked(1, l), $"Fresh: Deep Ocean L{l + 1} should be locked");
        for (int l = 0; l < 12; l++) Check(!SaveManager.IsLevelUnlocked(2, l), $"Fresh: Lost City L{l + 1} should be locked");

        // 2. Sequential Coral Reef L1 -> L2 & replay L1
        SaveManager.SaveLevelStars(0, 0, 3);
        SaveManager.UnlockLevel(0, 1);
        Check(SaveManager.IsLevelUnlocked(0, 1), "Coral Reef L1 clear should unlock L2");
        Check(!SaveManager.IsLevelUnlocked(0, 2), "Coral Reef L3 should stay locked");
        SaveManager.SaveLevelStars(0, 0, 1); // Replay with fewer stars
        SaveManager.UnlockLevel(0, 1);
        Check(SaveManager.GetLevelStars(0, 0) == 3, "Replay L1 must preserve best 3 stars");
        Check(SaveManager.IsLevelUnlocked(0, 1), "Replay L1 must keep L2 unlocked");

        // 3. Complete Coral Reef L2..L12 -> unlocks Deep Ocean L1
        for (int l = 1; l < 12; l++)
        {
            SaveManager.SaveLevelStars(0, l, 2);
            SaveManager.UnlockLevel(0, l + 1);
        }
        Check(SaveManager.IsWorldUnlocked(1), "Coral Reef L12 clear should unlock Deep Ocean");
        Check(SaveManager.IsLevelUnlocked(1, 0), "Deep Ocean L1 should be unlocked");
        Check(!SaveManager.IsLevelUnlocked(1, 1), "Deep Ocean L2 should stay locked");
        Check(!SaveManager.IsWorldUnlocked(2), "Lost City must stay locked after Coral Reef L12");

        // 4. Complete Deep Ocean L1..L12 -> unlocks Lost City L1
        for (int l = 0; l < 12; l++)
        {
            SaveManager.SaveLevelStars(1, l, 3);
            SaveManager.UnlockLevel(1, l + 1);
        }
        Check(SaveManager.IsWorldUnlocked(2), "Deep Ocean L12 clear should unlock Lost City");
        Check(SaveManager.IsLevelUnlocked(2, 0), "Lost City L1 should be unlocked");
        Check(!SaveManager.IsLevelUnlocked(2, 1), "Lost City L2 should stay locked");
        Check(!SaveManager.IsGameCompleted(), "GameCompleted must stay false before Lost City L12");

        // 5. Complete Lost City L1..L12 -> triggers final GameCompleted state
        for (int l = 0; l < 12; l++)
        {
            SaveManager.SaveLevelStars(2, l, 3);
            SaveManager.UnlockLevel(2, l + 1);
        }
        Check(SaveManager.IsGameCompleted(), "Lost City L12 clear must trigger GameCompleted");

        // 6. Verify all 36 LevelData assets exist and load per-world
        for (int w = 0; w < 3; w++)
        {
            for (int l = 0; l < 12; l++)
            {
                Check(LevelData.LoadLevel(w, l) != null, $"LevelData.LoadLevel({w}, {l}) must not be null");
            }
        }

        // Reset back to clean fresh state after suite? Keep clean fresh state so QA starts cleanly
        SaveManager.ResetLevelProgress(false);
        if (Application.isPlaying)
        {
            Object.FindFirstObjectByType<LevelSelectionManager>()?.RefreshLevelButtons();
            Object.FindFirstObjectByType<WorldSelectionManager>()?.RefreshWorldCards();
        }

        if (failures == 0)
        {
            Debug.Log("[ProgressionTest] ALL PROGRESSION VERIFICATION CHECKS PASSED (0 failures).");
            EditorUtility.DisplayDialog("Progression Suite", "ALL PROGRESSION VERIFICATION CHECKS PASSED (0 failures)!\n\nProgress reset to Fresh Player (Coral Reef L1 unlocked).", "OK");
        }
        else
        {
            EditorUtility.DisplayDialog("Progression Suite", $"{failures} progression check(s) FAILED. See Console for details.", "OK");
        }
    }
}
#endif
