using System;
using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

public sealed class OceanSanctuary : MonoBehaviour
{
    [Serializable]
    public sealed class Restoration
    {
        public string title;
        [Tooltip("Number of campaign worlds' worth of unique rescues required.")]
        public int worldMilestones;
        public RectTransform decoration;
    }

    [SerializeField] private GameObject habitat;
    [SerializeField] private RectTransform entry;
    [SerializeField] private RectTransform safeLayout;
    [SerializeField] private TMP_Text rescues, restoration, nextTitle, nextDetail, notification;
    [SerializeField] private Image rescueFill, restorationFill, preview;
    [SerializeField] private Restoration[] stages;
    [SerializeField] private SanctuarySwimmer[] swimmers;
    [SerializeField] private RectTransform[] driftingBubbles;
    private OceanRescueBook book;
    private bool returningFromBook;
    private Rect safeArea;
    private Vector2 screenSize;
    private float targetRescue, targetRestoration;
    private const string SeenKey = "Sanctuary_LastSeenRestoration";

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    private static void Register()
    {
        SceneManager.sceneLoaded -= Attach;
        SceneManager.sceneLoaded += Attach;
    }

    private static void Attach(Scene scene, LoadSceneMode mode)
    {
        if (scene.name != SceneLoader.MAIN_MENU) return;
        var rescueBook = FindFirstObjectByType<OceanRescueBook>(FindObjectsInactive.Include);
        var canvas = rescueBook ? rescueBook.GetComponentInParent<Canvas>() : null;
        if (canvas == null) return;
        var prefab = Resources.Load<OceanSanctuary>("Sanctuary/OceanSanctuary");
        if (prefab == null) return;
        var sanctuary = Instantiate(prefab, canvas.transform, false);
        sanctuary.name = "Ocean Sanctuary";
        sanctuary.book = rescueBook;
        var settings = canvas.transform.Find("SettingsButton");
        sanctuary.entry.SetParent(canvas.transform, false);
        if (settings != null) sanctuary.entry.SetSiblingIndex(settings.GetSiblingIndex() + 1);
        rescueBook.Closed += sanctuary.ReturnFromBook;
    }

    private void OnDestroy()
    {
        if (book != null) book.Closed -= ReturnFromBook;
    }

    public void Open()
    {
        AudioManager.Instance?.PlayButtonClick();
        var records = OceanRescueBook.ReadProgress(w => WorldConfig.GetConfig(w).totalLevels, SaveManager.GetLevelStars);
        Present(records, i => SaveManager.IsLevelUnlocked(0, i), true);
    }

    public void Close()
    {
        AudioManager.Instance?.PlayButtonClick();
        StopAllCoroutines();
        habitat.SetActive(false);
    }

    public void OpenBook()
    {
        if (book == null) return;
        Close();
        returningFromBook = true;
        book.Open();
    }

    private void ReturnFromBook()
    {
        if (!returningFromBook) return;
        returningFromBook = false;
        Open();
    }

    private void Present(int[][] records, Func<int, bool> worldUnlocked, bool live)
    {
        StopAllCoroutines();
        habitat.SetActive(true);
        notification.gameObject.SetActive(false);
        ApplySafeArea();

        int completed = 0, total = 0, unlockedCount = 0, threshold = 0;
        int[] requirement = new int[stages.Length];
        bool[] available = new bool[swimmers.Length];
        for (int world = 0; world < records.Length; world++)
        {
            total += records[world].Length;
            for (int level = 0; level < records[world].Length; level++)
            {
                bool cleared = records[world][level] > 0;
                if (cleared) completed++;
                bool playable = live ? SaveManager.IsLevelUnlocked(world, level) :
                    worldUnlocked(world) && (level == 0 || records[world][level - 1] > 0);
                if (!playable || world == 0) continue;
                var info = LevelData.LoadLevel(world, level);
                var creature = (int)(info != null ? info.activeCreature : WorldConfig.GetConfig(world).defaultCreature);
                if (creature > 0 && creature < available.Length) available[creature] = true;
            }
        }
        available[0] = completed > 0;
        for (int i = 0; i < swimmers.Length; i++)
            swimmers[i].gameObject.SetActive(available[i]);

        for (int i = 0; i < stages.Length; i++)
        {
            int count = Mathf.Clamp(stages[i].worldMilestones, 1, records.Length);
            threshold = 0;
            for (int world = 0; world < count; world++) threshold += records[world].Length;
            requirement[i] = threshold;
            bool unlocked = threshold > 0 && completed >= threshold;
            stages[i].decoration.localScale = Vector3.one;
            stages[i].decoration.gameObject.SetActive(unlocked);
            if (unlocked) unlockedCount++;
        }

        targetRescue = total == 0 ? 0f : completed / (float)total;
        targetRestoration = stages.Length == 0 ? 0f : unlockedCount / (float)stages.Length;
        rescues.text = $"Rescue Progress  {completed} / {total}";
        restoration.text = $"Restoration  {Mathf.RoundToInt(targetRestoration * 100)}%";
        bool allRestored = unlockedCount == stages.Length;
        nextTitle.text = allRestored ? "Sanctuary restored!" : stages[unlockedCount].title;
        int remaining = allRestored ? 0 : requirement[unlockedCount] - completed;
        nextDetail.text = allRestored ? "Every habitat decoration is unlocked"
            : remaining == 1 ? "Next unlock · 1 rescue to go" : $"Next unlock · {remaining} rescues to go";
        preview.sprite = stages[allRestored ? stages.Length - 1 : unlockedCount]
            .decoration.GetComponent<Image>().sprite;
        rescueFill.fillAmount = 0;
        restorationFill.fillAmount = 0;

        if (live && unlockedCount > PlayerPrefs.GetInt(SeenKey, 0))
        {
            PlayerPrefs.SetInt(SeenKey, unlockedCount);
            PlayerPrefs.Save();
            StartCoroutine(Reveal(stages[unlockedCount - 1]));
        }
    }

    private IEnumerator Reveal(Restoration stage)
    {
        notification.text = $"Restored · {stage.title}";
        notification.gameObject.SetActive(true);
        float elapsed = 0;
        while (elapsed < 2.5f)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / .65f);
            stage.decoration.localScale = Vector3.one * Mathf.Lerp(.3f, 1, Mathf.SmoothStep(0, 1, t));
            yield return null;
        }
        stage.decoration.localScale = Vector3.one;
        notification.gameObject.SetActive(false);
    }

    private void Update()
    {
        if (!habitat.activeSelf) return;
        if (Screen.safeArea != safeArea || screenSize.x != Screen.width || screenSize.y != Screen.height)
            ApplySafeArea();
        float delta = Time.unscaledDeltaTime;
        rescueFill.fillAmount = Mathf.MoveTowards(rescueFill.fillAmount, targetRescue, delta * 1.25f);
        restorationFill.fillAmount = Mathf.MoveTowards(restorationFill.fillAmount, targetRestoration, delta * 1.25f);
        for (int i = 0; i < driftingBubbles.Length; i++)
        {
            float t = Time.unscaledTime * (.062f + i * .003f);
            float x = .1f + (i * .137f) % .81f + Mathf.Sin(t * 5 + i) * .016f;
            float y = .19f + Mathf.Repeat(t + i * .271f, 1) * .64f;
            driftingBubbles[i].anchorMin = driftingBubbles[i].anchorMax = new Vector2(x, y);
        }
    }

    private void ApplySafeArea()
    {
        safeArea = Screen.safeArea;
        screenSize = new Vector2(Screen.width, Screen.height);
        if (screenSize.x <= 0 || screenSize.y <= 0 || safeArea.width <= 0) return;
        safeLayout.anchorMin = safeArea.min / screenSize;
        safeLayout.anchorMax = safeArea.max / screenSize;
    }

#if UNITY_EDITOR
    public void PreviewWorlds(int completedWorlds)
    {
        var records = OceanRescueBook.ReadProgress(w => WorldConfig.GetConfig(w).totalLevels,
            (w, _) => w < completedWorlds ? 3 : 0);
        Present(records, w => w <= completedWorlds, false);
    }
#endif
}
