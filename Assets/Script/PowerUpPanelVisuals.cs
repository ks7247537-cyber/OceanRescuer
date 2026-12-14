using System.Collections;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// Inspector-editable visual and animation controller for the gameplay PowerUpPanel.
/// Manages subtle supporting dock background visibility, Undo disabled state,
/// and event-driven animations (Undo backward spin, Hint bulb glow, Wrench swing,
/// ExtraMoves flying golden stars -> Moves counter bounce, and Sonar radar sweep).
/// Never overwrites manual Inspector sprites, fonts, sizes, or layout.
/// </summary>
public class PowerUpPanelVisuals : MonoBehaviour
{
    public enum LayoutControlMode { AutoResponsive, ManualCustom }

    [Header("Layout Mode (Inspector Editable)")]
    [SerializeField] private LayoutControlMode layoutMode = LayoutControlMode.AutoResponsive;
    [SerializeField] private HorizontalLayoutGroup buttonsLayoutGroup;

    [Header("Supporting Dock Surface (Editable / Toggleable)")]
    [SerializeField] private bool showSupportingSurface = true;
    [SerializeField] private Image supportingSurfaceImage;

    [Header("Undo Visuals & Animation")]
    [SerializeField] private Button undoButton;
    [SerializeField] private CanvasGroup undoCanvasGroup;
    [SerializeField] private RectTransform undoIconRect;
    [SerializeField] private Image undoSelectedHighlight;
    [SerializeField, Range(0.2f, 1f)] private float undoDisabledAlpha = 0.48f;
    [SerializeField] private bool enableUndoSpin = true;
    [SerializeField, Min(0.05f)] private float undoSpinDuration = 0.25f;

    [Header("Sonar Radar Sweep")]
    [SerializeField] private bool enableRadarSweep = true;
    [SerializeField] private RectTransform sonarRadarSweep;
    [SerializeField, Range(-360f, 360f)] private float radarSweepSpeed = -75f;

    [Header("Hint & Wrench Animations")]
    [SerializeField] private RectTransform hintIconRect;
    [SerializeField] private Image hintSelectedHighlight;
    [SerializeField] private RectTransform wrenchIconRect;
    [SerializeField, Min(0.05f)] private float wrenchSwingDuration = 0.30f;

    [Header("Extra Moves Star Particles -> Moves Counter")]
    [SerializeField] private bool enableExtraMovesParticles = true;
    [SerializeField] private RectTransform extraMovesOrigin;
    [SerializeField] private RectTransform movesCounterTarget;
    [SerializeField] private Sprite starParticleSprite;
    [SerializeField, Range(1, 6)] private int starParticleCount = 3;
    [SerializeField, Min(0.15f)] private float starFlyDuration = 0.48f;

    private Coroutine _undoAnim;
    private Coroutine _hintAnim;
    private Coroutine _wrenchAnim;
    private Quaternion _undoBaseRot = Quaternion.identity;
    private Quaternion _wrenchBaseRot = Quaternion.identity;
    private Vector3 _hintBaseScale = Vector3.one;
    private Vector3 _movesBaseScale = Vector3.one;

    private void Awake()
    {
        ApplyLayoutMode();
        ApplySurfaceVisibility();
        if (undoIconRect != null) _undoBaseRot = undoIconRect.localRotation;
        if (wrenchIconRect != null) _wrenchBaseRot = wrenchIconRect.localRotation;
        if (hintIconRect != null) _hintBaseScale = hintIconRect.localScale;
        if (movesCounterTarget != null) _movesBaseScale = movesCounterTarget.localScale;
    }

    private void OnValidate()
    {
        ApplyLayoutMode();
        ApplySurfaceVisibility();
    }

    public void ApplyLayoutMode()
    {
        if (buttonsLayoutGroup != null)
        {
            buttonsLayoutGroup.enabled = (layoutMode == LayoutControlMode.AutoResponsive);
        }
    }

    private void Update()
    {
        if (enableRadarSweep && sonarRadarSweep != null && sonarRadarSweep.gameObject.activeInHierarchy)
        {
            sonarRadarSweep.Rotate(0f, 0f, radarSweepSpeed * Time.unscaledDeltaTime);
        }
    }

    public void ApplySurfaceVisibility()
    {
        if (buttonsLayoutGroup != null)
        {
            Transform sonarTr = buttonsLayoutGroup.transform.Find("SonarButton");
            if (sonarTr != null)
            {
                bool sonarSupported = DeepOceanSonarHUD.Instance != null && DeepOceanSonarHUD.Instance.IsSonarSupportedInCurrentLevel();
                sonarTr.gameObject.SetActive(sonarSupported);
            }
        }

        if (supportingSurfaceImage != null)
        {
            supportingSurfaceImage.gameObject.SetActive(showSupportingSurface);
            if (showSupportingSurface && layoutMode == LayoutControlMode.AutoResponsive && buttonsLayoutGroup != null)
            {
                int visibleCount = 0;
                Transform row = buttonsLayoutGroup.transform;
                for (int i = 0; i < row.childCount; i++)
                {
                    if (row.GetChild(i).gameObject.activeSelf) visibleCount++;
                }
                if (visibleCount > 0)
                {
                    float width = visibleCount * 136f + Mathf.Max(0, visibleCount - 1) * buttonsLayoutGroup.spacing + 64f;
                    var rt = supportingSurfaceImage.rectTransform;
                    rt.sizeDelta = new Vector2(width, rt.sizeDelta.y);
                }
            }
        }
    }

    public void UpdateUndoState(bool canUndo)
    {
        if (undoButton != null) undoButton.interactable = canUndo;
        if (undoCanvasGroup != null) undoCanvasGroup.alpha = canUndo ? 1f : undoDisabledAlpha;
    }

    public void PlayUndoEffect()
    {
        if (!enableUndoSpin || undoIconRect == null || !gameObject.activeInHierarchy) return;
        if (_undoAnim != null) StopCoroutine(_undoAnim);
        _undoAnim = StartCoroutine(SpinRoutine(undoIconRect, 45f, undoSpinDuration));
    }

    public void PlayHintEffect()
    {
        if (hintIconRect == null || !gameObject.activeInHierarchy) return;
        if (_hintAnim != null) StopCoroutine(_hintAnim);
        _hintAnim = StartCoroutine(PulseHighlightRoutine(hintIconRect, hintSelectedHighlight, 0.35f));
    }

    public void PlayWrenchEffect()
    {
        if (wrenchIconRect == null || !gameObject.activeInHierarchy) return;
        if (_wrenchAnim != null) StopCoroutine(_wrenchAnim);
        _wrenchAnim = StartCoroutine(SwingRoutine(wrenchIconRect, wrenchSwingDuration));
    }

    public void PlayExtraMovesEffect()
    {
        if (!enableExtraMovesParticles || extraMovesOrigin == null || movesCounterTarget == null || starParticleSprite == null)
            return;
        if (!gameObject.activeInHierarchy) return;
        StartCoroutine(FlyStarsRoutine());
    }

    private IEnumerator SpinRoutine(RectTransform target, float angleDeg, float duration)
    {
        Quaternion baseRot = target == undoIconRect ? _undoBaseRot : target.localRotation;
        float elapsed = 0f;
        while (elapsed < duration)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / duration);
            float z = Mathf.Sin(t * Mathf.PI) * angleDeg;
            target.localRotation = baseRot * Quaternion.Euler(0f, 0f, z);
            yield return null;
        }
        target.localRotation = baseRot;
    }

    private IEnumerator SwingRoutine(RectTransform target, float duration)
    {
        Quaternion baseRot = target == wrenchIconRect ? _wrenchBaseRot : target.localRotation;
        float elapsed = 0f;
        while (elapsed < duration)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / duration);
            float z = Mathf.Sin(t * Mathf.PI * 2f) * 24f;
            target.localRotation = baseRot * Quaternion.Euler(0f, 0f, z);
            yield return null;
        }
        target.localRotation = baseRot;
    }

    private IEnumerator PulseHighlightRoutine(RectTransform icon, Image highlight, float duration)
    {
        Vector3 baseScale = icon == hintIconRect ? _hintBaseScale : icon.localScale;
        if (highlight != null) highlight.gameObject.SetActive(true);
        float elapsed = 0f;
        while (elapsed < duration)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / duration);
            float s = 1f + 0.16f * Mathf.Sin(t * Mathf.PI);
            icon.localScale = baseScale * s;
            yield return null;
        }
        icon.localScale = baseScale;
        if (highlight != null) highlight.gameObject.SetActive(false);
    }

    private IEnumerator FlyStarsRoutine()
    {
        Canvas rootCanvas = GetComponentInParent<Canvas>();
        if (rootCanvas == null) yield break;

        for (int i = 0; i < starParticleCount; i++)
        {
            StartCoroutine(FlySingleStar(rootCanvas.transform, i * 0.06f));
        }

        yield return new WaitForSecondsRealtime(starFlyDuration);

        // Subtle bounce on Moves counter when stars arrive
        float bElapsed = 0f;
        const float bDur = 0.22f;
        while (bElapsed < bDur && movesCounterTarget != null)
        {
            bElapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(bElapsed / bDur);
            float s = 1f + 0.18f * Mathf.Sin(t * Mathf.PI);
            movesCounterTarget.localScale = _movesBaseScale * s;
            yield return null;
        }
        if (movesCounterTarget != null) movesCounterTarget.localScale = _movesBaseScale;
    }

    private IEnumerator FlySingleStar(Transform canvasRoot, float delay)
    {
        if (delay > 0f) yield return new WaitForSecondsRealtime(delay);

        var go = new GameObject("ExtraMoves_StarFX", typeof(RectTransform), typeof(CanvasRenderer), typeof(Image));
        go.transform.SetParent(canvasRoot, false);
        var img = go.GetComponent<Image>();
        img.sprite = starParticleSprite;
        img.preserveAspect = true;
        img.raycastTarget = false;

        var rt = go.GetComponent<RectTransform>();
        rt.sizeDelta = new Vector2(36f, 36f);
        Vector3 startPos = extraMovesOrigin.position + new Vector3(Random.Range(-18f, 18f), Random.Range(-10f, 10f), 0f);
        Vector3 endPos = movesCounterTarget.position;
        Vector3 midPos = (startPos + endPos) * 0.5f + new Vector3(-60f, 80f, 0f);

        float elapsed = 0f;
        while (elapsed < starFlyDuration)
        {
            elapsed += Time.unscaledDeltaTime;
            float t = Mathf.Clamp01(elapsed / starFlyDuration);
            float ease = t * t * (3f - 2f * t);
            Vector3 p1 = Vector3.Lerp(startPos, midPos, ease);
            Vector3 p2 = Vector3.Lerp(midPos, endPos, ease);
            rt.position = Vector3.Lerp(p1, p2, ease);
            rt.Rotate(0f, 0f, 360f * Time.unscaledDeltaTime);
            yield return null;
        }

        Destroy(go);
    }
}
