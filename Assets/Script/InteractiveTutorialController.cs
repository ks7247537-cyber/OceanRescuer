using System.Collections;
using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Interactive tutorial and mechanic guidance controller for Ocean Rescuers.
/// Uses permanent scene GameObjects under HUD_Canvas/TutorialCanvas and never overwrites
/// manually configured RectTransforms, fonts, colors, or sprites at runtime.
/// </summary>
public class InteractiveTutorialController : MonoBehaviour
{
    private const string KEY_BASIC_DONE = "Tutorial_Basic_Done";

    [Header("Editable UI References")]
    [SerializeField] private GameObject tutorialRoot;
    [SerializeField] private RectTransform targetHighlight;
    [SerializeField] private RectTransform handPointer;
    [SerializeField] private GameObject dialoguePanel;
    [SerializeField] private TextMeshProUGUI titleText;
    [SerializeField] private TextMeshProUGUI instructionText;
    [SerializeField] private TextMeshProUGUI stepIndicator;
    [SerializeField] private Button nextButton;
    [SerializeField] private Button skipButton;

    [Header("Mechanic Introduction Popup")]
    [SerializeField] private GameObject mechanicPopup;
    [SerializeField] private TextMeshProUGUI mechanicTitleText;
    [SerializeField] private TextMeshProUGUI mechanicDescriptionText;
    [SerializeField] private Button gotItButton;

    [Header("Tutorial Behavior")]
    [SerializeField] private bool alwaysShowOnLevel1 = true;

    private int _step = 0;
    private bool _waitingForMove = false;
    private float _lastClickTime = -1f;
    private PipeTile _trackedTile;
    private Camera _cam;
    private MoveManager _subscribedMoveManager;

    private void Awake()
    {
        if (tutorialRoot == null) tutorialRoot = gameObject;
        if (dialoguePanel != null) dialoguePanel.SetActive(false);
        if (mechanicPopup != null) mechanicPopup.SetActive(false);
        if (targetHighlight != null) targetHighlight.gameObject.SetActive(false);
        if (handPointer != null) handPointer.gameObject.SetActive(false);

        if (nextButton != null)
        {
            nextButton.onClick.RemoveAllListeners();
            nextButton.onClick.AddListener(OnNextClicked);
        }
        if (skipButton != null)
        {
            skipButton.onClick.RemoveAllListeners();
            skipButton.onClick.AddListener(OnSkipClicked);
        }
        if (gotItButton != null)
        {
            gotItButton.onClick.RemoveAllListeners();
            gotItButton.onClick.AddListener(OnGotItClicked);
        }
    }

    private void Start()
    {
        _cam = Camera.main;
        StartCoroutine(BeginWhenReady());
    }

    private IEnumerator BeginWhenReady()
    {
        yield return new WaitForSecondsRealtime(0.45f);
        while (GameplayBootstrapper.CurrentLevelData == null || GameplayHUD.IsGameplayBlocked)
        {
            yield return null;
        }

        int world = SaveManager.GetSelectedWorld();
        int level = SaveManager.GetSelectedLevel();

        if (world == 0 && level == 0 && (alwaysShowOnLevel1 || PlayerPrefs.GetInt(KEY_BASIC_DONE, 0) == 0))
        {
            StartBasicTutorial();
            yield break;
        }

        TryShowMechanicIntro(GameplayBootstrapper.CurrentLevelData);
    }

    private void StartBasicTutorial()
    {
        _step = 1;
        _waitingForMove = false;
        tutorialRoot.SetActive(true);
        if (mechanicPopup != null) mechanicPopup.SetActive(false);
        if (dialoguePanel != null) dialoguePanel.SetActive(true);
        if (targetHighlight != null) targetHighlight.gameObject.SetActive(false);
        if (handPointer != null) handPointer.gameObject.SetActive(false);

        if (titleText != null) titleText.text = "LET'S RESCUE OUR FRIEND!";
        if (instructionText != null) instructionText.text = "Connect the pipes from the fish to the exit!";
        if (stepIndicator != null) stepIndicator.text = "1 / 3";
        if (nextButton != null)
        {
            nextButton.gameObject.SetActive(true);
            nextButton.interactable = true;
        }
        if (skipButton != null)
        {
            skipButton.gameObject.SetActive(true);
            skipButton.interactable = true;
        }
        Debug.Log("[InteractiveTutorialController] StartBasicTutorial started (step 1).");
    }

    public void OnNextClicked()
    {
        if (Time.unscaledTime - _lastClickTime < 0.2f) return;
        _lastClickTime = Time.unscaledTime;
        Debug.Log($"[InteractiveTutorialController] OnNextClicked at step {_step}");

        AudioManager.Instance?.PlayButtonClick();
        if (_step == 1)
        {
            _step = 2;
            _waitingForMove = true;
            _trackedTile = FindFirstRotatablePipe();
            if (titleText != null) titleText.text = "TAP TO ROTATE!";
            if (instructionText != null) instructionText.text = "Tap the highlighted pipe to rotate it.";
            if (stepIndicator != null) stepIndicator.text = "2 / 3";
            if (nextButton != null) nextButton.gameObject.SetActive(false);
            if (targetHighlight != null) targetHighlight.gameObject.SetActive(_trackedTile != null);
            if (handPointer != null) handPointer.gameObject.SetActive(_trackedTile != null);

            StopListeningForMove();
            _subscribedMoveManager = MoveManager.Instance;
            if (_subscribedMoveManager != null)
            {
                _subscribedMoveManager.OnMoveCountChanged += HandleMoveUsed;
            }
        }
        else if (_step == 3)
        {
            CompleteBasicTutorial();
        }
    }

    private void HandleMoveUsed(int moveCount)
    {
        if (!_waitingForMove) return;
        _waitingForMove = false;
        StopListeningForMove();

        _step = 3;
        if (targetHighlight != null) targetHighlight.gameObject.SetActive(false);
        if (handPointer != null) handPointer.gameObject.SetActive(false);
        if (titleText != null) titleText.text = "WATCH YOUR MOVES!";
        if (instructionText != null) instructionText.text = "Each rotation uses 1 move. Complete the path before moves run out!";
        if (stepIndicator != null) stepIndicator.text = "3 / 3";
        if (nextButton != null)
        {
            nextButton.gameObject.SetActive(true);
            nextButton.interactable = true;
        }
    }

    public void OnSkipClicked()
    {
        if (Time.unscaledTime - _lastClickTime < 0.2f) return;
        _lastClickTime = Time.unscaledTime;
        Debug.Log("[InteractiveTutorialController] OnSkipClicked");

        AudioManager.Instance?.PlayButtonClick();
        CompleteBasicTutorial();
    }

    private void CompleteBasicTutorial()
    {
        _waitingForMove = false;
        StopListeningForMove();
        PlayerPrefs.SetInt(KEY_BASIC_DONE, 1);
        PlayerPrefs.Save();
        if (dialoguePanel != null) dialoguePanel.SetActive(false);
        if (targetHighlight != null) targetHighlight.gameObject.SetActive(false);
        if (handPointer != null) handPointer.gameObject.SetActive(false);
        tutorialRoot.SetActive(false);
    }

    private void TryShowMechanicIntro(LevelData data)
    {
        if (data == null) return;
        string key = null, mTitle = null, mDesc = null;

        if (data.oxygenLeaks != null && data.oxygenLeaks.Count > 0 && PlayerPrefs.GetInt("Tutorial_Mech_Leak", 0) == 0)
        {
            key = "Tutorial_Mech_Leak";
            mTitle = "OXYGEN LEAK!";
            mDesc = "Seal oxygen leaks before your oxygen runs out!";
        }
        else if (data.gates != null && data.gates.Count > 0 && PlayerPrefs.GetInt("Tutorial_Mech_Gate", 0) == 0)
        {
            key = "Tutorial_Mech_Gate";
            mTitle = "PRESSURE & GATES!";
            mDesc = "Keep pressure in the safe range to open locked gates.";
        }
        else if (data.abyssalDarkness > 0.01f && PlayerPrefs.GetInt("Tutorial_Mech_Sonar", 0) == 0)
        {
            key = "Tutorial_Mech_Sonar";
            mTitle = "SONAR SCANNER!";
            mDesc = "Use Sonar to reveal hidden hazards in the deep ocean!";
        }
        else if (data.ancientRunes != null && data.ancientRunes.Count > 0 && PlayerPrefs.GetInt("Tutorial_Mech_Runes", 0) == 0)
        {
            key = "Tutorial_Mech_Runes";
            mTitle = "ANCIENT RUNES!";
            mDesc = "Route water through matching runes to unlock temple seals.";
        }

        if (key == null || mechanicPopup == null) return;
        PlayerPrefs.SetInt(key, 1);
        PlayerPrefs.Save();

        tutorialRoot.SetActive(true);
        if (dialoguePanel != null) dialoguePanel.SetActive(false);
        mechanicPopup.SetActive(true);
        if (mechanicTitleText != null) mechanicTitleText.text = mTitle;
        if (mechanicDescriptionText != null) mechanicDescriptionText.text = mDesc;
    }

    public void OnGotItClicked()
    {
        if (Time.unscaledTime - _lastClickTime < 0.2f) return;
        _lastClickTime = Time.unscaledTime;

        AudioManager.Instance?.PlayButtonClick();
        if (mechanicPopup != null) mechanicPopup.SetActive(false);
        tutorialRoot.SetActive(false);
    }

    private void Update()
    {
        if (_waitingForMove && _trackedTile != null && _cam != null)
        {
            Vector3 screenPos = _cam.WorldToScreenPoint(_trackedTile.transform.position);
            if (targetHighlight != null) targetHighlight.position = screenPos;
            if (handPointer != null) handPointer.position = screenPos + new Vector3(28f, -28f, 0f);
        }
    }

    private PipeTile FindFirstRotatablePipe()
    {
        var tiles = FindObjectsOfType<PipeTile>();
        foreach (var t in tiles)
        {
            if (t != null && t.gameObject.activeInHierarchy) return t;
        }
        return null;
    }

    private void OnDestroy()
    {
        StopListeningForMove();
    }

    private void StopListeningForMove()
    {
        if (_subscribedMoveManager != null)
        {
            _subscribedMoveManager.OnMoveCountChanged -= HandleMoveUsed;
        }
        _subscribedMoveManager = null;
    }
}
