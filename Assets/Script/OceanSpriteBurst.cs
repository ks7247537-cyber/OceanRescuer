using System.Collections;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Short, non-interactive sprite feedback within the existing UI canvas.</summary>
public static class OceanSpriteBurst
{
    public static IEnumerator Play(RectTransform origin, Sprite sprite, float size, float duration,
        float startScale, float endScale, Vector2 drift, Color tint)
    {
        if (origin == null || sprite == null || duration <= 0f) yield break;

        var canvas = origin.GetComponentInParent<Canvas>();
        if (canvas == null) yield break;

        var effect = new GameObject("Ocean feedback", typeof(RectTransform), typeof(CanvasRenderer), typeof(Image));
        var parent = canvas.transform as RectTransform;
        var rect = (RectTransform)effect.transform;
        rect.SetParent(parent, false);
        rect.position = origin.position;
        rect.sizeDelta = Vector2.one * size;
        Vector3 startPosition = rect.localPosition;
        var image = effect.GetComponent<Image>();
        image.sprite = sprite;
        image.raycastTarget = false;
        image.preserveAspect = true;

        // The canvas owns the effect. The timed fallback also handles a coroutine
        // cancelled by its caller before the final frame.
        var cleanup = effect.AddComponent<OceanFeedbackLifetime>();
        cleanup.Duration = duration;

        float elapsed = 0f;
        while (elapsed < duration && effect != null)
        {
            float t = Mathf.Clamp01(elapsed / duration);
            float ease = 1f - (1f - t) * (1f - t);
            rect.localScale = Vector3.one * Mathf.Lerp(startScale, endScale, ease);
            rect.localPosition = startPosition + (Vector3)(drift * ease);
            Color color = tint;
            color.a *= Mathf.Min(t * 8f, 1f) * (1f - t * t);
            image.color = color;
            elapsed += Time.unscaledDeltaTime;
            yield return null;
        }

        if (effect != null) Object.Destroy(effect);
    }
}

