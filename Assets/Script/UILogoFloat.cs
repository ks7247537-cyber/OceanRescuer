using UnityEngine;

/// <summary>
/// Lightweight idle vertical floating + gentle breathing animation for the Main Menu logo.
/// Preserves and restores the designer-configured base anchoredPosition and localScale.
/// </summary>
public class UILogoFloat : MonoBehaviour
{
    [Header("Idle Float & Breath Settings (Inspector Editable)")]
    [SerializeField] private bool enableAnimation = true;
    [SerializeField] private float floatAmplitude = 6f;
    [SerializeField] private float floatSpeed = 1.6f;
    [SerializeField] private float scaleAmplitude = 0.015f;
    [SerializeField] private float scaleSpeed = 1.2f;

    private RectTransform _rt;
    private Vector2 _basePos;
    private Vector3 _baseScale = Vector3.one;
    private bool _captured;

    private void Awake()
    {
        _rt = GetComponent<RectTransform>();
        CaptureBase();
    }

    private void CaptureBase()
    {
        if (_captured) return;
        if (_rt != null) _basePos = _rt.anchoredPosition;
        _baseScale = transform.localScale;
        _captured = true;
    }

    private void OnEnable() => CaptureBase();

    private void OnDisable()
    {
        if (!_captured) return;
        if (_rt != null) _rt.anchoredPosition = _basePos;
        transform.localScale = _baseScale;
    }

    private void Update()
    {
        if (!enableAnimation) return;
        float t = Time.unscaledTime;
        if (_rt != null && floatAmplitude > 0f)
        {
            float dy = Mathf.Sin(t * floatSpeed) * floatAmplitude;
            _rt.anchoredPosition = _basePos + new Vector2(0f, dy);
        }
        if (scaleAmplitude > 0f)
        {
            float s = 1f + Mathf.Sin(t * scaleSpeed) * scaleAmplitude;
            transform.localScale = _baseScale * s;
        }
    }
}
