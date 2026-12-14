using System.Collections;
using UnityEngine;

/// <summary>
/// Lightweight, unscaled-time popup open/close animator that works when Time.timeScale == 0
/// and preserves designer-configured base transforms.
/// </summary>
public class UIPopupAnimator : MonoBehaviour
{
    [Header("Animation Settings (Inspector Editable)")]
    [SerializeField] private bool enableAnimations = true;
    [SerializeField] private float openDuration = 0.28f;
    [SerializeField] private float overshootScale = 1.06f;
    [SerializeField] private float closeDuration = 0.18f;

    [Header("Optional Targets")]
    [SerializeField] private Transform targetTransform;
    [SerializeField] private CanvasGroup canvasGroup;

    private Vector3 baseScale = Vector3.one;
    private bool baseCaptured;
    private Coroutine activeRoutine;

    private void Awake()
    {
        if (targetTransform == null) targetTransform = transform;
        if (canvasGroup == null) canvasGroup = GetComponent<CanvasGroup>();
        CaptureBaseTransform();
    }

    private void CaptureBaseTransform()
    {
        if (!baseCaptured && targetTransform != null)
        {
            baseScale = targetTransform.localScale;
            baseCaptured = true;
        }
    }

    private void OnEnable()
    {
        CaptureBaseTransform();
        if (!enableAnimations || targetTransform == null)
        {
            if (targetTransform != null) targetTransform.localScale = baseScale;
            if (canvasGroup != null) canvasGroup.alpha = 1f;
            return;
        }

        if (activeRoutine != null) StopCoroutine(activeRoutine);
        activeRoutine = StartCoroutine(AnimateOpen());
    }

    private void OnDisable()
    {
        if (activeRoutine != null)
        {
            StopCoroutine(activeRoutine);
            activeRoutine = null;
        }
        if (baseCaptured && targetTransform != null)
        {
            targetTransform.localScale = baseScale;
        }
        if (canvasGroup != null)
        {
            canvasGroup.alpha = 1f;
        }
    }

    private IEnumerator AnimateOpen()
    {
        float half = Mathf.Max(0.05f, openDuration * 0.65f);
        float settle = Mathf.Max(0.04f, openDuration - half);
        float t = 0f;

        Vector3 startScale = baseScale * 0.84f;
        Vector3 peakScale = baseScale * overshootScale;
        targetTransform.localScale = startScale;
        if (canvasGroup != null) canvasGroup.alpha = 0f;

        while (t < half)
        {
            t += Time.unscaledDeltaTime;
            float p = Mathf.Clamp01(t / half);
            float ease = 1f - Mathf.Pow(1f - p, 3f);
            targetTransform.localScale = Vector3.LerpUnclamped(startScale, peakScale, ease);
            if (canvasGroup != null) canvasGroup.alpha = Mathf.Clamp01(p * 1.4f);
            yield return null;
        }

        t = 0f;
        while (t < settle)
        {
            t += Time.unscaledDeltaTime;
            float p = Mathf.Clamp01(t / settle);
            targetTransform.localScale = Vector3.LerpUnclamped(peakScale, baseScale, p);
            if (canvasGroup != null) canvasGroup.alpha = 1f;
            yield return null;
        }

        targetTransform.localScale = baseScale;
        if (canvasGroup != null) canvasGroup.alpha = 1f;
        activeRoutine = null;
    }

    public void PlayCloseAndDisable()
    {
        if (!enableAnimations || !gameObject.activeInHierarchy)
        {
            gameObject.SetActive(false);
            return;
        }
        if (activeRoutine != null) StopCoroutine(activeRoutine);
        activeRoutine = StartCoroutine(AnimateClose());
    }

    private IEnumerator AnimateClose()
    {
        float dur = Mathf.Max(0.05f, closeDuration);
        float t = 0f;
        Vector3 endScale = baseScale * 0.86f;
        while (t < dur)
        {
            t += Time.unscaledDeltaTime;
            float p = Mathf.Clamp01(t / dur);
            targetTransform.localScale = Vector3.LerpUnclamped(baseScale, endScale, p);
            if (canvasGroup != null) canvasGroup.alpha = 1f - p;
            yield return null;
        }
        targetTransform.localScale = baseScale;
        if (canvasGroup != null) canvasGroup.alpha = 1f;
        activeRoutine = null;
        gameObject.SetActive(false);
    }
}
