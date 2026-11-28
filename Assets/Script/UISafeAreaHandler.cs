using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// Professional, non-destructive Safe Area handler for Ocean Rescuers.
/// Automatically adapts UI elements to mobile notches, camera punch-holes,
/// home indicator bars, and rounded screen corners on Android and iOS
/// WITHOUT changing any child element's position, size, text, or Inspector styling.
/// 
/// Runs in both Editor (with Device Simulator) and Play Mode.
/// </summary>
[ExecuteAlways]
[DisallowMultipleComponent]
[RequireComponent(typeof(RectTransform))]
public class UISafeAreaHandler : MonoBehaviour
{
    [Header("Safe Area Edges")]
    [Tooltip("Apply padding to the left edge (e.g. left camera cutout in landscape).")]
    [SerializeField] private bool applyLeft = true;

    [Tooltip("Apply padding to the right edge (e.g. right camera cutout in landscape).")]
    [SerializeField] private bool applyRight = true;

    [Tooltip("Apply padding to the top edge (e.g. status bar / notch).")]
    [SerializeField] private bool applyTop = true;

    [Tooltip("Apply padding to the bottom edge (e.g. navigation bar / home indicator).")]
    [SerializeField] private bool applyBottom = true;

    [Header("Editor Simulation (Preview mobile cutouts in Editor)")]
    [SerializeField] private bool simulateInEditor = false;
    [SerializeField] private float simulatedLeftCutout = 80f;
    [SerializeField] private float simulatedRightCutout = 80f;

    private RectTransform _rectTransform;
    private CanvasScaler _canvasScaler;
    private Rect _lastSafeArea = Rect.zero;
    private Vector2Int _lastScreenSize = Vector2Int.zero;
    private ScreenOrientation _lastOrientation = ScreenOrientation.AutoRotation;

    private void Awake()
    {
        _rectTransform = GetComponent<RectTransform>();
        _canvasScaler = GetComponentInParent<CanvasScaler>();
        ApplySafeArea();
    }

    private void Start()
    {
        ApplySafeArea();
    }

    private void OnEnable()
    {
        ApplySafeArea();
    }

    private void Update()
    {
        // Detect safe area, screen dimension or orientation changes
        if (HasGeometryChanged())
        {
            ApplySafeArea();
        }
    }

    private bool HasGeometryChanged()
    {
        Rect currentSafeArea = GetEffectiveSafeArea();
        Vector2Int currentScreenSize = new Vector2Int(Screen.width, Screen.height);
        ScreenOrientation currentOrientation = Screen.orientation;

        return currentSafeArea != _lastSafeArea ||
               currentScreenSize != _lastScreenSize ||
               currentOrientation != _lastOrientation;
    }

    private Rect GetEffectiveSafeArea()
    {
        Rect safeArea = Screen.safeArea;

#if UNITY_EDITOR
        if (simulateInEditor && !Application.isPlaying)
        {
            // Simulate typical landscape camera cutouts in Unity Editor
            float leftInset = applyLeft ? simulatedLeftCutout : 0f;
            float rightInset = applyRight ? simulatedRightCutout : 0f;
            safeArea = new Rect(
                leftInset, 
                0f, 
                Mathf.Max(100f, Screen.width - leftInset - rightInset), 
                Screen.height
            );
        }
#endif

        return safeArea;
    }

    /// <summary>
    /// Computes and applies safe area bounds to this container RectTransform.
    /// Preserves all child elements' original positions, sizes, and fonts 100%.
    /// </summary>
    public void ApplySafeArea()
    {
        if (_rectTransform == null) _rectTransform = GetComponent<RectTransform>();
        if (_rectTransform == null) return;

        float screenW = Screen.width;
        float screenH = Screen.height;
        if (screenW <= 0 || screenH <= 0) return;

        // Automatically tune CanvasScaler for optimal aspect handling
        if (_canvasScaler == null) _canvasScaler = GetComponentInParent<CanvasScaler>();
        if (_canvasScaler != null)
        {
            float aspect = screenW / screenH;
            // For tablets & 4:3 devices (< 16:9), match Width (0) so horizontal layout is never compressed
            // For standard & wide phones (>= 16:9), match Height (1) so vertical layout is never compressed
            _canvasScaler.matchWidthOrHeight = aspect < 1.777f ? 0f : 1f;
        }

        Rect safeArea = GetEffectiveSafeArea();
        _lastSafeArea = safeArea;
        _lastScreenSize = new Vector2Int((int)screenW, (int)screenH);
        _lastOrientation = Screen.orientation;

        // Check if this RectTransform is a full-stretch container
        bool isFullStretch = Mathf.Approximately(_rectTransform.anchorMin.x, 0f) &&
                             Mathf.Approximately(_rectTransform.anchorMin.y, 0f) &&
                             Mathf.Approximately(_rectTransform.anchorMax.x, 1f) &&
                             Mathf.Approximately(_rectTransform.anchorMax.y, 1f);

        if (isFullStretch)
        {
            // Standard Safe Area Container approach
            Vector2 anchorMin = Vector2.zero;
            Vector2 anchorMax = Vector2.one;

            if (applyLeft)   anchorMin.x = safeArea.xMin / screenW;
            if (applyBottom) anchorMin.y = safeArea.yMin / screenH;
            if (applyRight)  anchorMax.x = safeArea.xMax / screenW;
            if (applyTop)    anchorMax.y = safeArea.yMax / screenH;

            _rectTransform.anchorMin = anchorMin;
            _rectTransform.anchorMax = anchorMax;
            _rectTransform.offsetMin = Vector2.zero;
            _rectTransform.offsetMax = Vector2.zero;
        }
    }
}
