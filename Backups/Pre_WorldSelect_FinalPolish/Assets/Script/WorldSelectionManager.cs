using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// World Selection screen controller.
/// Worlds: 0=Coral Reef, 1=Deep Ocean, 2=Lost City.
/// World 0 always unlocked; others unlock via SaveManager.IsWorldUnlocked().
/// </summary>
public class WorldSelectionManager : MonoBehaviour
{
    [System.Serializable]
    public class WorldCardData
    {
        public Button button;
        public GameObject lockedOverlay;
        public TextMeshProUGUI worldNameText;
        public Image worldBannerImage;
    }

    [Header("World Cards (index 0=Coral Reef, 1=Deep Ocean, 2=Lost City)")]
    [SerializeField] private WorldCardData[] worldCards;

    [Header("Navigation")]
    [SerializeField] private Button backButton;
    [SerializeField] private TextMeshProUGUI energyText;

    private static readonly string[] WORLD_NAMES = { "Coral Reef", "Deep Ocean", "Lost City" };
    private bool _hasStarted = false;

    private void Start()
    {
        UIInputGuard.BindButtonSingle(backButton, this, nameof(OnBackClicked), OnBackClicked);
        SetupEnergyDisplay();
        if (backButton != null) UISafeAreaHandler.EnsureOnEdge(backButton.gameObject, true, false, true, false);
        if (energyText != null && energyText.transform.parent != null)
            UISafeAreaHandler.EnsureOnEdge(energyText.transform.parent.gameObject, false, true, true, false);
        UpdateWorldCards();
        UIButtonFeedback.AttachRecursively(transform);
        AudioManager.Instance?.PlayMenuMusic();
        _hasStarted = true;
    }

    private void SetupEnergyDisplay()
    {
        var canvas = FindObjectOfType<Canvas>();
        if (canvas == null) return;
        energyText = EnergyManager.EnsureEnergyBadge(canvas, energyText, null);
    }

    private void OnEnable()
    {
        if (_hasStarted)
        {
            if (backButton != null) UISafeAreaHandler.EnsureOnEdge(backButton.gameObject, true, false, true, false);
        if (energyText != null && energyText.transform.parent != null)
            UISafeAreaHandler.EnsureOnEdge(energyText.transform.parent.gameObject, false, true, true, false);
        UpdateWorldCards();
        }
    }

    public void RefreshWorldCards() => UpdateWorldCards();

    private void UpdateWorldCards()
    {
        if (worldCards == null) return;
        for (int i = 0; i < worldCards.Length; i++)
        {
            bool unlocked = SaveManager.IsWorldUnlocked(i);
            var card = worldCards[i];
            if (card == null) continue;

            WorldConfig config = WorldConfig.GetConfig(i);

            if (card.lockedOverlay != null)
            {
                card.lockedOverlay.SetActive(!unlocked);
                Transform parent = card.lockedOverlay.transform.parent;
                if (parent != null && (parent.name.Equals("overlay", System.StringComparison.OrdinalIgnoreCase) || 
                                       parent.name.Equals("0verlay", System.StringComparison.OrdinalIgnoreCase)))
                {
                    parent.gameObject.SetActive(!unlocked);
                }
            }
            if (card.button != null) card.button.interactable = true;
            if (card.worldNameText != null)
                card.worldNameText.text = config.displayName;
            if (card.worldBannerImage != null && config.worldCardSprite != null)
                card.worldBannerImage.sprite = config.worldCardSprite;

            int completed = 0;
            int totalStars = 0;
            for (int l = 0; l < SaveManager.LEVELS_PER_WORLD; l++)
            {
                int s = SaveManager.GetLevelStars(i, l);
                if (s > 0) completed++;
                totalStars += s;
            }
            EnsureWorldProgressLabel(card, i, unlocked, completed, totalStars);

            int capturedIndex = i;
            if (card.button != null)
            {
                card.button.onClick.RemoveAllListeners();
                card.button.onClick.AddListener(() => OnWorldSelected(capturedIndex));
            }
        }
    }

    private void EnsureWorldProgressLabel(WorldCardData card, int worldIndex, bool unlocked, int completed, int totalStars)
    {
        if (card.button == null) return;
        var root = card.button.transform;
        var container = root.Find("ProgressContainer");
        if (container != null)
        {
            var txt = container.Find("ProgressText")?.GetComponent<TextMeshProUGUI>();
            var barBg = container.Find("ProgressBarBg");
            var barFill = barBg != null ? barBg.Find("ProgressBarFill")?.GetComponent<RectTransform>() : null;
            if (txt != null)
            {
                if (unlocked)
                {
                    txt.text = $"{completed} / 12 Levels";
                }
                else
                {
                    string prevName = worldIndex > 0 ? WORLD_NAMES[worldIndex - 1] : "Previous World";
                    txt.text = $"LOCKED - Complete {prevName}";
                }
            }
            if (barBg != null) barBg.gameObject.SetActive(unlocked);
            if (unlocked && barFill != null)
            {
                float ratio = Mathf.Clamp01(completed / 12f);
                barFill.anchorMax = new Vector2(ratio, barFill.anchorMax.y);
            }
            return;
        }
    }

    public void OnWorldSelected(int worldIndex)
    {
        if (!SaveManager.IsWorldUnlocked(worldIndex))
        {
            Debug.Log($"[WorldSelectionManager] World {worldIndex} locked.");
            AudioManager.Instance?.PlayButtonClick();
            if (worldCards != null && worldIndex >= 0 && worldIndex < worldCards.Length && worldCards[worldIndex]?.lockedOverlay != null)
            {
                StartCoroutine(ShakeLockedIcon(worldCards[worldIndex].lockedOverlay.transform));
            }
            return;
        }
        AudioManager.Instance?.PlayButtonClick();
        SaveManager.SetSelectedWorld(worldIndex);
        SceneLoader.LoadScene(SceneLoader.LEVEL_SELECT);
    }

    private System.Collections.IEnumerator ShakeLockedIcon(Transform target)
    {
        if (target == null) yield break;
        Vector3 basePos = target.localPosition;
        float t = 0f;
        const float duration = 0.25f;
        while (t < duration)
        {
            t += Time.unscaledDeltaTime;
            float offset = Mathf.Sin(t * 50f) * 8f * (1f - t / duration);
            target.localPosition = basePos + new Vector3(offset, 0f, 0f);
            yield return null;
        }
        target.localPosition = basePos;
    }

    public void OnBackClicked()
    {
        AudioManager.Instance?.PlayButtonClick();
        SceneLoader.LoadScene(SceneLoader.MAIN_MENU);
    }
}
