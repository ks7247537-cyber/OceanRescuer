using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Main Menu scene controller.
/// Manages ShopPanel, SettingsPanel, currency display, navigation.
/// </summary>
public class MainMenuManager : MonoBehaviour
{
    [Header("Panels")]
    [SerializeField] private GameObject shopPanel;
    [SerializeField] private GameObject settingsPanel;
    [SerializeField] private ExitConfirmationPopupController exitGamePopup;

    [Header("Currency & Energy Display (top bar)")]
    [SerializeField] private TextMeshProUGUI coinText;
    [SerializeField] private TextMeshProUGUI gemText;
    [SerializeField] private TextMeshProUGUI energyText;

    private void Start()
    {
        if (shopPanel     != null) shopPanel.SetActive(false);
        if (settingsPanel != null) settingsPanel.SetActive(false);

        SetupEnergyDisplay();
        RefreshCurrencyDisplay();
        AudioManager.Instance?.PlayMenuMusic();

        var canvas = FindObjectOfType<Canvas>();
        if (canvas != null)
        {
            if (canvas.GetComponent<UIBubbleEffect>() == null)
            {
                canvas.gameObject.AddComponent<UIBubbleEffect>();
            }
            UIButtonFeedback.AttachRecursively(canvas.transform);

            var playBtn = canvas.transform.Find("PlayButton");
            if (playBtn != null && playBtn.GetComponent<UIGlowPulse>() == null)
            {
                playBtn.gameObject.AddComponent<UIGlowPulse>();
            }

            // Mobile Safe Area Protection for Top Bar & Corner Buttons (no duplicates/nesting)
            var coinPanel = canvas.transform.Find("CoinPanel") ?? canvas.transform.Find("CoinPill");
            if (coinPanel != null) UISafeAreaHandler.EnsureOnEdge(coinPanel.gameObject, false, true, true, false);
            var gemPanel = canvas.transform.Find("GemPanel") ?? canvas.transform.Find("GemPill");
            if (gemPanel != null) UISafeAreaHandler.EnsureOnEdge(gemPanel.gameObject, false, true, true, false);
            var energyBadge = energyText != null && energyText.transform.parent != null ? energyText.transform.parent.gameObject : null;
            if (energyBadge != null) UISafeAreaHandler.EnsureOnEdge(energyBadge, false, true, true, false);
            var settingsBtn = canvas.transform.Find("SettingsButton");
            if (settingsBtn != null)
            {
                UISafeAreaHandler.EnsureOnEdge(settingsBtn.gameObject, true, false, true, false);
                EnsureButtonSubLabel(settingsBtn, "Settings");
            }
            var shopBtn = canvas.transform.Find("ShopButton");
            if (shopBtn != null)
            {
                UISafeAreaHandler.EnsureOnEdge(shopBtn.gameObject, true, false, false, true);
                EnsureButtonSubLabel(shopBtn, "Shop");
            }
        }

        EnergyManager.OnEnergyChanged += RefreshCurrencyDisplay;
    }

    private void EnsureButtonSubLabel(Transform btn, string labelText)
    {
        if (btn == null || btn.Find("SubLabel") != null) return;
        if (btn.GetComponentInChildren<TextMeshProUGUI>() != null) return;
        var go = new GameObject("SubLabel", typeof(RectTransform), typeof(TextMeshProUGUI));
        go.transform.SetParent(btn, false);
        var rt = go.GetComponent<RectTransform>();
        rt.anchorMin = new Vector2(0.5f, 0f);
        rt.anchorMax = new Vector2(0.5f, 0f);
        rt.pivot = new Vector2(0.5f, 1f);
        rt.anchoredPosition = new Vector2(0f, -4f);
        rt.sizeDelta = new Vector2(120f, 26f);
        var tmp = go.GetComponent<TextMeshProUGUI>();
        tmp.text = labelText;
        tmp.fontSize = 18f;
        tmp.fontStyle = FontStyles.Bold;
        tmp.alignment = TextAlignmentOptions.Center;
        tmp.color = Color.white;
        tmp.outlineWidth = 0.25f;
        tmp.outlineColor = new Color32(4, 16, 40, 240);
        tmp.raycastTarget = false;
    }

    private void OnDestroy()
    {
        EnergyManager.OnEnergyChanged -= RefreshCurrencyDisplay;
    }

    private void OnEnable() => RefreshCurrencyDisplay();

    private void Update()
    {
        if (Input.GetKeyDown(KeyCode.Escape))
        {
            if (exitGamePopup != null && exitGamePopup.gameObject.activeSelf)
            {
                exitGamePopup.HandleCloseOnly();
            }
            else if (shopPanel != null && shopPanel.activeSelf)
            {
                OnCloseShopClicked();
            }
            else if (settingsPanel != null && settingsPanel.activeSelf)
            {
                settingsPanel.SetActive(false);
            }
            else if (exitGamePopup != null)
            {
                exitGamePopup.Open(
                    onKeepPlaying: () => { },
                    onConfirmExit: () =>
                    {
                        PlayerPrefs.Save();
                        Application.Quit();
                    });
            }
        }
    }

    private void SetupEnergyDisplay()
    {
        var canvas = FindObjectOfType<Canvas>();
        if (canvas == null) return;
        Transform refPill = canvas.transform.Find("CoinPanel");
        energyText = EnergyManager.EnsureEnergyBadge(canvas, energyText, refPill, new Vector2(280f, 0f));
    }

    public void RefreshCurrencyDisplay()
    {
        if (coinText != null) coinText.text = SaveManager.GetCoins().ToString("N0");
        if (gemText  != null) gemText.text  = SaveManager.GetGems().ToString("N0");
        if (energyText != null && EnergyManager.Instance != null)
        {
            energyText.text = EnergyManager.Instance.GetFormattedBadgeLabel();
        }
    }

    // ── Navigation ────────────────────────────────────────────────────────────

    public void OnPlayClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        SceneLoader.LoadScene(SceneLoader.WORLD_SELECT);
    }

    // ── Shop ──────────────────────────────────────────────────────────────────

    public void OnShopClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        if (settingsPanel != null && settingsPanel.activeSelf)
        {
            var st = settingsPanel.GetComponent<UIPanelTransition>();
            if (st != null) st.PlayClose();
            else settingsPanel.SetActive(false);
        }

        if (shopPanel != null)
        {
            bool isOpen = shopPanel.activeSelf;
            if (!isOpen)
            {
                shopPanel.SetActive(true);
                var transition = shopPanel.GetComponent<UIPanelTransition>() ?? shopPanel.AddComponent<UIPanelTransition>();
                transition.PlayOpen();
                var sm = shopPanel.GetComponent<ShopManager>();
                if (sm != null) sm.RefreshBalance();
                RefreshCurrencyDisplay();
            }
            else
            {
                var transition = shopPanel.GetComponent<UIPanelTransition>();
                if (transition != null) transition.PlayClose();
                else shopPanel.SetActive(false);
            }
        }
    }

    public void OnCloseShopClicked()
    {
        if (shopPanel != null)
        {
            var transition = shopPanel.GetComponent<UIPanelTransition>();
            if (transition != null) transition.PlayClose();
            else shopPanel.SetActive(false);
        }
        RefreshCurrencyDisplay();
    }

    // ── Settings ──────────────────────────────────────────────────────────────

    public void OnSettingsClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        if (shopPanel != null && shopPanel.activeSelf)
        {
            var st = shopPanel.GetComponent<UIPanelTransition>();
            if (st != null) st.PlayClose();
            else shopPanel.SetActive(false);
        }

        if (settingsPanel != null)
        {
            bool isOpen = settingsPanel.activeSelf;
            if (!isOpen)
            {
                settingsPanel.SetActive(true);
                var transition = settingsPanel.GetComponent<UIPanelTransition>() ?? settingsPanel.AddComponent<UIPanelTransition>();
                transition.PlayOpen();
            }
            else
            {
                var transition = settingsPanel.GetComponent<UIPanelTransition>();
                if (transition != null) transition.PlayClose();
                else settingsPanel.SetActive(false);
            }
        }
    }

    public void OnCloseSettingsClicked()
    {
        if (settingsPanel != null)
        {
            var transition = settingsPanel.GetComponent<UIPanelTransition>();
            if (transition != null) transition.PlayClose();
            else settingsPanel.SetActive(false);
        }
    }

    // ── Settings toggles (legacy — kept for backward compat) ─────────────────
    public void OnMusicToggleClicked() => AudioManager.Instance?.ToggleMusic();
    public void OnSFXToggleClicked()   => AudioManager.Instance?.ToggleSFX();
}
