# Ocean Rescuers — UI/UX Redesign Preparation Report

**Date:** 2026-12-12  
**Mode:** Read-Only Preparation & Checkpoint (Zero redesign, zero asset replacement, zero gameplay changes)

---

## 1. Safe Backup / Version-Control Checkpoint

- **Git Status:** Base commit `a592e5d` (`some changes`). Writing `.git/index.lock` is blocked by the terminal sandbox, so a full file-system checkpoint was created outside `Assets/` at:
  - `Backups/Pre_UI_Redesign_Checkpoint/`
- **Backed-Up Folders:**
  - `Assets/Scenes/`
  - `Assets/UI/`
  - `Assets/Prefab/`
  - `Assets/Resources/Prefabs/`
  - `Assets/Script/`
  - `ProjectSettings/`

---

## 2. Gameplay UI Scenes, Prefabs, Scripts & Sprites

### Scenes
- `Assets/Scenes/GameplayScene.unity` (main gameplay & HUD scene across all 3 worlds)
- Supporting navigation scenes: `SplashScene.unity`, `MainMenuScene.unity`, `WorldSelectionScene.unity`, `LevelSelectionScene.unity`

### UI Prefabs
- `Assets/UI/TopBar/Prefabs/GameplayTopBar.prefab` (editable Top Bar prefab)
- `Assets/UI/PowerUps/Prefabs/PowerUpPanel.prefab` (editable Power-Up Bar prefab)
- `Assets/Prefab/UI/` & `Assets/Resources/Prefabs/UI/`: `CompanionAbilityHUD.prefab`, `DeepOceanPressureHUD.prefab`, `DeepOceanSonarHUD.prefab`, `PowerUpDock.prefab`
- `Assets/Resources/Prefabs/`: `ShopFeatureCard.prefab`, `ShopItemCard.prefab`, `ShopTabButton.prefab`

### Gameplay UI Scripts (`Assets/Script/`)
- **HUD & Popups:** `GameplayHUD.cs`, `GameplayTopBarController.cs`, `RewardPresentationController.cs`, `RescueCelebrationController.cs`
- **Power-Ups & Mechanics HUD:** `PowerUpDockUI.cs`, `PowerUpPanelVisuals.cs`, `PowerUpService.cs`, `DeepOceanSonarHUD.cs`, `DeepOceanPressureHUD.cs`, `CreatureAbilityHUD.cs`, `SonarPulseEffect.cs`
- **Shared UI & Polish:** `UISafeAreaHandler.cs`, `UIPanelTransition.cs`, `UIButtonFeedback.cs`, `UIBubbleEffect.cs`, `UIGlowPulse.cs`, `TypographyStyler.cs`, `TypographyTheme.cs`, `PauseButtonTrigger.cs`
- **Menu / Shop / Settings:** `MainMenuManager.cs`, `WorldSelectionManager.cs`, `LevelSelectionManager.cs`, `LevelButton.cs`, `ShopManager.cs`, `SettingsManager.cs`, `SettingsToggle.cs`, `EnergyManager.cs`

### Key Gameplay UI Sprites
- **Top Bar (`Assets/UI/TopBar/Sprites/`):** `TopBar_Background.png`, `TopBar_OceanWaveEdge.png`, `Resource_Container_Gradient.png`, `Gem_Container_Gradient.png`, `Energy_Progress_Bg.png`, `Energy_Progress_Fill.png`, `Icon_Flag.png`, `Icon_Lightning.png`
- **Power-Up Panel (`Assets/UI/PowerUps/Sprites/`):** `Reset_Background.png`, `Undo_Icon.png`, `Sonar_Background.png`, `Sonar_Icon.png`, `Sonar_RadarSweep.png`, `Sonar_Cooldown_Ring.png`, `Hint_Background.png`, `Hint_Icon.png`, `Wrench_Background.png`, `Wrench_Icon.png`, `Rescue_Background.png`, `ExtraMoves_Star_Icon.png`, `PowerUp_QuantityBadge.png`, `PowerUp_SelectedHighlight.png`, `PowerUp_Dock_Pill.png`
- **Original Reused Icons & Buttons (`Assets/Art/`):** `Assets/Art/UI/Buttons/button_pause.png`, `Assets/Art/UI/Icons/icon_star_gold.png`, `Assets/Art/UI/Icons/icon_coin.png`, `Assets/Art/UI/Icons/icon_gem.png`
- **Shared Gameplay Background:** `Assets/Resources/Backgrounds/GameplayBackground.png`

---

## 3. Canvas, Canvas Scaler, Safe Area & Gameplay UI Dimensions

### Canvas & Scaler (`GameplayScene.unity` & All 4 Main Menu/Selection Scenes)
- **Canvas:** `HUD_Canvas` (`RenderMode: ScreenSpaceOverlay`)
- **CanvasScaler:** `Scale With Screen Size`, **Reference Resolution:** `1920 × 1080`, **Screen Match Mode:** `Match Width Or Height`, **Match:** `0.5`

### Safe Area Configuration
- `HUD_Canvas/TopBar/SafeAreaContent`: `UISafeAreaHandler` (`applyLeft = true`, `applyRight = true`, `applyTop = false`, `applyBottom = false`) — keeps `#07304E` bar full-bleed while shifting containers clear of landscape notches.
- `HUD_Canvas/SafeAreaContainer`: Full-stretch `(0,0) → (1,1)` container holding `CreatureAbilityHUD`, `DeepOceanPressureHUD`, `PowerUpPanel`, and `DeepOceanSonarHUD` (with edge `UISafeAreaHandler` applied via `GameplayHUD.SetupVisualPolish()`).

### Exact Gameplay UI RectTransform Dimensions (`GameplayScene.unity`, 1920×1080 Reference)

| Element | AnchorMin | AnchorMax | AnchoredPos | SizeDelta | Pivot |
|---|---|---|---|---|---|
| `TopBar` | `(0, 0.895)` | `(1, 1)` | `(0, 0)` | `(0, 0)` | `(0.5, 0.5)` |
| `PowerUpPanel` | `(0, 0)` | `(0, 0)` | `(48, 12)` | `(690, 156)` | `(0, 0)` |
| `DeepOceanPressureHUD` | `(1, 0)` | `(1, 0)` | `(-24, 192)` | `(297.27, 165.28)` | `(1, 0)` |
| `PausePanel` | `(0.05, 0.2)` | `(0.95, 0.85)` | `(0, -40)` | `(0, 0)` | `(0.5, 0.5)` |
| `LevelCompletePanel` | `(0.05, 0.2)` | `(0.95, 0.85)` | `(-2, 0.26)` | `(0, -21.93)` | `(0.5, 0.5)` |
| `LevelFailedPanel` | `(0.5, 0.5)` | `(0.5, 0.5)` | `(0, 0)` | `(1053, 702)` | `(0.5, 0.5)` |
| `RewardPopupPanel` | `(0, 0)` | `(1, 1)` | `(0, -44.46)` | `(0, -111.14)` | `(0.5, 0.5)` |
| `InsufficientEnergyDialog` | `(0, 0)` | `(1, 1)` | `(0, 0)` | `(0, 0)` | `(0.5, 0.5)` |

---

## 4. Reusable High-Quality Sprites & Animation Scripts

- **Reusable High-Quality UI Sprites:** All 8 sprites in `Assets/UI/TopBar/Sprites/`, all `Assets/UI/PowerUps/Sprites/` button backgrounds, badges, highlights, and icons (`Undo_Icon`, `Hint_Icon`, `Wrench_Icon`, `ExtraMoves_Star_Icon`, `Sonar_Icon`, `Sonar_RadarSweep`, `Sonar_Cooldown_Ring`), plus `button_pause.png`, `icon_star_gold.png`, `icon_coin.png`, `icon_gem.png`, and `GameplayBackground.png`.
- **Reusable Animation Scripts (`Assets/Script/`):**
  - `UIPanelTransition.cs` (unscaled-time `EaseOutBack` open/close + fade)
  - `UIButtonFeedback.cs` (press squash + flash + `UIInputGuard`)
  - `UIBubbleEffect.cs` (ambient upward underwater bubbles)
  - `UIGlowPulse.cs` (subtle breathing pulse)
  - `GameplayTopBarController.cs` (energy fill, low-moves pulse, currency count+pop)
  - `PowerUpPanelVisuals.cs` (undo spin, wrench swing, hint highlight, flying stars -> moves bounce, sonar radar sweep)
  - `RewardPresentationController.cs` & `RescueCelebrationController.cs`

---

## 5. Tasks That Could Not Be Completed (Limitations)

- **Live Unity Game View Screenshots (Item 3):** Could not be captured from here because `Temp/UnityLockfile` is currently locked by your running Unity Editor (`WinError 32`), preventing external batch `Unity.exe` launch.
- **Git Commit / Tag:** `.git/index.lock` is blocked by sandbox permissions, so a full file-system checkpoint was saved to `Backups/Pre_UI_Redesign_Checkpoint/` instead.
