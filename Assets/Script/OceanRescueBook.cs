using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

/// <summary>A read-only view of the rescue milestones already saved by the campaign.</summary>
public sealed class OceanRescueBook : MonoBehaviour
{
    [Serializable]
    public sealed class RecordTile
    {
        public Button button;
        public TMP_Text number;
        public Image lockIcon;
        public Image preview;
        public Image[] stars;
    }

    [SerializeField] private GameObject pages;
    [SerializeField] private Button menuButton;
    [SerializeField] private Button closeButton;
    [SerializeField] private Button previousButton;
    [SerializeField] private Button nextButton;
    [SerializeField] private Button[] worldTabs;
    [SerializeField] private RecordTile[] tiles;
    [SerializeField] private Sprite earnedStar;
    [SerializeField] private Sprite emptyStar;
    [SerializeField] private Sprite activeTab;
    [SerializeField] private Sprite idleTab;
    [SerializeField] private Sprite selectedRecord;
    [SerializeField] private Sprite idleRecord;
    [SerializeField] private Sprite lockedRecord;
    [SerializeField] private TMP_Text totalProgress;
    [SerializeField] private TMP_Text worldProgress;
    [SerializeField] private TMP_Text pageNumber;
    [SerializeField] private Image progressFill;
    [SerializeField] private TMP_Text recordStatus;
    [SerializeField] private TMP_Text recordDetails;
    [SerializeField] private Image portrait;

    private int _world;
    private int _page;
    private int _selected;
    private int _selectedLevel;
    private bool _isLaunching;
    private Button _actionButton;
    private int[][] _stars;
    private bool _menuWasInteractable;

    private void Awake()
    {
        menuButton.onClick.AddListener(Open);
        closeButton.onClick.AddListener(Close);
        previousButton.onClick.AddListener(() => ChangePage(-1));
        nextButton.onClick.AddListener(() => ChangePage(1));
        for (int i = 0; i < worldTabs.Length; i++)
        {
            int world = i;
            worldTabs[i].onClick.AddListener(() => SelectWorld(world));
        }
        for (int i = 0; i < tiles.Length; i++)
        {
            int slot = i;
            tiles[i].button.onClick.AddListener(() => ShowRecord(_page * tiles.Length + slot));
        }
    }

    private void OnDestroy()
    {
        if (menuButton != null) menuButton.onClick.RemoveListener(Open);
    }

    public void Open()
    {
        if (pages.activeSelf) return;
        _stars = ReadProgress(w => WorldConfig.GetConfig(w).totalLevels, SaveManager.GetLevelStars);
        _menuWasInteractable = menuButton.interactable;
        pages.SetActive(true);
        pages.transform.SetAsLastSibling();
        menuButton.interactable = false;
        SelectWorld(Mathf.Clamp(SaveManager.GetSelectedWorld(), 0, _stars.Length - 1));
    }

    public event Action Closed;

    public void Close()
    {
        pages.SetActive(false);
        menuButton.interactable = _menuWasInteractable;
        Closed?.Invoke();
    }

    public static int[][] ReadProgress(Func<int, int> levelCount, Func<int, int, int> savedStars)
    {
        var stars = new int[WorldConfig.TOTAL_WORLDS][];
        for (int world = 0; world < stars.Length; world++)
        {
            stars[world] = new int[Mathf.Clamp(levelCount(world), 0, SaveManager.LEVELS_PER_WORLD)];
            for (int level = 0; level < stars[world].Length; level++)
                stars[world][level] = Mathf.Clamp(savedStars(world, level), 0, 3);
        }
        return stars;
    }

    private static int Completed(int[] worldStars) => Array.FindAll(worldStars, stars => stars > 0).Length;

    private void SelectWorld(int world)
    {
        _world = world;
        int firstRescue = Array.FindIndex(_stars[world], stars => stars > 0);
        _selected = Mathf.Max(0, firstRescue);
        _page = _selected / tiles.Length;
        DrawPage();
    }

    private void ChangePage(int offset)
    {
        _page = Mathf.Clamp(_page + offset, 0, PageCount - 1);
        _selected = _page * tiles.Length;
        DrawPage();
    }

    private int PageCount => Mathf.Max(1, Mathf.CeilToInt(_stars[_world].Length / (float)tiles.Length));

    private void DrawPage()
    {
        int completed = 0;
        int total = 0;
        foreach (int[] world in _stars)
        {
            completed += Completed(world);
            total += world.Length;
        }

        totalProgress.text = $"{completed} / {total} rescue milestones";
        progressFill.fillAmount = total == 0 ? 0f : completed / (float)total;
        int[] records = _stars[_world];
        string title = WorldConfig.GetConfig(_world).displayName;
        worldProgress.text = $"{title}   ·   {Completed(records)} / {records.Length} rescued";
        pageNumber.text = $"{_page + 1} / {PageCount}";
        previousButton.interactable = _page > 0;
        nextButton.interactable = _page + 1 < PageCount;

        // Preserve manually assigned world tab sprites in Edit Mode
        for (int i = 0; i < tiles.Length; i++)
        {
            var tile = tiles[i];
            int level = _page * tiles.Length + i;
            tile.button.gameObject.SetActive(level < records.Length);
            if (level >= records.Length) continue;

            int stars = records[level];
            tile.number.text = (level + 1).ToString();
            bool locked = stars == 0 && !SaveManager.IsLevelUnlocked(_world, level);
            tile.lockIcon.gameObject.SetActive(locked);
            if (tile.preview != null)
                tile.preview.color = locked ? new Color(.055f, .11f, .19f) : Color.white;
            for (int s = 0; s < tile.stars.Length; s++)
            {
                tile.stars[s].sprite = s < stars ? earnedStar : emptyStar;
                tile.stars[s].gameObject.SetActive(!locked);
            }
        }
        ShowRecord(_selected);
    }

    private void ShowRecord(int level)
    {
        _selected = level;
        int length = _stars[_world].Length;
        for (int slot = 0; slot < tiles.Length; slot++)
        {
            int index = _page * tiles.Length + slot;
            if (index >= length) continue;
            var tile = tiles[slot];
            bool locked = tile.lockIcon.gameObject.activeSelf;
            tile.button.image.sprite = locked && lockedRecord != null ? lockedRecord
                : index == level ? (selectedRecord ?? activeTab) : (idleRecord ?? idleTab);
            tile.button.image.color = locked && index == level ? new Color(1f, .94f, .76f) : Color.white;
            tile.number.color = locked && index == level ? new Color(1f, .90f, .66f) : Color.white;
        }

        if (level < 0 || level >= length)
        {
            recordStatus.text = "No rescue records";
            recordDetails.text = "Records appear here when this world has rescue levels.";
            portrait.color = Color.white;
            return;
        }
        _selectedLevel = level;
        int stars = _stars[_world][level];
        bool unlocked = SaveManager.IsLevelUnlocked(_world, level);

        var badgeObj = recordStatus.transform.parent.gameObject;
        if (_actionButton == null)
        {
            _actionButton = badgeObj.GetComponent<Button>();
            if (_actionButton == null) _actionButton = badgeObj.AddComponent<Button>();
            _actionButton.onClick.RemoveAllListeners();
            _actionButton.onClick.AddListener(OnActionButtonClicked);
        }

        if (stars > 0)
        {
            recordStatus.text = $"Rescued ({stars}/3) · Play Again";
            _actionButton.interactable = true;
        }
        else if (unlocked)
        {
            recordStatus.text = "Rescue Now";
            _actionButton.interactable = true;
        }
        else
        {
            recordStatus.text = "Locked";
            _actionButton.interactable = false;
        }

        var badge = badgeObj.GetComponent<Image>();
        if (badge != null)
        {
            badge.raycastTarget = true;
            _actionButton.targetGraphic = badge;
            if (stars > 0)
                badge.color = Color.white;
            else if (unlocked)
                badge.color = new Color(0.28f, 0.88f, 0.36f, 1f);
            else
                badge.color = new Color(0.65f, 0.72f, 0.82f, 1f);
        }
        recordStatus.raycastTarget = false;

        recordDetails.text = stars > 0
            ? $"{WorldConfig.GetConfig(_world).displayName} · Level {level + 1}"
            : unlocked
                ? $"Complete level {level + 1} to add this Clownfish rescue."
                : (level > 0
                    ? $"Complete {WorldConfig.GetConfig(_world).displayName} Level {level} to unlock."
                    : $"Complete the previous world to unlock {WorldConfig.GetConfig(_world).displayName}.");
        portrait.color = stars > 0 || unlocked ? Color.white : new Color(.055f, .11f, .19f, .94f);
    }

    private void OnActionButtonClicked()
    {
        if (_isLaunching) return;
        if (!SaveManager.IsLevelUnlocked(_world, _selectedLevel)) return;

        AudioManager.Instance?.PlayButtonClick();

        if (EnergyManager.Instance != null && !EnergyManager.Instance.HasEnoughEnergy())
        {
            recordDetails.text = "Not enough energy! Wait for recharge or visit Shop.";
            return;
        }

        _isLaunching = true;
        SaveManager.SetSelectedWorld(_world);
        SaveManager.SetSelectedLevel(_selectedLevel);
        SceneLoader.LoadScene(SceneLoader.GAMEPLAY);
    }
}
