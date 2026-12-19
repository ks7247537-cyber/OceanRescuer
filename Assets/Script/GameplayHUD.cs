using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Gameplay HUD — move counter, undo button, win/fail panels, currency display.
/// Supports both Landscape and Portrait layouts.
/// Handles star calculation, level unlocking via SaveManager, and scene navigation.
/// </summary>
public class GameplayHUD : MonoBehaviour
{
    [Header("Rescue celebration")]
    [SerializeField] private Sprite rescueBubbleSprite;
    [SerializeField] private Sprite rescueSparkleSprite;

    private MoveManager _subscribedMoveManager;

    [Header("Top Bar")]
    public TextMeshProUGUI levelText;
    public TextMeshProUGUI moveCountText;

    [Header("Coin / Gem / Energy Display")]
    public TextMeshProUGUI coinText;
    public TextMeshProUGUI gemText;
    public TextMeshProUGUI energyText;
    public Image[] starImages;

    [Header("Star Sprites (Editable in Inspector)")]
    public Sprite goldStarSprite;
    public Sprite silverStarSprite;

    [Header("Undo Button")]
    public Button undoButton;
    public TextMeshProUGUI undoCountText;

    [Header("Restart Button")]
    public Button restartButton;

    [Header("Pause Button")]
    public Button pauseButton;
    public GameObject pausePanel;
    public ExitConfirmationPopupController exitConfirmationPopup;
    public Button resumeButton;
    public Button pauseRestartBtn;
    public Button pauseMenuBtn;
    public Button pauseSettingsBtn;

    [Header("Win Panel")]
    public GameObject winPanel;
    public TextMeshProUGUI winMovesText;
    public Button nextLevelBtn;
    public Button replayBtnWin;
    public Button mainMenuBtnWin;

    [Header("Fail Panel")]
    public GameObject failPanel;
    public TextMeshProUGUI failReasonText;
    public Button retryBtn;
    public Button menuBtn;

    [Header("Level Info")]
    public TextMeshProUGUI levelNameText;

    [Header("Special Reward Popup")]
    public GameObject rewardPanel;
    public TextMeshProUGUI rewardCoinsText;
    public Button rewardCollectBtn;

    [Header("Creature Ability HUD")]
    public CreatureAbilityHUD creatureAbilityHUD;

    [Header("Power-Up Dock UI")]
    public PowerUpDockUI powerUpDock;

    [Header("Deep Ocean Pressure HUD")]
    public DeepOceanPressureHUD deepOceanPressureHUD;

    [Header("Deep Ocean Sonar HUD")]
    public DeepOceanSonarHUD deepOceanSonarHUD;

    private bool _isPaused    = false;
    private bool _rewardGiven = false;
    private bool _rewardCollectTriggered = false;
    private static GameplayHUD _activeInstance;

    public static bool IsGameplayBlocked => _activeInstance != null && _activeInstance.IsAnyBlockingPanelOpen();

    public bool IsAnyBlockingPanelOpen()
    {
        return _isPaused
            || (pausePanel != null && pausePanel.activeInHierarchy)
            || (winPanel != null && winPanel.activeInHierarchy)
            || (failPanel != null && failPanel.activeInHierarchy)
            || (rewardPanel != null && rewardPanel.activeInHierarchy)
            || (_retryEnergyDialog != null && _retryEnergyDialog.activeInHierarchy);
    }

    private void Awake()
    {
        _activeInstance = this;
    }

    private void OnEnable()
    {
        _activeInstance = this;
    }
    private float _timerTick   = 0f;
    private bool _isTransitioning = false;
    private int _pendingAwardedCoins = 0;
    private int _pendingAwardedGems = 0;
    private int _prevCoinsBeforeReward = 0;
    private int _prevGemsBeforeReward = 0;
    private int _cachedMoves = 0;
    private int _cachedStars = 0;
    private string _cachedRewardBreakdown = "";
    private GameObject _retryEnergyDialog;
    private TextMeshProUGUI _retryEnergyRequiredText;
    private TextMeshProUGUI _retryEnergyCurrentText;
    private TextMeshProUGUI _retryEnergyRechargeText;
    private TextMeshProUGUI _retryEnergyStatusText;
    private Button _retryEnergyRefillBtn;
    private Button _retryEnergyCloseBtn;
    private Button _retryEnergyHeaderCloseBtn;
    private Coroutine _retryEnergyTimerCoroutine;
    private bool _retryNotEnoughCoins = false;
    private bool _hasCachedRetryStatusStyle = false;
    private Color _cachedRetryStatusColor = new Color(1f, 0.843f, 0f, 1f);
    private string _cachedRetryStatusText = "Refill with Coins or in Shop to keep playing!";

    // Reward amounts
    private const int FIRST_TIME_COINS = 200;
    private const int FIRST_TIME_GEMS  = 5;
    private const int BONUS_3STAR_COINS = 100;
    private const int BONUS_3STAR_GEMS  = 5;
    private const int REPLAY_COINS      = 25;
    private const int WORLD_CLEAR_COINS = 1000;
    private const int WORLD_CLEAR_GEMS  = 50;

    private void Start()
    {
        // Hide panels at start
        if (winPanel   != null) winPanel.SetActive(false);
        if (failPanel  != null) failPanel.SetActive(false);
        if (pausePanel != null) pausePanel.SetActive(false);
        if (rewardPanel!= null) rewardPanel.SetActive(false);

        if (rewardCollectBtn == null && rewardPanel != null)
        {
            rewardCollectBtn = (rewardPanel.transform.Find("PopupContent/CollectButton")
                            ?? rewardPanel.transform.Find("RewardCard/CollectButton"))?.GetComponent<Button>()
                            ?? rewardPanel.GetComponentInChildren<Button>(true);
        }

        if (rewardCollectBtn != null)
        {
            UIInputGuard.BindButtonSingle(rewardCollectBtn, this, nameof(OnRewardCollectClicked), OnRewardCollectClicked);
        }

        // Initialize Creature Ability HUD
        if (creatureAbilityHUD == null)
        {
            creatureAbilityHUD = CreatureAbilityHUD.Instance ?? FindObjectOfType<CreatureAbilityHUD>();
            if (creatureAbilityHUD == null)
            {
                var hudCanvas = GameObject.Find("HUD_Canvas")?.transform;
                if (hudCanvas != null)
                {
                    creatureAbilityHUD = CreatureAbilityHUD.CreateWidget(hudCanvas);
                }
            }
        }

        // Initialize Power-Up Dock UI
        if (powerUpDock == null)
        {
            powerUpDock = PowerUpDockUI.Instance ?? FindObjectOfType<PowerUpDockUI>(true);
        }

        // Initialize Deep Ocean Pressure HUD
        if (deepOceanPressureHUD == null)
        {
            deepOceanPressureHUD = DeepOceanPressureHUD.Instance ?? FindObjectOfType<DeepOceanPressureHUD>(true);
        }

        // Fallback discovery for Pause Button and Pause Panel
        if (pauseButton == null)
        {
            var pb = GameObject.Find("PauseButton") 
                  ?? GameObject.Find("HUD_Canvas/SafeAreaContainer/TopBar/PauseButton")
                  ?? GameObject.Find("HUD_Canvas/SafeAreaContainer/PauseButton") 
                  ?? GameObject.Find("HUD_Canvas/PauseButton");
            if (pb != null) pauseButton = pb.GetComponent<Button>();
        }
        if (pausePanel == null)
        {
            var pp = GameObject.Find("PausePanel") 
                  ?? GameObject.Find("HUD_Canvas/SafeAreaContainer/PausePanel") 
                  ?? GameObject.Find("HUD_Canvas/PausePanel");
            if (pp != null) pausePanel = pp;
        }

        // Button listeners (deduplicated against Inspector persistent m_OnClick calls)
        UIInputGuard.BindButtonSingle(undoButton,     this, nameof(OnUndoClicked),      OnUndoClicked);
        UIInputGuard.BindButtonSingle(restartButton,  this, nameof(OnRestartClicked),   OnRestartClicked);
        UIInputGuard.BindButtonSingle(retryBtn,       this, nameof(OnRestartClicked),   OnRestartClicked);
        UIInputGuard.BindButtonSingle(replayBtnWin,   this, nameof(OnRestartClicked),   OnRestartClicked);
        UIInputGuard.BindButtonSingle(menuBtn,        this, nameof(OnMenuClicked),      OnMenuClicked);
        UIInputGuard.BindButtonSingle(mainMenuBtnWin, this, nameof(OnMenuClicked),      OnMenuClicked);
        UIInputGuard.BindButtonSingle(pauseButton,    this, nameof(OnPauseClicked),     OnPauseClicked);
        UIInputGuard.BindButtonSingle(nextLevelBtn,   this, nameof(OnNextLevelClicked), OnNextLevelClicked);

        // Wire Pause Panel internal buttons (supports both direct children and PopupContent/ nesting)
        if (pausePanel != null)
        {
            Transform contentRoot = pausePanel.transform.Find("PopupContent") ?? pausePanel.transform;
            if (resumeButton == null)
                resumeButton = (contentRoot.Find("ResumeButton") ?? pausePanel.transform.Find("ResumeButton"))?.GetComponent<Button>();
            if (pauseRestartBtn == null)
                pauseRestartBtn = (contentRoot.Find("RestartButton") ?? pausePanel.transform.Find("RestartButton"))?.GetComponent<Button>();
            if (pauseMenuBtn == null)
                pauseMenuBtn = (contentRoot.Find("HomeButton") ?? contentRoot.Find("MenuButton") ?? pausePanel.transform.Find("MenuButton"))?.GetComponent<Button>();
            if (pauseSettingsBtn == null)
                pauseSettingsBtn = (contentRoot.Find("SettingsButton") ?? pausePanel.transform.Find("SettingsButton"))?.GetComponent<Button>();

            UIInputGuard.BindButtonSingle(resumeButton,     this, nameof(OnResumeClicked),        OnResumeClicked);
            UIInputGuard.BindButtonSingle(pauseRestartBtn,  this, nameof(OnRestartClicked),       OnRestartClicked);
            UIInputGuard.BindButtonSingle(pauseMenuBtn,     this, nameof(OnMenuClicked),          OnMenuClicked);
            UIInputGuard.BindButtonSingle(pauseSettingsBtn, this, nameof(OnPauseSettingsClicked), OnPauseSettingsClicked);
        }

        // Subscribe to MoveManager events
        _subscribedMoveManager = MoveManager.Instance;
        if (_subscribedMoveManager != null)
        {
            _subscribedMoveManager.OnMoveCountChanged += UpdateMoveDisplay;
            _subscribedMoveManager.OnMoveLimitChanged += UpdateMoveLimitDisplay;
            _subscribedMoveManager.OnUndoStackChanged += UpdateUndoDisplay;
            _subscribedMoveManager.OnMoveLimitReached += ShowFailPanel;
        }

        EnergyManager.OnEnergyChanged += UpdateCurrencyDisplay;

        // Level header displays (1-based for player view)
        int levelIndex = SaveManager.GetSelectedLevel();
        int worldIndex = SaveManager.GetSelectedWorld();
        int displayLevel = levelIndex + 1;
        int displayWorld = worldIndex + 1;

        LevelData ld = LevelData.LoadLevel(worldIndex, levelIndex);
        string diffTag = ld != null ? $" ({ld.difficulty})" : "";

        if (levelText     != null) levelText.text = $"{displayLevel}";
        if (levelNameText != null) levelNameText.text = $"World {displayWorld} · Level {displayLevel}{diffTag}";

        int maxMoves = ld != null && ld.maxMoves > 0 ? ld.maxMoves : GameplayBootstrapper.GetDefaultMaxMoves(levelIndex);
        MoveManager.Instance.ResetForLevel(levelIndex);
        MoveManager.Instance.SetMaxMoves(maxMoves);

        SetupEnergyBadge();
        SetupVisualPolish();

        // Initial displays
        UpdateMoveDisplay(MoveManager.Instance.MoveCount);
        UpdateUndoDisplay();
        UpdateCurrencyDisplay();
        TypographyStyler.ApplyToActiveScene();

        // Switch background music to peaceful gameplay theme
        AudioManager.Instance?.PlayGameplayMusic();
    }

    private void SetupVisualPolish()
    {
        var canvas = GetComponentInParent<Canvas>() ?? FindObjectOfType<Canvas>();
        if (canvas != null)
        {
            if (canvas.GetComponent<UIBubbleEffect>() == null)
            {
                canvas.gameObject.AddComponent<UIBubbleEffect>();
            }
            UIButtonFeedback.AttachRecursively(canvas.transform);

            // Safe area protection for corner/edge HUD elements (no nested handlers)
            var topBar = canvas.transform.Find("TopBar") ?? canvas.transform.Find("HUD_TopBar");
            if (topBar != null && topBar.GetComponentInChildren<UISafeAreaHandler>(true) == null)
            {
                UISafeAreaHandler.EnsureOnEdge(topBar.gameObject, true, true, true, false);
            }
            var dock = FindObjectOfType<PowerUpDockUI>();
            if (dock != null) UISafeAreaHandler.EnsureOnEdge(dock.gameObject, true, false, false, true);
            var sonar = FindObjectOfType<DeepOceanSonarHUD>();
            if (sonar != null) UISafeAreaHandler.EnsureOnEdge(sonar.gameObject, true, false, false, true);
            var ability = FindObjectOfType<CreatureAbilityHUD>();
            if (ability != null) UISafeAreaHandler.EnsureOnEdge(ability.gameObject, false, true, false, true);
            var pressure = FindObjectOfType<DeepOceanPressureHUD>();
            if (pressure != null)
            {
                UISafeAreaHandler.EnsureOnEdge(pressure.gameObject, false, true, false, true);
            }
            if (restartButton != null)
            {
                UISafeAreaHandler.EnsureOnEdge(restartButton.gameObject, false, false, false, true);
            }
        }

        EnsurePanelTransition(winPanel);
        EnsurePanelTransition(failPanel);
        EnsurePanelTransition(pausePanel);
        EnsurePanelTransition(rewardPanel);
    }

    private void EnsurePanelTransition(GameObject panel)
    {
        // Preserve designer-configured Edit Mode transforms on result, reward & pause panels
        if (panel == winPanel || panel == failPanel || panel == pausePanel || panel == rewardPanel) return;
        if (panel != null && panel.GetComponent<UIPanelTransition>() == null)
        {
            panel.AddComponent<UIPanelTransition>();
        }
    }

    private TextMeshProUGUI _energyTimerText;
    private GameplayTopBarController _topBarController;

    private void SetupEnergyBadge()
    {
        var canvas = GetComponentInParent<Canvas>() ?? FindObjectOfType<Canvas>();
        if (canvas == null) return;

        if (_topBarController == null)
            _topBarController = canvas.GetComponentInChildren<GameplayTopBarController>(true);

        Transform energyBadge = canvas.transform.Find("SafeArea/TopBar/EnergyPanel")
                             ?? canvas.transform.Find("TopBar/SafeAreaContent/EnergyPanel")
                             ?? canvas.transform.Find("TopBar/TopBarContent/EnergyBadge")
                             ?? canvas.transform.Find("SafeAreaContainer/TopBar/EnergyBadge")
                             ?? canvas.transform.Find("TopBar/EnergyBadge")
                             ?? canvas.transform.Find("EnergyBadge");

        if (energyText == null && energyBadge != null)
        {
            var et = energyBadge.Find("ValueText") ?? energyBadge.Find("EnergyText");
            energyText = et != null ? et.GetComponent<TextMeshProUGUI>() : energyBadge.GetComponentInChildren<TextMeshProUGUI>();
        }

        if (energyBadge == null && energyText != null)
            energyBadge = energyText.transform.parent;

        if (_energyTimerText == null && energyBadge != null)
        {
            var timerT = energyBadge.Find("TimerText") ?? energyBadge.Find("EnergyTimerText");
            if (timerT != null) _energyTimerText = timerT.GetComponent<TextMeshProUGUI>();
        }

        if (coinText == null)
        {
            var ct = canvas.transform.Find("SafeArea/TopBar/CoinsPanel/ValueText")
                  ?? canvas.transform.Find("TopBar/SafeAreaContent/CoinsPanel/ValueText")
                  ?? canvas.transform.Find("TopBar/TopBarContent/CoinPanel/CoinText")
                  ?? canvas.transform.Find("CoinPanel/CoinText");
            if (ct != null) coinText = ct.GetComponent<TextMeshProUGUI>();
        }

        if (gemText == null)
        {
            var gt = canvas.transform.Find("SafeArea/TopBar/GemsPanel/ValueText")
                  ?? canvas.transform.Find("TopBar/SafeAreaContent/GemsPanel/ValueText")
                  ?? canvas.transform.Find("TopBar/TopBarContent/GemPanel/GemText")
                  ?? canvas.transform.Find("GemPanel/GemText");
            if (gt != null) gemText = gt.GetComponent<TextMeshProUGUI>();
        }
    }

    private void Update()
    {
        _timerTick += Time.unscaledDeltaTime;
        if (_timerTick >= 1f)
        {
            _timerTick = 0f;
            UpdateCurrencyDisplay();
        }

        #if UNITY_EDITOR || DEVELOPMENT_BUILD
        // Press 'C' or 'W' on keyboard in Play mode to instantly complete the level
        if (Input.GetKeyDown(KeyCode.C) || Input.GetKeyDown(KeyCode.W))
        {
            ShowWinPanel();
        }
        #endif
    }

    private void OnDestroy()
    {
        if (_activeInstance == this) _activeInstance = null;

        if (_subscribedMoveManager != null)
        {
            _subscribedMoveManager.OnMoveCountChanged -= UpdateMoveDisplay;
            _subscribedMoveManager.OnMoveLimitChanged -= UpdateMoveLimitDisplay;
            _subscribedMoveManager.OnUndoStackChanged -= UpdateUndoDisplay;
            _subscribedMoveManager.OnMoveLimitReached -= ShowFailPanel;
        }

        EnergyManager.OnEnergyChanged -= UpdateCurrencyDisplay;
    }

    private void UpdateMoveLimitDisplay(int limit)
    {
        UpdateMoveDisplay(MoveManager.Instance != null ? MoveManager.Instance.MoveCount : 0);
    }

    public void UpdateCurrencyDisplay()
    {
        int coins = SaveManager.GetCoins();
        int gems  = SaveManager.GetGems();

        if (_topBarController != null)
        {
            _topBarController.UpdateCurrencyVisual(coins, gems);
        }
        else
        {
            if (coinText != null) coinText.text = coins.ToString("N0");
            if (gemText  != null) gemText.text  = gems.ToString("N0");
        }

        if (EnergyManager.Instance != null)
        {
            if (energyText != null)
                energyText.text = EnergyManager.Instance.GetFormattedEnergy();

            if (_energyTimerText != null)
            {
                string timerStr = EnergyManager.Instance.GetFormattedCompactTimer();
                bool showTimer = !string.IsNullOrEmpty(timerStr);
                _energyTimerText.gameObject.SetActive(showTimer);
                if (showTimer) _energyTimerText.text = timerStr;
            }

            if (_topBarController != null)
            {
                _topBarController.UpdateEnergyVisual(
                    EnergyManager.Instance.CurrentEnergy,
                    EnergyManager.MAX_ENERGY,
                    EnergyManager.Instance.IsUnlimited);
            }
        }
    }

    private void UpdateMoveDisplay(int count)
    {
        if (moveCountText == null) return;
        int levelIndex = SaveManager.GetSelectedLevel();
        int max = MoveManager.Instance != null && MoveManager.Instance.maxMoves > 0 
            ? MoveManager.Instance.maxMoves 
            : GameplayBootstrapper.GetDefaultMaxMoves(levelIndex);

        int remaining = Mathf.Max(0, max - count);
        moveCountText.text = $"{remaining}";

        if (_topBarController != null)
        {
            _topBarController.UpdateMovesVisual(remaining);
        }
        else
        {
            // Fallback urgency color feedback
            if (remaining <= 3 && remaining > 0)
                moveCountText.color = new Color(1f, 0.68f, 0.20f, 1f);
            else
                moveCountText.color = Color.white;
        }
    }

    private void UpdateUndoDisplay()
    {
        if (MoveManager.Instance == null) return;
        bool canUndo = MoveManager.Instance.CanUndo;
        if (undoButton    != null) undoButton.interactable = canUndo;
        if (undoCountText != null)
            undoCountText.text = $"Undo ({MoveManager.Instance.UndosLeft})";
        PowerUpDockUI.Instance?.GetComponent<PowerUpPanelVisuals>()?.UpdateUndoState(canUndo);
    }

    public void ShowWinPanel()
    {
        if (undoButton != null) undoButton.interactable = false;

        int moves = MoveManager.Instance != null ? MoveManager.Instance.MoveCount : 0;
        int stars = CalculateStars(moves);

        // Save progress using SaveManager
        int worldIndex = SaveManager.GetSelectedWorld();
        int levelIndex = SaveManager.GetSelectedLevel();
        SaveManager.SaveLevelStars(worldIndex, levelIndex, stars);
        SaveManager.UnlockLevel(worldIndex, levelIndex + 1);

        int awardedCoins = 0;
        int awardedGems = 0;
        string rewardBreakdown = "";
        int prevCoins = SaveManager.GetCoins();
        int prevGems  = SaveManager.GetGems();

        // Reward calculation
        if (!_rewardGiven)
        {
            _rewardGiven = true;

            bool isFirstTime = !SaveManager.HasClaimedLevelReward(worldIndex, levelIndex);
            bool had3StarReward = SaveManager.HasClaimed3StarReward(worldIndex, levelIndex);
            WorldConfig config = WorldConfig.GetConfig(worldIndex);
            bool isWorldGrandFinish = (levelIndex == config.totalLevels - 1 && !SaveManager.HasClaimedWorldReward(worldIndex));

            if (isFirstTime)
            {
                awardedCoins += FIRST_TIME_COINS;
                awardedGems += FIRST_TIME_GEMS;
                SaveManager.SetLevelRewardClaimed(worldIndex, levelIndex, true);
                rewardBreakdown += $"First Clear: +{FIRST_TIME_COINS} Coins +{FIRST_TIME_GEMS} Gems\n";
            }
            else
            {
                awardedCoins += REPLAY_COINS;
                rewardBreakdown += $"Replay: +{REPLAY_COINS} Coins\n";
            }

            // 3-Star Bonus
            if (stars == 3 && !had3StarReward)
            {
                awardedCoins += BONUS_3STAR_COINS;
                awardedGems += BONUS_3STAR_GEMS;
                SaveManager.Set3StarRewardClaimed(worldIndex, levelIndex, true);
                rewardBreakdown += $"3-Star Bonus: +{BONUS_3STAR_COINS} Coins +{BONUS_3STAR_GEMS} Gems\n";
            }

            // World completion grand reward
            if (isWorldGrandFinish)
            {
                awardedCoins += config.worldClearCoins;
                awardedGems += config.worldClearGems;
                SaveManager.SetWorldRewardClaimed(worldIndex, true);
                rewardBreakdown += $"{config.displayName} Cleared! Grand Reward: +{config.worldClearCoins} Coins +{config.worldClearGems} Gems!\n";
            }

            // Persist rewards idempotently
            SaveManager.AddCoins(awardedCoins);
            SaveManager.SaveGems(prevGems + awardedGems);

            // Display previous numbers initially so flying tokens and counter roll-up are visible
            if (coinText != null) coinText.text = prevCoins.ToString();
            if (gemText  != null) gemText.text  = prevGems.ToString();

            Debug.Log($"[GameplayHUD] Level {levelIndex + 1} completed! Awarded: +{awardedCoins} coins, +{awardedGems} gems. Total Coins: {SaveManager.GetCoins()}, Gems: {SaveManager.GetGems()}.");
        }
        else
        {
            UpdateCurrencyDisplay();
        }

        _cachedMoves = moves;
        _cachedStars = stars;
        _cachedRewardBreakdown = rewardBreakdown;

        // Sequence control:
        // Agar reward panel available hai aur coins award huye hain,
        // toh pehle sirf RewardPopupPanel khulega. LevelCompletePanel (winPanel) tab tak band rahega.
        if (rewardPanel != null && awardedCoins > 0)
        {
            if (winPanel != null) winPanel.SetActive(false);
            ShowRewardPopup(awardedCoins, awardedGems, prevCoins, prevGems);
        }
        else
        {
            OpenLevelCompletePanelDirectly();
        }
    }

    public void ShowRewardPopup(int coins, int gems, int prevCoins, int prevGems)
    {
        _rewardCollectTriggered = false;
        _pendingAwardedCoins = coins;
        _pendingAwardedGems = gems;
        _prevCoinsBeforeReward = prevCoins;
        _prevGemsBeforeReward = prevGems;

        if (rewardPanel == null) return;
        rewardPanel.SetActive(true);
        rewardPanel.transform.SetAsLastSibling();

        if (rewardCollectBtn != null)
        {
            rewardCollectBtn.interactable = true;
            if (rewardCollectBtn.GetComponent<UIGlowPulse>() == null)
            {
                rewardCollectBtn.gameObject.AddComponent<UIGlowPulse>();
            }
        }

        if (rewardPanel.GetComponentInChildren<UIPopupAnimator>(true) == null)
        {
            var transition = rewardPanel.GetComponent<UIPanelTransition>() ?? rewardPanel.AddComponent<UIPanelTransition>();
            transition.PlayOpen();
        }

        if (rewardCoinsText != null)
        {
            rewardCoinsText.text = "+0 Coins";
            RewardPresentationController.Instance?.AnimateCounter(
                rewardCoinsText,
                0,
                coins,
                0.65f,
                "+",
                gems > 0 ? $" Coins  +{gems} Gems" : " Coins");
        }
    }

    public void OnRewardCollectClicked()
    {
        if (_rewardCollectTriggered) return;
        _rewardCollectTriggered = true;

        if (rewardCollectBtn != null) rewardCollectBtn.interactable = false;
        AudioManager.Instance?.PlayButtonClick();

        Vector3 collectPos = (rewardCollectBtn != null) 
            ? rewardCollectBtn.transform.position 
            : (rewardPanel != null ? rewardPanel.transform.position : Vector3.zero);

        if (rewardPanel != null)
        {
            rewardPanel.SetActive(false);
        }

        TriggerFlyingRewards(
            _prevCoinsBeforeReward,
            _prevCoinsBeforeReward + _pendingAwardedCoins,
            _prevGemsBeforeReward,
            _prevGemsBeforeReward + _pendingAwardedGems,
            _pendingAwardedCoins,
            _pendingAwardedGems,
            collectPos);

        Debug.Log("[GameplayHUD] Reward collected. Opening Level Complete panel after delay.");

        // Wait for coins to fly into top counter + satisfying gap before LevelCompletePanel opens
        StartCoroutine(DelayedOpenLevelCompleteRoutine(0.85f));
    }

    private System.Collections.IEnumerator DelayedOpenLevelCompleteRoutine(float delay)
    {
        yield return new WaitForSecondsRealtime(delay);

        if (this == null || !gameObject.activeInHierarchy) yield break;

        if (rewardPanel != null)
        {
            rewardPanel.SetActive(false);
        }

        OpenLevelCompletePanelDirectly();
    }

    public void OpenLevelCompletePanelDirectly()
    {
        if (winPanel == null) return;
        bool opening = !winPanel.activeSelf;
        winPanel.SetActive(true);
        winPanel.transform.SetAsLastSibling();
        if (opening && winPanel.transform is RectTransform celebrationOrigin)
        {
            StartCoroutine(OceanSpriteBurst.Play(celebrationOrigin, rescueBubbleSprite, 116f, .64f,
                .42f, .9f, new Vector2(-182f, 150f), new Color(1f, 1f, 1f, .7f)));
            StartCoroutine(OceanSpriteBurst.Play(celebrationOrigin, rescueSparkleSprite, 134f, .54f,
                .25f, .84f, new Vector2(199f, 135f), Color.white));
        }

        AudioManager.Instance?.PlayWin();

        if (nextLevelBtn != null && nextLevelBtn.GetComponent<UIGlowPulse>() == null)
        {
            nextLevelBtn.gameObject.AddComponent<UIGlowPulse>();
        }

        UpdateStarDisplay(_cachedStars);

        // Celebratory particles & bubbles on Win Panel
        RewardPresentationController.Instance?.SpawnCelebratoryConfetti(winPanel.transform, 14);

        int worldIndex = SaveManager.GetSelectedWorld();
        int levelIndex = SaveManager.GetSelectedLevel();
        WorldConfig activeWorldCfg = WorldConfig.GetConfig(worldIndex);
        bool isWorldFinalLevel = (levelIndex >= activeWorldCfg.totalLevels - 1);
        bool isCampaignComplete = (worldIndex >= WorldConfig.TOTAL_WORLDS - 1 && isWorldFinalLevel);

        if (nextLevelBtn != null)
        {
            var nextBtnLabel = nextLevelBtn.GetComponentInChildren<TextMeshProUGUI>(true);
            if (nextBtnLabel != null)
            {
                if (isCampaignComplete)
                    nextBtnLabel.text = "Finish";
                else if (isWorldFinalLevel && worldIndex + 1 < WorldConfig.TOTAL_WORLDS)
                    nextBtnLabel.text = "Next World";
                else
                    nextBtnLabel.text = "Next Level";
            }
        }

        if (winMovesText != null)
        {
            string starLabel = _cachedStars == 1 ? "1 Star" : $"{_cachedStars} Stars";
            if (isCampaignComplete)
            {
                winMovesText.text = $"CAMPAIGN COMPLETE! All Worlds & 36 Levels Cleared!\nSolved in {_cachedMoves} moves! ({starLabel})\n{_cachedRewardBreakdown.TrimEnd()}";
            }
            else if (isWorldFinalLevel && worldIndex + 1 < WorldConfig.TOTAL_WORLDS)
            {
                string nextWorldName = WorldConfig.GetConfig(worldIndex + 1).displayName;
                winMovesText.text = $"{nextWorldName} Unlocked!\nSolved in {_cachedMoves} moves! ({starLabel})\n{_cachedRewardBreakdown.TrimEnd()}";
            }
            else
            {
                winMovesText.text = $"Solved in {_cachedMoves} moves! ({starLabel})\n{_cachedRewardBreakdown.TrimEnd()}";
            }
        }
    }

    private void TriggerFlyingRewards(int fromCoins, int toCoins, int fromGems, int toGems, int coinsAmount, int gemsAmount, Vector3 spawnWorldPos)
    {
        Canvas canvas = GetComponentInParent<Canvas>() ?? FindObjectOfType<Canvas>();
        if (canvas == null)
        {
            UpdateCurrencyDisplay();
            return;
        }

        RectTransform coinBadgeTarget = coinText != null 
            ? (coinText.transform.parent as RectTransform ?? coinText.rectTransform) 
            : null;

        RectTransform gemBadgeTarget = gemText != null 
            ? (gemText.transform.parent as RectTransform ?? gemText.rectTransform) 
            : null;

        if (coinsAmount > 0 && coinBadgeTarget != null)
        {
            RewardPresentationController.Instance?.PlayFlyingCurrency(
                spawnWorldPos,
                coinBadgeTarget,
                coinsAmount,
                RewardPresentationController.CurrencyType.Coin,
                canvas,
                null,
                () => {
                    RewardPresentationController.Instance?.AnimateCounter(coinText, fromCoins, toCoins, 0.45f, "", "", UpdateCurrencyDisplay);
                }
            );
        }
        else
        {
            if (coinText != null) coinText.text = toCoins.ToString();
        }

        if (gemsAmount > 0 && gemBadgeTarget != null)
        {
            RewardPresentationController.Instance?.PlayFlyingCurrency(
                spawnWorldPos,
                gemBadgeTarget,
                gemsAmount,
                RewardPresentationController.CurrencyType.Gem,
                canvas,
                null,
                () => {
                    RewardPresentationController.Instance?.AnimateCounter(gemText, fromGems, toGems, 0.45f, "", "", UpdateCurrencyDisplay);
                }
            );
        }
        else
        {
            if (gemText != null) gemText.text = toGems.ToString();
        }
    }

    public void ShowFailPanel()
    {
        if (failPanel == null) return;
        _isTransitioning = false;
        _panelHiddenForEnergy = null;
        HideOutOfEnergyRetryPopup();
        failPanel.SetActive(true);
        failPanel.transform.SetAsLastSibling();

        var cg = failPanel.GetComponent<CanvasGroup>();
        if (cg != null)
        {
            cg.interactable = true;
            cg.blocksRaycasts = true;
        }

        if (retryBtn != null)
        {
            retryBtn.interactable = true;
            UIInputGuard.BindButtonSingle(retryBtn, this, nameof(OnRestartClicked), OnRestartClicked);
        }
        if (menuBtn != null)
        {
            menuBtn.interactable = true;
            UIInputGuard.BindButtonSingle(menuBtn, this, nameof(OnMenuClicked), OnMenuClicked);
        }

        AudioManager.Instance?.PlayFail();

        if (retryBtn != null && retryBtn.GetComponent<UIGlowPulse>() == null)
        {
            retryBtn.gameObject.AddComponent<UIGlowPulse>();
        }

        // Preserve user's Scene/Inspector configuration for failReasonText (do not wipe or hide it)

        if (undoButton != null)
            undoButton.interactable = false;
    }

    public int CalculateStars(int moves)
    {
        int levelIndex = SaveManager.GetSelectedLevel();
        int worldIndex = SaveManager.GetSelectedWorld();
        LevelData ld = LevelData.LoadLevel(worldIndex, levelIndex);
        if (ld != null && ld.targetMovesFor3Stars > 0)
        {
            if (moves <= ld.targetMovesFor3Stars) return 3;
            if (moves <= ld.maxMoves) return 2;
            return 1;
        }

        if (moves <= 10) return 3;
        if (moves <= 20) return 2;
        return 1;
    }

    public Sprite GetGoldStarSprite()
    {
        if (goldStarSprite != null) return goldStarSprite;
        var s = Resources.Load<Sprite>("Sprites/icon_star_gold") ?? Resources.Load<Sprite>("icon_star_gold");
        if (s != null) return s;
        var all = Resources.LoadAll<Sprite>("Sprites/icon_star_gold");
        if (all != null && all.Length > 0)
        {
            Sprite best = all[0];
            foreach (var sp in all) { if (sp.rect.width > best.rect.width) best = sp; }
            return best;
        }
        return null;
    }

    public Sprite GetSilverStarSprite()
    {
        if (silverStarSprite != null) return silverStarSprite;
        var s = Resources.Load<Sprite>("Sprites/icon_star_silver") ?? Resources.Load<Sprite>("icon_star_silver");
        if (s != null) return s;
        var all = Resources.LoadAll<Sprite>("Sprites/icon_star_silver");
        if (all != null && all.Length > 0) return all[0];
        return null;
    }

    private void SetupStarDisplayIfMissing()
    {
        if (winPanel == null) return;
        if (starImages != null && starImages.Length > 0 && starImages[0] != null) return;

        var existingStars = winPanel.transform.Find("StarsContainer");
        if (existingStars == null)
        {
            var starsObj = new GameObject("StarsContainer", typeof(RectTransform));
            starsObj.transform.SetParent(winPanel.transform, false);
            var rt = starsObj.GetComponent<RectTransform>();
            rt.anchoredPosition = new Vector2(0, 220);
            rt.sizeDelta = new Vector2(240, 80);

            Sprite goldStar = GetGoldStarSprite();
            Sprite silverStar = GetSilverStarSprite();

            starImages = new Image[3];
            Vector2[] positions = new Vector2[] { new Vector2(-75, -5), new Vector2(0, 10), new Vector2(75, -5) };
            float[] sizes = new float[] { 64f, 78f, 64f };

            for (int i = 0; i < 3; i++)
            {
                var sObj = new GameObject($"Star_{i}", typeof(RectTransform), typeof(CanvasRenderer), typeof(Image));
                sObj.transform.SetParent(starsObj.transform, false);
                var sRt = sObj.GetComponent<RectTransform>();
                sRt.anchoredPosition = positions[i];
                sRt.sizeDelta = new Vector2(sizes[i], sizes[i]);

                var sImg = sObj.GetComponent<Image>();
                sImg.sprite = silverStar != null ? silverStar : goldStar;
                sImg.preserveAspect = true;
                sImg.color = new Color(0.6f, 0.6f, 0.65f, 0.85f);
                starImages[i] = sImg;
            }
        }
        else
        {
            var imgs = existingStars.GetComponentsInChildren<Image>(true);
            if (imgs != null)
            {
                starImages = System.Array.FindAll(imgs, img => img.gameObject != existingStars.gameObject);
            }
        }
    }

    private void UpdateStarDisplay(int stars)
    {
        SetupStarDisplayIfMissing();
        if (starImages == null) return;

        Sprite goldStar = GetGoldStarSprite();
        Sprite silverStar = GetSilverStarSprite();

        for (int i = 0; i < starImages.Length; i++)
        {
            if (starImages[i] == null) continue;
            starImages[i].preserveAspect = true;
            bool earned = i < stars;
            if (earned && goldStar != null)
            {
                starImages[i].sprite = goldStar;
                starImages[i].color = Color.white;
            }
            else if (silverStar != null)
            {
                starImages[i].sprite = silverStar;
                starImages[i].color = earned ? Color.white : new Color(0.6f, 0.6f, 0.65f, 0.85f);
            }
            else
            {
                starImages[i].color = earned ? new Color(1f, 0.88f, 0.2f, 1f) : new Color(0.35f, 0.35f, 0.4f, 0.8f);
            }
        }
    }

    public void OnPauseClicked()
    {
        if (_isPaused ||
            (winPanel != null && winPanel.activeSelf) ||
            (failPanel != null && failPanel.activeSelf) ||
            (rewardPanel != null && rewardPanel.activeSelf) ||
            (_retryEnergyDialog != null && _retryEnergyDialog.activeSelf))
        {
            return;
        }

        _isPaused = true;
        if (pausePanel != null)
        {
            pausePanel.SetActive(true);
            pausePanel.transform.SetAsLastSibling();
            var cg = pausePanel.GetComponent<CanvasGroup>();
            if (cg != null)
            {
                cg.alpha = 1f;
                cg.interactable = true;
                cg.blocksRaycasts = true;
            }
            if (pausePanel.GetComponentInChildren<UIPopupAnimator>(true) == null)
            {
                var transition = pausePanel.GetComponent<UIPanelTransition>() ?? pausePanel.AddComponent<UIPanelTransition>();
                transition.PlayOpen();
            }
        }
        Time.timeScale = 0f;
        AudioManager.Instance?.PlayButtonClick();
        Debug.Log($"[GameplayHUD] Pause opened. _isPaused={_isPaused}, Time.timeScale={Time.timeScale}");
    }

    public void OnResumeClicked()
    {
        if (!_isPaused) return;

        _isPaused = false;
        Time.timeScale = 1f;
        AudioManager.Instance?.PlayButtonClick();

        if (pausePanel != null)
        {
            var transition = pausePanel.GetComponent<UIPanelTransition>();
            if (transition != null)
            {
                transition.PlayClose();
            }
            else
            {
                pausePanel.SetActive(false);
            }
        }
        Debug.Log("[GameplayHUD] Game Resumed.");
    }

    public void OnPauseSettingsClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        var canvas = GetComponentInParent<Canvas>() ?? FindObjectOfType<Canvas>();
        if (canvas != null)
        {
            var sett = canvas.transform.Find("SettingsPanel");
            if (sett != null)
            {
                sett.gameObject.SetActive(true);
                sett.SetAsLastSibling();
            }
        }
    }

    public void OnUndoClicked()
    {
        if (Time.timeScale == 0f || IsAnyBlockingPanelOpen()) return;
        if (MoveManager.Instance != null && MoveManager.Instance.CanUndo)
        {
            MoveManager.Instance.Undo();
            PowerUpDockUI.Instance?.GetComponent<PowerUpPanelVisuals>()?.PlayUndoEffect();
        }
    }

    public void OnRestartClicked()
    {
        if (_isTransitioning) return;
        if (_retryEnergyDialog != null && _retryEnergyDialog.activeSelf) return;
        Time.timeScale = 1f;
        _isPaused = false;
        if (pausePanel != null) pausePanel.SetActive(false);
        AudioManager.Instance?.PlayButtonClick();
        int levelIndex = SaveManager.GetSelectedLevel();

        // If retrying from Fail panel (or after InsufficientEnergyDialog closed), check and consume energy
        if ((failPanel != null && failPanel.activeSelf) || (winPanel != null && winPanel.activeSelf) || _panelHiddenForEnergy != null)
        {
            if (EnergyManager.Instance != null && !EnergyManager.Instance.HasEnoughEnergy(EnergyManager.ENERGY_COST_PER_LEVEL))
            {
                _retryPopupFromNextLevel = false;
                ShowOutOfEnergyRetryPopup();
                return;
            }
            EnergyManager.Instance?.ConsumeEnergy(EnergyManager.ENERGY_COST_PER_LEVEL);
        }

        HideOutOfEnergyRetryPopup();

        _isTransitioning = true;
        if (retryBtn != null) retryBtn.interactable = false;
        if (restartButton != null) restartButton.interactable = false;
        if (pauseRestartBtn != null) pauseRestartBtn.interactable = false;

        MoveManager.Instance?.ResetForLevel(levelIndex);
        SceneLoader.LoadScene(UnityEngine.SceneManagement.SceneManager.GetActiveScene().name);
    }

    public void OnMenuClicked()
    {
        if (_isTransitioning) return;
        if (_isPaused && exitConfirmationPopup != null)
        {
            AudioManager.Instance?.PlayButtonClick();
            if (pausePanel != null) pausePanel.SetActive(false);
            exitConfirmationPopup.Open(
                onKeepPlaying: OnResumeClicked,
                onConfirmExit: ConfirmLeaveToMenu,
                onCloseOnly: () =>
                {
                    if (pausePanel != null) pausePanel.SetActive(true);
                });
            return;
        }
        ConfirmLeaveToMenu();
    }

    private void ConfirmLeaveToMenu()
    {
        if (_isTransitioning) return;
        _isTransitioning = true;
        Time.timeScale = 1f;
        _isPaused = false;
        if (pausePanel != null) pausePanel.SetActive(false);
        if (menuBtn != null) menuBtn.interactable = false;
        if (mainMenuBtnWin != null) mainMenuBtnWin.interactable = false;
        if (pauseMenuBtn != null) pauseMenuBtn.interactable = false;

        AudioManager.Instance?.PlayButtonClick();
        SceneLoader.LoadScene(SceneLoader.LEVEL_SELECT);
    }

    public void OnNextLevelClicked()
    {
        if (_isTransitioning) return;
        Time.timeScale = 1f;
        int worldIndex = SaveManager.GetSelectedWorld();
        int levelIndex = SaveManager.GetSelectedLevel();
        int nextLevel = levelIndex + 1;

        if (nextLevel < 12)
        {
            // Energy check — show InsufficientEnergyDialog when energy < 5
            if (EnergyManager.Instance != null && !EnergyManager.Instance.HasEnoughEnergy(EnergyManager.ENERGY_COST_PER_LEVEL))
            {
                _retryPopupFromNextLevel = true;
                ShowOutOfEnergyRetryPopup();
                return;
            }

            _isTransitioning = true;
            if (nextLevelBtn != null) nextLevelBtn.interactable = false;

            EnergyManager.Instance?.ConsumeEnergy(EnergyManager.ENERGY_COST_PER_LEVEL);

            SaveManager.UnlockLevel(worldIndex, nextLevel);
            SaveManager.SetSelectedLevel(nextLevel);
            MoveManager.Instance?.ResetForLevel(nextLevel);
            SceneLoader.LoadScene("GameplayScene");
        }
        else
        {
            // Completed world's 12th level -> Transition to next world only if all 12 levels are completed & next world unlocked
            int nextWorld = worldIndex + 1;
            if (nextWorld < WorldConfig.TOTAL_WORLDS && SaveManager.AreAllLevelsCompleted(worldIndex))
            {
                SaveManager.UnlockWorld(nextWorld);
                SaveManager.UnlockLevel(nextWorld, 0);
                SaveManager.SetSelectedWorld(nextWorld);
                SaveManager.SetSelectedLevel(0);
            }
            else if (nextWorld >= WorldConfig.TOTAL_WORLDS && SaveManager.AreAllLevelsCompleted(worldIndex))
            {
                // All worlds completed; mark campaign completed and keep current selection
                SaveManager.SetGameCompleted(true);
                SaveManager.SetSelectedWorld(worldIndex);
                SaveManager.SetSelectedLevel(levelIndex);
            }

            _isTransitioning = true;
            if (nextLevelBtn != null) nextLevelBtn.interactable = false;

            SceneLoader.LoadScene(SceneLoader.LEVEL_SELECT);
        }
    }

    private GameObject _panelHiddenForEnergy = null;

    private void ShowOutOfEnergyRetryPopup()
    {
        EnsureOutOfEnergyRetryDialogReferences();
        if (_retryEnergyDialog == null)
        {
            CreateOutOfEnergyRetryPopup();
        }
        if (_retryEnergyDialog == null) return;

        // Hide Fail/Win panel while InsufficientEnergyDialog is visible so both never overlap
        _panelHiddenForEnergy = null;
        if (failPanel != null && failPanel.activeSelf)
        {
            _panelHiddenForEnergy = failPanel;
            failPanel.SetActive(false);
        }
        else if (winPanel != null && winPanel.activeSelf)
        {
            _panelHiddenForEnergy = winPanel;
            winPanel.SetActive(false);
        }

        _retryNotEnoughCoins = false;
        if (_retryEnergyRefillBtn != null)
        {
            _retryEnergyRefillBtn.onClick.RemoveAllListeners();
            _retryEnergyRefillBtn.onClick.AddListener(OnOutOfEnergyRetryRefillClicked);
        }
        if (_retryEnergyCloseBtn != null)
        {
            _retryEnergyCloseBtn.onClick.RemoveAllListeners();
            _retryEnergyCloseBtn.onClick.AddListener(() =>
            {
                AudioManager.Instance?.PlayButtonClick();
                HideOutOfEnergyRetryPopup(restorePreviousPanel: true);
            });
        }
        if (_retryEnergyHeaderCloseBtn != null)
        {
            _retryEnergyHeaderCloseBtn.onClick.RemoveAllListeners();
            _retryEnergyHeaderCloseBtn.onClick.AddListener(() =>
            {
                AudioManager.Instance?.PlayButtonClick();
                HideOutOfEnergyRetryPopup(restorePreviousPanel: true);
            });
        }

        _retryEnergyDialog.SetActive(true);
        _retryEnergyDialog.transform.SetAsLastSibling();
        UpdateOutOfEnergyRetryText();

        if (_retryEnergyTimerCoroutine != null) StopCoroutine(_retryEnergyTimerCoroutine);
        _retryEnergyTimerCoroutine = StartCoroutine(OutOfEnergyRetryTimerRoutine());
    }

    private void EnsureOutOfEnergyRetryDialogReferences()
    {
        if (_retryEnergyDialog == null)
        {
            var hudObj = GameObject.Find("HUD_Canvas");
            if (hudObj != null)
            {
                var tr = hudObj.transform.Find("InsufficientEnergyDialog");
                if (tr == null)
                {
                    foreach (var child in hudObj.GetComponentsInChildren<Transform>(true))
                    {
                        if (child.name == "InsufficientEnergyDialog") { tr = child; break; }
                    }
                }
                if (tr != null) _retryEnergyDialog = tr.gameObject;
            }
            if (_retryEnergyDialog == null)
            {
                Canvas canvas = failPanel != null ? failPanel.GetComponentInParent<Canvas>() : FindObjectOfType<Canvas>();
                if (canvas != null)
                {
                    var tr = canvas.transform.Find("InsufficientEnergyDialog");
                    if (tr == null)
                    {
                        foreach (var child in canvas.GetComponentsInChildren<Transform>(true))
                        {
                            if (child.name == "InsufficientEnergyDialog") { tr = child; break; }
                        }
                    }
                    if (tr != null) _retryEnergyDialog = tr.gameObject;
                }
            }
        }

        if (_retryEnergyDialog != null)
        {
            if (_retryEnergyRequiredText == null)
                _retryEnergyRequiredText = _retryEnergyDialog.transform.Find("DialogCard/InfoContainer/RequiredValue")?.GetComponent<TextMeshProUGUI>();
            if (_retryEnergyCurrentText == null)
                _retryEnergyCurrentText = _retryEnergyDialog.transform.Find("DialogCard/InfoContainer/CurrentValue")?.GetComponent<TextMeshProUGUI>();
            if (_retryEnergyRechargeText == null)
                _retryEnergyRechargeText = _retryEnergyDialog.transform.Find("DialogCard/InfoContainer/RechargeValue")?.GetComponent<TextMeshProUGUI>();
            if (_retryEnergyStatusText == null)
                _retryEnergyStatusText = _retryEnergyDialog.transform.Find("DialogCard/StatusNoticeText")?.GetComponent<TextMeshProUGUI>();
            if (_retryEnergyStatusText != null && !_hasCachedRetryStatusStyle)
            {
                _cachedRetryStatusColor = _retryEnergyStatusText.color;
                if (!string.IsNullOrEmpty(_retryEnergyStatusText.text))
                    _cachedRetryStatusText = _retryEnergyStatusText.text;
                _hasCachedRetryStatusStyle = true;
            }
            if (_retryEnergyRefillBtn == null)
                _retryEnergyRefillBtn = _retryEnergyDialog.transform.Find("DialogCard/RefillButton")?.GetComponent<Button>();
            if (_retryEnergyCloseBtn == null)
                _retryEnergyCloseBtn = _retryEnergyDialog.transform.Find("DialogCard/CloseButton")?.GetComponent<Button>();
            if (_retryEnergyHeaderCloseBtn == null)
                _retryEnergyHeaderCloseBtn = _retryEnergyDialog.transform.Find("DialogCard/HeaderCloseBtn")?.GetComponent<Button>();
        }
    }

    private void HideOutOfEnergyRetryPopup(bool restorePreviousPanel = false)
    {
        _retryNotEnoughCoins = false;
        if (_retryEnergyTimerCoroutine != null)
        {
            StopCoroutine(_retryEnergyTimerCoroutine);
            _retryEnergyTimerCoroutine = null;
        }
        if (_retryEnergyDialog != null)
        {
            _retryEnergyDialog.SetActive(false);
        }
        if (restorePreviousPanel && _panelHiddenForEnergy != null)
        {
            _panelHiddenForEnergy.SetActive(true);
            _panelHiddenForEnergy.transform.SetAsLastSibling();
        }
        _panelHiddenForEnergy = null;
    }

    private void UpdateOutOfEnergyRetryText()
    {
        int cur = EnergyManager.Instance != null ? EnergyManager.Instance.CurrentEnergy : 0;
        string timer = EnergyManager.Instance != null ? EnergyManager.Instance.GetFormattedTimer() : "Full";

        if (_retryEnergyRequiredText != null)
            _retryEnergyRequiredText.text = $"{EnergyManager.ENERGY_COST_PER_LEVEL} Energy";

        if (_retryEnergyCurrentText != null)
        {
            _retryEnergyCurrentText.text = $"{cur} / {EnergyManager.MAX_ENERGY}";
            _retryEnergyCurrentText.color = cur < EnergyManager.ENERGY_COST_PER_LEVEL
                ? new Color(1f, 0.45f, 0.45f)
                : new Color(0.45f, 1f, 0.55f);
        }

        if (_retryEnergyRechargeText != null)
        {
            _retryEnergyRechargeText.text = string.IsNullOrEmpty(timer) ? "Full" : timer;
        }

        if (_retryEnergyStatusText != null)
        {
            if (_retryEnergyRequiredText != null)
            {
                if (_retryNotEnoughCoins)
                {
                    _retryEnergyStatusText.color = new Color(1f, 0.48f, 0.48f, 1f);
                    _retryEnergyStatusText.text = "Not enough Coins! Need 50 Coins.";
                }
                else
                {
                    _retryEnergyStatusText.color = _cachedRetryStatusColor;
                    _retryEnergyStatusText.text = _cachedRetryStatusText;
                }
            }
            else
            {
                if (_retryNotEnoughCoins)
                {
                    _retryEnergyStatusText.color = new Color(1f, 0.48f, 0.48f, 1f);
                    _retryEnergyStatusText.text =
                        $"Not enough Coins! Need 50 Coins.\n" +
                        $"Current Energy: {cur} / {EnergyManager.MAX_ENERGY}\n" +
                        $"Next Recharge: {timer}";
                }
                else
                {
                    _retryEnergyStatusText.color = new Color(0.92f, 0.97f, 1f, 1f);
                    _retryEnergyStatusText.text =
                        $"Need {EnergyManager.ENERGY_COST_PER_LEVEL} Energy to retry!\n" +
                        $"Current Energy: {cur} / {EnergyManager.MAX_ENERGY}\n" +
                        $"Next Recharge: {timer}";
                }
            }
        }
    }

    private System.Collections.IEnumerator OutOfEnergyRetryTimerRoutine()
    {
        while (_retryEnergyDialog != null && _retryEnergyDialog.activeSelf)
        {
            UpdateOutOfEnergyRetryText();
            if (EnergyManager.Instance != null && EnergyManager.Instance.HasEnoughEnergy(EnergyManager.ENERGY_COST_PER_LEVEL))
            {
                yield break;
            }
            yield return new WaitForSecondsRealtime(0.5f);
        }
    }

    private bool _retryPopupFromNextLevel = false;

    private void OnOutOfEnergyRetryRefillClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        if (SaveManager.SpendCoins(50))
        {
            EnergyManager.Instance?.AddEnergy(5);
            UpdateCurrencyDisplay();
            bool fromNext = _retryPopupFromNextLevel;
            _retryPopupFromNextLevel = false;
            var prevPanel = _panelHiddenForEnergy;
            HideOutOfEnergyRetryPopup();
            _panelHiddenForEnergy = prevPanel;
            if (EnergyManager.Instance == null || EnergyManager.Instance.HasEnoughEnergy(EnergyManager.ENERGY_COST_PER_LEVEL))
            {
                if (fromNext)
                    OnNextLevelClicked();
                else
                    OnRestartClicked();
            }
        }
        else if (_retryEnergyStatusText != null)
        {
            _retryNotEnoughCoins = true;
            UpdateOutOfEnergyRetryText();
        }
    }

    private void CreateOutOfEnergyRetryPopup()
    {
        Canvas canvas = failPanel != null ? failPanel.GetComponentInParent<Canvas>() : FindObjectOfType<Canvas>();
        if (canvas == null) return;

        _retryEnergyDialog = new GameObject("OutOfEnergyRetryDialog");
        _retryEnergyDialog.transform.SetParent(canvas.transform, false);
        var rootRT = _retryEnergyDialog.AddComponent<RectTransform>();
        rootRT.anchorMin = Vector2.zero;
        rootRT.anchorMax = Vector2.one;
        rootRT.offsetMin = Vector2.zero;
        rootRT.offsetMax = Vector2.zero;

        var backdrop = _retryEnergyDialog.AddComponent<Image>();
        backdrop.color = new Color(0.015f, 0.045f, 0.11f, 0.86f);
        backdrop.raycastTarget = true;

        var cardGO = new GameObject("Card");
        cardGO.transform.SetParent(_retryEnergyDialog.transform, false);
        var cardRT = cardGO.AddComponent<RectTransform>();
        cardRT.anchorMin = new Vector2(0.5f, 0.5f);
        cardRT.anchorMax = new Vector2(0.5f, 0.5f);
        cardRT.sizeDelta = new Vector2(760f, 460f);
        cardRT.anchoredPosition = Vector2.zero;

        var cardImg = cardGO.AddComponent<Image>();
        cardImg.color = new Color(0.04f, 0.16f, 0.34f, 0.98f);
        var cardOutline = cardGO.AddComponent<Outline>();
        cardOutline.effectColor = new Color(0.28f, 0.78f, 1f, 0.90f);
        cardOutline.effectDistance = new Vector2(3f, -3f);

        var titleGO = new GameObject("TitleText");
        titleGO.transform.SetParent(cardGO.transform, false);
        var titleRT = titleGO.AddComponent<RectTransform>();
        titleRT.anchorMin = new Vector2(0.08f, 0.72f);
        titleRT.anchorMax = new Vector2(0.92f, 0.93f);
        titleRT.offsetMin = Vector2.zero;
        titleRT.offsetMax = Vector2.zero;
        var titleTMP = titleGO.AddComponent<TextMeshProUGUI>();
        titleTMP.text = "Out of Energy!";
        titleTMP.alignment = TextAlignmentOptions.Center;
        titleTMP.fontSize = 40;
        titleTMP.fontStyle = FontStyles.Bold;
        titleTMP.color = new Color(1f, 0.86f, 0.30f, 1f);

        var bodyGO = new GameObject("StatusText");
        bodyGO.transform.SetParent(cardGO.transform, false);
        var bodyRT = bodyGO.AddComponent<RectTransform>();
        bodyRT.anchorMin = new Vector2(0.08f, 0.32f);
        bodyRT.anchorMax = new Vector2(0.92f, 0.70f);
        bodyRT.offsetMin = Vector2.zero;
        bodyRT.offsetMax = Vector2.zero;
        _retryEnergyStatusText = bodyGO.AddComponent<TextMeshProUGUI>();
        _retryEnergyStatusText.alignment = TextAlignmentOptions.Center;
        _retryEnergyStatusText.fontSize = 27;
        _retryEnergyStatusText.enableWordWrapping = true;
        _retryEnergyStatusText.color = new Color(0.92f, 0.97f, 1f, 1f);

        var refillBtnGO = new GameObject("RefillButton");
        refillBtnGO.transform.SetParent(cardGO.transform, false);
        var refillRT = refillBtnGO.AddComponent<RectTransform>();
        refillRT.anchorMin = new Vector2(0.08f, 0.08f);
        refillRT.anchorMax = new Vector2(0.56f, 0.25f);
        refillRT.offsetMin = Vector2.zero;
        refillRT.offsetMax = Vector2.zero;
        var refillImg = refillBtnGO.AddComponent<Image>();
        refillImg.color = new Color(0.14f, 0.64f, 0.32f, 1f);
        var refillBtn = refillBtnGO.AddComponent<Button>();
        var refillTxtGO = new GameObject("Label");
        refillTxtGO.transform.SetParent(refillBtnGO.transform, false);
        var refillTxtRT = refillTxtGO.AddComponent<RectTransform>();
        refillTxtRT.anchorMin = Vector2.zero;
        refillTxtRT.anchorMax = Vector2.one;
        refillTxtRT.offsetMin = Vector2.zero;
        refillTxtRT.offsetMax = Vector2.zero;
        var refillTMP = refillTxtGO.AddComponent<TextMeshProUGUI>();
        refillTMP.text = "+5 Energy (50 Coins)";
        refillTMP.alignment = TextAlignmentOptions.Center;
        refillTMP.fontSize = 24;
        refillTMP.fontStyle = FontStyles.Bold;
        refillTMP.color = Color.white;
        refillBtn.onClick.AddListener(OnOutOfEnergyRetryRefillClicked);

        var closeBtnGO = new GameObject("CloseButton");
        closeBtnGO.transform.SetParent(cardGO.transform, false);
        var closeRT = closeBtnGO.AddComponent<RectTransform>();
        closeRT.anchorMin = new Vector2(0.60f, 0.08f);
        closeRT.anchorMax = new Vector2(0.92f, 0.25f);
        closeRT.offsetMin = Vector2.zero;
        closeRT.offsetMax = Vector2.zero;
        var closeImg = closeBtnGO.AddComponent<Image>();
        closeImg.color = new Color(0.18f, 0.44f, 0.74f, 1f);
        var closeBtn = closeBtnGO.AddComponent<Button>();
        var closeTxtGO = new GameObject("Label");
        closeTxtGO.transform.SetParent(closeBtnGO.transform, false);
        var closeTxtRT = closeTxtGO.AddComponent<RectTransform>();
        closeTxtRT.anchorMin = Vector2.zero;
        closeTxtRT.anchorMax = Vector2.one;
        closeTxtRT.offsetMin = Vector2.zero;
        closeTxtRT.offsetMax = Vector2.zero;
        var closeTMP = closeTxtGO.AddComponent<TextMeshProUGUI>();
        closeTMP.text = "Close";
        closeTMP.alignment = TextAlignmentOptions.Center;
        closeTMP.fontSize = 24;
        closeTMP.fontStyle = FontStyles.Bold;
        closeTMP.color = Color.white;
        closeBtn.onClick.AddListener(() =>
        {
            AudioManager.Instance?.PlayButtonClick();
            HideOutOfEnergyRetryPopup();
        });
    }
}
