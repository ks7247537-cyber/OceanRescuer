using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Manages the Level Selection screen.
/// Reads the selected world from SaveManager, populates LevelButtons, and
/// handles level selection and navigation.
/// </summary>
public class LevelSelectionManager : MonoBehaviour
{
    [Header("Configuration")]
    [SerializeField] private int worldIndex = 0;

    [Header("Level Buttons")]
    [SerializeField] private LevelButton[] levelButtons;

    [Header("UI")]
    [SerializeField] private TextMeshProUGUI worldTitleText;
    [SerializeField] private TextMeshProUGUI energyText;
    [SerializeField] private TextMeshProUGUI energyTimerText;

    [Header("Navigation")]
    [SerializeField] private UnityEngine.UI.Button backButton;

    [Header("World Header & Switch (Manual Control)")]
    [Tooltip("If TRUE, LevelSelectionManager will NOT overwrite your WorldNavigationHeader text, font, color, or position! You have 100% manual control in the Scene and Inspector.")]
    [SerializeField] private bool manualHeaderControl = true;

    [Tooltip("If TRUE, LevelSelectionManager will NOT overwrite your WorldSwitchBtn text, sprite, or color! You have 100% manual control in the Scene and Inspector.")]
    [SerializeField] private bool manualSwitchButtonControl = true;

    [Tooltip("Check if you want to completely hide the yellow header text.")]
    [SerializeField] private bool hideWorldHeader = false;

    [Tooltip("Check if you want to completely hide the top-right world switch button.")]
    [SerializeField] private bool hideWorldSwitchButton = false;

    [Header("World Header & Switch UI References")]
    [SerializeField] private GameObject worldNavigationHeader;
    [SerializeField] private Image worldBannerImage;
    [SerializeField] private Sprite[] worldBannerSprites;
    [SerializeField] private TextMeshProUGUI worldNameText;
    [SerializeField] private UnityEngine.UI.Button worldSwitchBtn;
    [SerializeField] private TextMeshProUGUI worldSwitchBtnText;

    [Header("Insufficient Energy Dialog UI (Editable)")]
    [SerializeField] private GameObject energyDialogObject;
    [SerializeField] private TextMeshProUGUI energyRequiredValueText;
    [SerializeField] private TextMeshProUGUI energyCurrentValueText;
    [SerializeField] private TextMeshProUGUI energyTimerCountdownText;
    [SerializeField] private TextMeshProUGUI energyStatusNoticeText;
    [SerializeField] private UnityEngine.UI.Button energyRefillButton;
    [SerializeField] private UnityEngine.UI.Button energyCloseButton;
    [SerializeField] private UnityEngine.UI.Button energyHeaderCloseButton;

    private static readonly string[] WORLD_NAMES = { "Coral Reef", "Deep Ocean", "Lost City" };
    private Coroutine _energyCountdownCoroutine;
    private bool _hasStarted = false;

    private void Start()
    {
        SaveManager.EnsureInitialized();
        worldIndex = Mathf.Clamp(SaveManager.GetSelectedWorld(), 0, WorldConfig.TOTAL_WORLDS - 1);
        if (!SaveManager.IsWorldUnlocked(worldIndex))
        {
            worldIndex = 0;
            SaveManager.SetSelectedWorld(0);
        }

        WorldConfig config = WorldConfig.GetConfig(worldIndex);

        if (worldTitleText != null)
        {
            worldTitleText.gameObject.SetActive(true);
            worldTitleText.text = config.displayName;
        }

        UIInputGuard.BindButtonSingle(backButton, this, nameof(OnBackClicked), OnBackClicked);

        // Apply world-specific background in Level Selection
        var canvas = GetLocalCanvas();
        if (canvas != null)
        {
            var uiBg = canvas.transform.Find("Background")?.GetComponent<Image>();
            if (uiBg != null)
            {
                Sprite bgSprite = config.backgroundSprite 
                    ?? Resources.Load<Sprite>(WorldConfig.GetDefaultBackgroundPath(worldIndex));
                if (bgSprite != null)
                {
                    uiBg.sprite = bgSprite;
                    uiBg.color = Color.white;
                }
            }
        }

        SetupWorldNavigation();
        SetupEnergyDisplay();
        PopulateLevelButtons();
        AudioManager.Instance?.PlayMenuMusic();

        // Environment effects strictly isolated to configured worlds
        if (config.hasAtmosphereEffects && GetComponent<DeepOceanEnvironment>() == null)
        {
            gameObject.AddComponent<DeepOceanEnvironment>();
        }
        else if (!config.hasAtmosphereEffects)
        {
            var env = GetComponent<DeepOceanEnvironment>();
            if (env != null) Destroy(env);
        }

        if (canvas != null)
        {
            if (canvas.GetComponent<UIBubbleEffect>() == null)
            {
                canvas.gameObject.AddComponent<UIBubbleEffect>();
            }
            UIButtonFeedback.AttachRecursively(canvas.transform);
        }

        EnergyManager.OnEnergyChanged += UpdateEnergyUI;
        UpdateEnergyUI();
        _hasStarted = true;
    }

    private void OnEnable()
    {
        if (_hasStarted)
        {
            worldIndex = Mathf.Clamp(SaveManager.GetSelectedWorld(), 0, WorldConfig.TOTAL_WORLDS - 1);
            if (!SaveManager.IsWorldUnlocked(worldIndex))
            {
                worldIndex = 0;
                SaveManager.SetSelectedWorld(0);
            }
            SetupWorldNavigation();
            PopulateLevelButtons();
            UpdateEnergyUI();
        }
    }

    private GameObject _headerObj;
    private GameObject _switchBtnObj;

    private Canvas GetLocalCanvas()
    {
        var canvases = FindObjectsOfType<Canvas>();
        foreach (var c in canvases)
        {
            if (c.gameObject.scene.name == "LevelSelectionScene" && c.gameObject.name != "FadeCanvas")
                return c;
        }
        return GetComponentInParent<Canvas>();
    }

    private void SetupWorldNavigation()
    {
        var canvas = GetLocalCanvas();
        if (canvas == null) return;

        // Auto-wire references if unassigned
        if (worldNavigationHeader == null)
        {
            var navObj = canvas.transform.Find("WorldNavigationHeader");
            if (navObj != null) worldNavigationHeader = navObj.gameObject;
        }

        if (worldNameText == null && worldNavigationHeader != null)
        {
            worldNameText = worldNavigationHeader.transform.Find("WorldNameText")?.GetComponent<TextMeshProUGUI>() 
                         ?? worldNavigationHeader.GetComponentInChildren<TextMeshProUGUI>();
        }

        if (worldSwitchBtn == null)
        {
            var switchBtnTr = canvas.transform.Find("WorldSwitchBtn");
            if (switchBtnTr != null) worldSwitchBtn = switchBtnTr.GetComponent<UnityEngine.UI.Button>();
        }

        if (worldSwitchBtnText == null && worldSwitchBtn != null)
        {
            worldSwitchBtnText = worldSwitchBtn.transform.Find("Text")?.GetComponent<TextMeshProUGUI>() 
                              ?? worldSwitchBtn.GetComponentInChildren<TextMeshProUGUI>();
        }

        // 1. World Banner Image
        if (worldBannerImage == null && worldNavigationHeader != null)
        {
            worldBannerImage = worldNavigationHeader.GetComponentInChildren<Image>();
        }

        Sprite targetBanner = null;
        if (worldBannerSprites != null && worldIndex >= 0 && worldIndex < worldBannerSprites.Length && worldBannerSprites[worldIndex] != null)
        {
            targetBanner = worldBannerSprites[worldIndex];
        }
        else
        {
            WorldConfig config = WorldConfig.GetConfig(worldIndex);
            if (config != null && config.bannerSprite != null)
            {
                targetBanner = config.bannerSprite;
            }
        }

        if (worldBannerImage != null && targetBanner != null)
        {
            worldBannerImage.sprite = targetBanner;
            worldBannerImage.color = Color.white;
        }

        // 2. World Subtitle / Header
        if (worldNavigationHeader != null)
        {
            if (hideWorldHeader)
            {
                worldNavigationHeader.SetActive(false);
            }
            else
            {
                worldNavigationHeader.SetActive(true);
                // ONLY overwrite text if user turned OFF manualHeaderControl
                if (!manualHeaderControl && worldNameText != null)
                {
                    worldNameText.text = $"[ World {worldIndex + 1}: {WORLD_NAMES[Mathf.Clamp(worldIndex, 0, WORLD_NAMES.Length - 1)]} ]";
                }
            }
        }

        // 3. World Switch Button
        int nextUnlockedWorld = -1;
        for (int step = 1; step < WorldConfig.TOTAL_WORLDS; step++)
        {
            int candidate = (worldIndex + step) % WorldConfig.TOTAL_WORLDS;
            if (SaveManager.IsWorldUnlocked(candidate))
            {
                nextUnlockedWorld = candidate;
                break;
            }
        }

        if (worldSwitchBtn != null)
        {
            if (hideWorldSwitchButton)
            {
                worldSwitchBtn.gameObject.SetActive(false);
            }
            else
            {
                worldSwitchBtn.gameObject.SetActive(true);
                worldSwitchBtn.onClick.RemoveAllListeners();

                if (nextUnlockedWorld != -1)
                {
                    // Update button text to display target destination world
                    if (worldSwitchBtnText != null)
                    {
                        worldSwitchBtnText.text = $"{WorldConfig.GetConfig(nextUnlockedWorld).displayName} >";
                    }

                    int targetWorld = nextUnlockedWorld;
                    worldSwitchBtn.onClick.AddListener(() =>
                    {
                        SaveManager.SetSelectedWorld(targetWorld);
                        SceneLoader.LoadScene(SceneLoader.LEVEL_SELECT);
                    });
                }
                else
                {
                    worldSwitchBtn.onClick.AddListener(OnBackClicked);
                }
            }
        }
    }

    private void OnDestroy()
    {
        if (_energyCountdownCoroutine != null) StopCoroutine(_energyCountdownCoroutine);
        EnergyManager.OnEnergyChanged -= UpdateEnergyUI;
        if (_headerObj != null) Destroy(_headerObj);
        if (_switchBtnObj != null) Destroy(_switchBtnObj);
    }

    private void SetupEnergyDisplay()
    {
        var canvas = FindObjectOfType<Canvas>();
        if (canvas == null) return;
        energyText = EnergyManager.EnsureEnergyBadge(canvas, energyText, null);
        if (energyText != null && energyText.transform.parent != null)
            UISafeAreaHandler.EnsureOnEdge(energyText.transform.parent.gameObject, false, true, true, false);
        if (backButton != null)
            UISafeAreaHandler.EnsureOnEdge(backButton.gameObject, true, false, true, false);
        if (worldNavigationHeader != null)
            UISafeAreaHandler.EnsureOnEdge(worldNavigationHeader, true, true, true, false);
    }

    private void UpdateEnergyUI()
    {
        if (energyText != null && EnergyManager.Instance != null)
        {
            energyText.text = EnergyManager.Instance.GetFormattedBadgeLabel();
        }
    }

    public void OnLevelSelected(int levelIndex)
    {
        // Guard: only proceed if the level is unlocked
        if (!SaveManager.IsLevelUnlocked(worldIndex, levelIndex))
        {
            Debug.Log($"[LevelSelectionManager] Level {levelIndex + 1} of world {worldIndex + 1} is locked.");
            return;
        }

        // Check Energy
        if (EnergyManager.Instance != null && !EnergyManager.Instance.HasEnoughEnergy(EnergyManager.ENERGY_COST_PER_LEVEL))
        {
            ShowInsufficientEnergyPopup();
            return;
        }

        // Consume Energy on valid level entry
        EnergyManager.Instance?.ConsumeEnergy(EnergyManager.ENERGY_COST_PER_LEVEL);

        SaveManager.SetSelectedWorld(worldIndex);
        SaveManager.SetSelectedLevel(levelIndex);
        SceneLoader.LoadScene(SceneLoader.GAMEPLAY);
    }

    private void EnsureEnergyDialogReferences()
    {
        if (energyDialogObject == null)
        {
            var canvas = GetLocalCanvas();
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
                if (tr != null) energyDialogObject = tr.gameObject;
            }
        }

        if (energyDialogObject != null)
        {
            if (energyRequiredValueText == null)
                energyRequiredValueText = energyDialogObject.transform.Find("DialogCard/InfoContainer/RequiredValue")?.GetComponent<TextMeshProUGUI>();
            if (energyCurrentValueText == null)
                energyCurrentValueText = energyDialogObject.transform.Find("DialogCard/InfoContainer/CurrentValue")?.GetComponent<TextMeshProUGUI>();
            if (energyTimerCountdownText == null)
                energyTimerCountdownText = energyDialogObject.transform.Find("DialogCard/InfoContainer/RechargeValue")?.GetComponent<TextMeshProUGUI>();
            if (energyStatusNoticeText == null)
                energyStatusNoticeText = energyDialogObject.transform.Find("DialogCard/StatusNoticeText")?.GetComponent<TextMeshProUGUI>();
            if (energyRefillButton == null)
                energyRefillButton = energyDialogObject.transform.Find("DialogCard/RefillButton")?.GetComponent<UnityEngine.UI.Button>();
            if (energyCloseButton == null)
                energyCloseButton = energyDialogObject.transform.Find("DialogCard/CloseButton")?.GetComponent<UnityEngine.UI.Button>();
            if (energyHeaderCloseButton == null)
                energyHeaderCloseButton = energyDialogObject.transform.Find("DialogCard/HeaderCloseBtn")?.GetComponent<UnityEngine.UI.Button>();
        }
    }

    private void ShowInsufficientEnergyPopup()
    {
        EnsureEnergyDialogReferences();

        if (energyDialogObject == null)
        {
            CreateFallbackEnergyDialog();
            return;
        }

        UpdateEnergyDialogValues();

        if (energyRefillButton != null)
        {
            energyRefillButton.onClick.RemoveAllListeners();
            energyRefillButton.onClick.AddListener(OnEnergyRefillClicked);
        }

        if (energyCloseButton != null)
        {
            energyCloseButton.onClick.RemoveAllListeners();
            energyCloseButton.onClick.AddListener(OnEnergyDialogCloseClicked);
        }

        if (energyHeaderCloseButton != null)
        {
            energyHeaderCloseButton.onClick.RemoveAllListeners();
            energyHeaderCloseButton.onClick.AddListener(OnEnergyDialogCloseClicked);
        }

        energyDialogObject.SetActive(true);
        energyDialogObject.transform.SetAsLastSibling();

        if (_energyCountdownCoroutine != null) StopCoroutine(_energyCountdownCoroutine);
        _energyCountdownCoroutine = StartCoroutine(EnergyDialogCountdownRoutine());
    }

    private void UpdateEnergyDialogValues()
    {
        if (energyRequiredValueText != null)
        {
            energyRequiredValueText.text = $"{EnergyManager.ENERGY_COST_PER_LEVEL} Energy";
        }

        int cur = EnergyManager.Instance != null ? EnergyManager.Instance.CurrentEnergy : 0;
        if (energyCurrentValueText != null)
        {
            energyCurrentValueText.text = $"{cur} / {EnergyManager.MAX_ENERGY}";
            energyCurrentValueText.color = cur < EnergyManager.ENERGY_COST_PER_LEVEL 
                ? new Color(1f, 0.45f, 0.45f) 
                : new Color(0.45f, 1f, 0.55f);
        }

        if (energyTimerCountdownText != null && EnergyManager.Instance != null)
        {
            string timer = EnergyManager.Instance.GetFormattedTimer();
            energyTimerCountdownText.text = string.IsNullOrEmpty(timer)
                ? "Full"
                : (timer.StartsWith("+1") || timer == "Full" ? timer : $"+1 in {timer}");
        }

        if (energyStatusNoticeText != null)
        {
            if (!_hasCachedEnergyStatus)
            {
                _cachedEnergyStatusColor = energyStatusNoticeText.color;
                if (!string.IsNullOrEmpty(energyStatusNoticeText.text))
                    _cachedEnergyStatusText = energyStatusNoticeText.text;
                _hasCachedEnergyStatus = true;
            }
            energyStatusNoticeText.text = _cachedEnergyStatusText;
            energyStatusNoticeText.color = _cachedEnergyStatusColor;
        }
    }

    private bool _hasCachedEnergyStatus = false;
    private Color _cachedEnergyStatusColor = new Color(1f, 0.843f, 0f, 1f);
    private string _cachedEnergyStatusText = "Refill with Coins or in Shop to keep playing!";

    private System.Collections.IEnumerator EnergyDialogCountdownRoutine()
    {
        while (energyDialogObject != null && energyDialogObject.activeSelf)
        {
            if (energyTimerCountdownText != null && EnergyManager.Instance != null)
            {
                string timer = EnergyManager.Instance.GetFormattedTimer();
                energyTimerCountdownText.text = string.IsNullOrEmpty(timer)
                    ? "Full"
                    : (timer.StartsWith("+1") || timer == "Full" ? timer : $"+1 in {timer}");
            }

            if (energyCurrentValueText != null && EnergyManager.Instance != null)
            {
                int cur = EnergyManager.Instance.CurrentEnergy;
                energyCurrentValueText.text = $"{cur} / {EnergyManager.MAX_ENERGY}";
            }

            yield return new WaitForSecondsRealtime(0.5f);
        }
    }

    private void OnEnergyRefillClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        if (SaveManager.SpendCoins(50))
        {
            EnergyManager.Instance?.AddEnergy(5);
            if (_energyCountdownCoroutine != null) StopCoroutine(_energyCountdownCoroutine);
            if (energyDialogObject != null) energyDialogObject.SetActive(false);
            UpdateEnergyUI();
        }
        else
        {
            if (energyStatusNoticeText != null)
            {
                energyStatusNoticeText.text = "Not enough Coins! Need 50 Coins.\nEarn coins by solving puzzles!";
                energyStatusNoticeText.color = new Color(1f, 0.4f, 0.4f);
            }
        }
    }

    private void OnEnergyDialogCloseClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        if (_energyCountdownCoroutine != null) StopCoroutine(_energyCountdownCoroutine);
        if (energyDialogObject != null)
        {
            energyDialogObject.SetActive(false);
        }
    }

    private void CreateFallbackEnergyDialog()
    {
        var canvas = GetLocalCanvas();
        if (canvas == null) return;

        energyDialogObject = new GameObject("InsufficientEnergyDialog");
        energyDialogObject.transform.SetParent(canvas.transform, false);
        var dialogRT = energyDialogObject.AddComponent<RectTransform>();
        dialogRT.anchorMin = Vector2.zero;
        dialogRT.anchorMax = Vector2.one;
        dialogRT.offsetMin = Vector2.zero;
        dialogRT.offsetMax = Vector2.zero;

        var blockerImg = energyDialogObject.AddComponent<Image>();
        blockerImg.color = new Color(0.015f, 0.045f, 0.10f, 0.82f);

        var cardGO = new GameObject("DialogCard");
        cardGO.transform.SetParent(energyDialogObject.transform, false);
        var cardRT = cardGO.AddComponent<RectTransform>();
        cardRT.anchorMin = new Vector2(0.5f, 0.5f);
        cardRT.anchorMax = new Vector2(0.5f, 0.5f);
        cardRT.sizeDelta = new Vector2(860f, 580f);
        cardRT.anchoredPosition = Vector2.zero;
        var cardImg = cardGO.AddComponent<Image>();
        cardImg.sprite = Resources.Load<Sprite>("UI/Panels/pop up panel");
        if (cardImg.sprite == null)
            cardImg.color = new Color(0.04f, 0.15f, 0.3f, 0.98f);

        var titleGO = new GameObject("TitleText");
        titleGO.transform.SetParent(cardGO.transform, false);
        var titleRT = titleGO.AddComponent<RectTransform>();
        titleRT.anchorMin = new Vector2(0.5f, 1f);
        titleRT.anchorMax = new Vector2(0.5f, 1f);
        titleRT.anchoredPosition = new Vector2(0f, -55f);
        titleRT.sizeDelta = new Vector2(600f, 60f);
        var titleTxt = titleGO.AddComponent<TextMeshProUGUI>();
        titleTxt.text = "Out of Energy!";
        titleTxt.alignment = TextAlignmentOptions.Center;
        titleTxt.fontSize = 40;
        titleTxt.fontStyle = FontStyles.Bold;
        titleTxt.color = new Color(1f, 0.84f, 0.23f);

        var msgGO = new GameObject("StatusNoticeText");
        msgGO.transform.SetParent(cardGO.transform, false);
        var msgRT = msgGO.AddComponent<RectTransform>();
        msgRT.anchorMin = new Vector2(0.5f, 0.5f);
        msgRT.anchorMax = new Vector2(0.5f, 0.5f);
        msgRT.anchoredPosition = new Vector2(0f, 10f);
        msgRT.sizeDelta = new Vector2(650f, 150f);
        energyStatusNoticeText = msgGO.AddComponent<TextMeshProUGUI>();
        energyStatusNoticeText.alignment = TextAlignmentOptions.Center;
        energyStatusNoticeText.fontSize = 22;
        int cur = EnergyManager.Instance != null ? EnergyManager.Instance.CurrentEnergy : 0;
        string timer = EnergyManager.Instance != null ? EnergyManager.Instance.GetFormattedTimer() : "";
        energyStatusNoticeText.text = $"Need {EnergyManager.ENERGY_COST_PER_LEVEL} Energy to enter this level.\nCurrent Energy: {cur}/{EnergyManager.MAX_ENERGY}\nNext energy in: {timer}\n\nRefill with Coins or in Shop!";

        var refillBtnGO = new GameObject("RefillButton");
        refillBtnGO.transform.SetParent(cardGO.transform, false);
        var refillRT = refillBtnGO.AddComponent<RectTransform>();
        refillRT.anchorMin = new Vector2(0.5f, 0f);
        refillRT.anchorMax = new Vector2(0.5f, 0f);
        refillRT.anchoredPosition = new Vector2(-125f, 75f);
        refillRT.sizeDelta = new Vector2(340f, 80f);
        var refillImg = refillBtnGO.AddComponent<Image>();
        refillImg.color = new Color(0.15f, 0.65f, 0.3f);
        energyRefillButton = refillBtnGO.AddComponent<Button>();
        var rTextGO = new GameObject("Text");
        rTextGO.transform.SetParent(refillBtnGO.transform, false);
        var rTextRT = rTextGO.AddComponent<RectTransform>();
        rTextRT.anchorMin = Vector2.zero; rTextRT.anchorMax = Vector2.one;
        rTextRT.offsetMin = Vector2.zero; rTextRT.offsetMax = Vector2.zero;
        var rTxt = rTextGO.AddComponent<TextMeshProUGUI>();
        rTxt.text = "+5 Energy (50 Coins)";
        rTxt.alignment = TextAlignmentOptions.Center;
        rTxt.fontSize = 22;
        rTxt.fontStyle = FontStyles.Bold;

        var closeBtnGO = new GameObject("CloseButton");
        closeBtnGO.transform.SetParent(cardGO.transform, false);
        var closeRT = closeBtnGO.AddComponent<RectTransform>();
        closeRT.anchorMin = new Vector2(0.5f, 0f);
        closeRT.anchorMax = new Vector2(0.5f, 0f);
        closeRT.anchoredPosition = new Vector2(200f, 75f);
        closeRT.sizeDelta = new Vector2(220f, 75f);
        var closeImg = closeBtnGO.AddComponent<Image>();
        closeImg.color = new Color(0.2f, 0.45f, 0.75f);
        energyCloseButton = closeBtnGO.AddComponent<Button>();
        var cTextGO = new GameObject("Text");
        cTextGO.transform.SetParent(closeBtnGO.transform, false);
        var cTextRT = cTextGO.AddComponent<RectTransform>();
        cTextRT.anchorMin = Vector2.zero; cTextRT.anchorMax = Vector2.one;
        cTextRT.offsetMin = Vector2.zero; cTextRT.offsetMax = Vector2.zero;
        var cTxt = cTextGO.AddComponent<TextMeshProUGUI>();
        cTxt.text = "Close";
        cTxt.alignment = TextAlignmentOptions.Center;
        cTxt.fontSize = 22;
        cTxt.fontStyle = FontStyles.Bold;

        energyRefillButton.onClick.AddListener(OnEnergyRefillClicked);
        energyCloseButton.onClick.AddListener(OnEnergyDialogCloseClicked);
    }

    public void OnBackClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        SceneLoader.LoadScene(SceneLoader.WORLD_SELECT);
    }

    public void RefreshLevelButtons()
    {
        PopulateLevelButtons();
    }

    private void PopulateLevelButtons()
    {
        if (levelButtons == null) return;

        // Find the current active progression level
        int currentProgressionIndex = 0;
        for (int i = 0; i < levelButtons.Length; i++)
        {
            if (SaveManager.IsLevelUnlocked(worldIndex, i))
            {
                currentProgressionIndex = i;
                if (SaveManager.GetLevelStars(worldIndex, i) == 0)
                {
                    break; // First uncompleted unlocked level
                }
            }
        }

        int completedCount = 0;
        int totalStars = 0;
        for (int i = 0; i < levelButtons.Length; i++)
        {
            if (levelButtons[i] == null) continue;
            int   levelNum      = i + 1;
            int   stars         = SaveManager.GetLevelStars(worldIndex, i);
            bool  unlocked      = SaveManager.IsLevelUnlocked(worldIndex, i);
            int   capturedIndex = i;
            bool  isCurrent     = (i == currentProgressionIndex);
            if (stars > 0) completedCount++;
            totalStars += stars;

            levelButtons[i].Setup(levelNum, stars, unlocked, isCurrent);
            levelButtons[i].SetClickCallback(() => OnLevelSelected(capturedIndex));
        }

        // Show world completion summary in header if worldTitleText exists
        if (worldTitleText != null)
        {
            string wName = WORLD_NAMES[Mathf.Clamp(worldIndex, 0, WORLD_NAMES.Length - 1)];
            worldTitleText.text = $"{wName}  •  {completedCount}/12 Levels  ({totalStars}/36 ★)";
        }
    }
}
