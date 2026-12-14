using UnityEngine;
using System.Collections;
using TMPro;

/// <summary>
/// Gate & Obstacle Component for Ocean Rescuers.
/// Supports:
/// 1. Locked Gate: Starts locked, opens when linked valve is ON.
/// 2. Pressure Gate: Opens when required water pressure is achieved.
/// 3. Electric Gate: Energized & opened by Jellyfish electric shock!
/// 4. Breakable Rock: Cleared & destroyed by Turtle shell smash!
/// 5. Inked Hazard: Temporarily neutralized & disabled by Octopus ink!
/// Supports mouse click and Android touch input.
/// </summary>
public class GateComponent : MonoBehaviour
{
    [Header("Gate Configuration")]
    public GateType gateType = GateType.LockedGate;
    public Vector2Int gridPos;
    public bool isOpen = false;

    [Tooltip("For Pressure Gate: Minimum connected pipes upstream required to open")]
    public int requiredPressure = 5;

    [Tooltip("For Locked Gate: Linked valve coordinates that trigger opening (-1,-1 if none)")]
    public Vector2Int linkedValvePos = new Vector2Int(-1, -1);

    [Header("Visual References (Inspector Editable)")]
    public SpriteRenderer barrierRenderer;
    public SpriteRenderer badgeRenderer;
    public Sprite lockedSprite;
    public Sprite unlockedSprite;

    private SpriteRenderer _barrierSr => barrierRenderer;
    private SpriteRenderer _badgeSr => badgeRenderer;
    private TextMeshPro _pressureText;
    private TextMeshPro _hintText;

    private Sprite _spriteLocked;
    private Sprite _spriteUnlocked;
    private Sprite _spriteGoldShield;
    private Sprite _spriteBlueShield;
    private Sprite _spriteLightning;
    private Sprite _spriteBarrier;
    private Sprite _spriteRedObstacle;
    private Sprite _spriteRocks;
    private Coroutine _animCoroutine;
    private Coroutine _hintCoroutine;
    private float _lastBlockedPulseTime = -10f;

    public bool IsOpen => isOpen;

    private void Awake()
    {
        SetupComponents();
    }

    private void Start()
    {
        UpdateVisuals(immediate: true);
    }

    private void SetupComponents()
    {
        if (lockedSprite == null)   lockedSprite   = Resources.Load<Sprite>("Sprites/icon_locked");
        if (unlockedSprite == null) unlockedSprite = Resources.Load<Sprite>("Sprites/icon_unlocked");
        _spriteLocked      = lockedSprite;
        _spriteUnlocked    = unlockedSprite;
        _spriteGoldShield  = Resources.Load<Sprite>("Sprites/icon_locked_gold_shield");
        _spriteBlueShield  = Resources.Load<Sprite>("Sprites/icon_locked_blue_shield");
        _spriteLightning   = Resources.Load<Sprite>("Sprites/powerup_lightning");
        _spriteBarrier     = Resources.Load<Sprite>("Sprites/obstacle");
        _spriteRedObstacle = Resources.Load<Sprite>("Sprites/red_obstacle");
        _spriteRocks       = Resources.Load<Sprite>("Sprites/rocks_blue");

        // Collider for touch / tap interaction on Android & mouse
        var col = GetComponent<Collider2D>();
        if (col == null)
        {
            var box = gameObject.AddComponent<BoxCollider2D>();
            box.size = new Vector2(0.9f, 0.9f);
        }

        // Barrier renderer (physical obstacle on pipe)
        if (barrierRenderer == null) barrierRenderer = GetComponent<SpriteRenderer>();
        if (barrierRenderer == null) barrierRenderer = gameObject.AddComponent<SpriteRenderer>();
        barrierRenderer.sortingOrder = 7;
        // Compact scale: ~25% of tile so it sits neatly on the pipe coupling without covering the pipe
        transform.localScale = new Vector3(0.25f, 0.25f, 1f);

        // Assign sprite depending on type
        if (gateType == GateType.BreakableRock)
        {
            barrierRenderer.sprite = _spriteRocks != null ? _spriteRocks : _spriteBarrier;
        }
        else
        {
            barrierRenderer.sprite = _spriteBarrier;
        }

        // Badge child (lock icon, shield, or power symbol)
        var badgeObj = transform.Find("GateBadge");
        if (badgeObj == null)
        {
            var go = new GameObject("GateBadge");
            go.transform.SetParent(transform, false);
            badgeRenderer = go.AddComponent<SpriteRenderer>();
            badgeRenderer.sortingOrder = 8;
            go.transform.localScale = new Vector3(1f, 1f, 1f);
            go.transform.localPosition = new Vector3(0f, 0f, -0.1f);
        }
        else
        {
            badgeRenderer = badgeObj.GetComponent<SpriteRenderer>();
        }

        EnsurePressureText();
    }

    private void EnsurePressureText()
    {
        if (gateType != GateType.PressureGate) return;
        if (_pressureText == null)
        {
            var textObj = transform.Find("PressureText");
            if (textObj == null)
            {
                var tgo = new GameObject("PressureText");
                tgo.transform.SetParent(transform, false);
                _pressureText = tgo.AddComponent<TextMeshPro>();
            }
            else
            {
                _pressureText = textObj.GetComponent<TextMeshPro>();
            }
        }
        if (_pressureText != null)
        {
            float inv = transform.localScale.x > 0.01f ? (1f / transform.localScale.x) : 1f;
            _pressureText.transform.localScale = Vector3.one * inv;
            _pressureText.transform.localPosition = new Vector3(0f, -0.34f * inv, -0.25f);
            _pressureText.fontSize = 1.65f;
            _pressureText.fontStyle = FontStyles.Bold;
            _pressureText.alignment = TextAlignmentOptions.Center;
            _pressureText.enableWordWrapping = false;
            _pressureText.overflowMode = TextOverflowModes.Overflow;
            _pressureText.sortingOrder = 15;
            _pressureText.color = new Color(1f, 0.92f, 0.45f, 1f);
            _pressureText.outlineWidth = 0.28f;
            _pressureText.outlineColor = new Color32(4, 16, 40, 245);
            _pressureText.text = $"P:{requiredPressure}";
        }
    }

    private void Update()
    {
        HandleTouchInput();
    }

    private void HandleTouchInput()
    {
        if (isOpen) return;
        if (UIInputGuard.IsWorldInputBlocked()) return;

        Vector2? inputPos = null;
        if (Input.touchCount > 0)
        {
            var touch = Input.GetTouch(0);
            if (touch.phase == TouchPhase.Began)
            {
                inputPos = touch.position;
            }
        }
        else if (Input.GetMouseButtonDown(0))
        {
            inputPos = Input.mousePosition;
        }

        if (inputPos.HasValue && Camera.main != null)
        {
            Vector2 wp = Camera.main.ScreenToWorldPoint(inputPos.Value);
            var hit = Physics2D.OverlapPoint(wp);
            if (hit != null && (hit.gameObject == gameObject || hit.transform.IsChildOf(transform)))
            {
                OnGateTapped();
            }
        }
    }

    private void OnMouseDown()
    {
        if (UIInputGuard.IsWorldInputBlocked()) return;

        OnGateTapped();
    }

    private int _lastTapFrame = -1;

    public void OnGateTapped()
    {
        if (Time.frameCount == _lastTapFrame) return;
        _lastTapFrame = Time.frameCount;

        if (isOpen)
        {
            RotatePipeUnderneath();
            return;
        }

        if (gateType == GateType.BreakableRock ||
            gateType == GateType.InkedHazard ||
            gateType == GateType.ElectricGate)
        {
            CreatureAbilityController.Instance?.TryUseAbilityOnGate(this);
            return;
        }

        if (gateType == GateType.PressureGate)
        {
            ShowHint($"<color=#FFE66D>Flow Needed: {requiredPressure} Pipes</color>");
        }
        else if (gateType == GateType.LockedGate)
        {
            ShowHint("<color=#FF7B7B>Open Linked Red Valve!</color>");
        }

        RotatePipeUnderneath();
    }

    public void UnlockOrBreakDirectly()
    {
        if (isOpen) return;

        switch (gateType)
        {
            case GateType.BreakableRock:
                AudioManager.Instance?.PlayButtonClick();
                ShowHint("<color=#5CE1E6>Rock Smashed!</color>");
                break;
            case GateType.ElectricGate:
                AudioManager.Instance?.PlayButtonClick();
                ShowHint("<color=#5CE1E6>Gate Discharged!</color>");
                break;
            case GateType.LockedGate:
                AudioManager.Instance?.PlayWaterFlow();
                ShowHint("<color=#5CE1E6>Gate Unlocked!</color>");
                break;
            case GateType.PressureGate:
                AudioManager.Instance?.PlayWaterFlow();
                ShowHint("<color=#5CE1E6>Pressure Released!</color>");
                break;
            case GateType.InkedHazard:
                AudioManager.Instance?.PlayWaterFlow();
                ShowHint("<color=#5CE1E6>Hazard Cleared!</color>");
                break;
            default:
                AudioManager.Instance?.PlayWaterFlow();
                ShowHint("<color=#5CE1E6>Unlocked!</color>");
                break;
        }

        SetOpen(true);
        FlowManager.Instance?.RunFlow();
    }

    private void RotatePipeUnderneath()
    {
        var grid = GridManager.Instance != null ? GridManager.Instance : FindObjectOfType<GridManager>();
        if (grid != null)
        {
            var pipe = grid.GetTileAt(gridPos.x, gridPos.y);
            if (pipe != null)
            {
                pipe.Rotate();
            }
        }
    }

    public void InteractWithAbility()
    {
        if (isOpen) return;

        // Route tap to CreatureAbilityController
        if (CreatureAbilityController.Instance != null)
        {
            CreatureAbilityController.Instance.TryUseAbilityOnGate(this);
        }
    }

    /// <summary>
    /// Briefly highlights this gate when water reaches it and is blocked.
    /// </summary>
    public void ShowBlockedFlowPulse()
    {
        if (isOpen || !gameObject.activeInHierarchy) return;
        if (Time.unscaledTime - _lastBlockedPulseTime < 2.5f) return;
        _lastBlockedPulseTime = Time.unscaledTime;

        string msg = gateType switch
        {
            GateType.PressureGate => $"<color=#FFE66D>Need {requiredPressure} Pipes</color>",
            GateType.ElectricGate => "<color=#5CE1E6>Tap with Jellyfish</color>",
            GateType.BreakableRock => "<color=#5CE1E6>Tap with Turtle</color>",
            GateType.InkedHazard => "<color=#5CE1E6>Tap with Octopus</color>",
            GateType.LockedGate => "<color=#FF7B7B>Open Linked Valve</color>",
            GateType.PressureLockGate => "<color=#FFE66D>Match Safe PSI</color>",
            _ => "<color=#5CE1E6>Route Water to Rune/Seal</color>"
        };
        ShowHint(msg);
        StartCoroutine(BlockedGatePulseRoutine());
    }

    private IEnumerator BlockedGatePulseRoutine()
    {
        Vector3 baseScale = transform.localScale;
        float elapsed = 0f;
        const float dur = 0.26f;
        while (elapsed < dur)
        {
            elapsed += Time.deltaTime;
            float s = 1f + 0.15f * Mathf.Sin((elapsed / dur) * Mathf.PI);
            transform.localScale = baseScale * s;
            yield return null;
        }
        transform.localScale = baseScale;
    }

    public void ShowHint(string message)
    {
        if (!gameObject.activeInHierarchy) return;
        if (_hintCoroutine != null) StopCoroutine(_hintCoroutine);
        _hintCoroutine = StartCoroutine(ShowHintRoutine(message));
    }

    private IEnumerator ShowHintRoutine(string message)
    {
        if (_hintText == null)
        {
            var hgo = new GameObject("HintText");
            hgo.transform.SetParent(transform, false);
            float invScale = transform.localScale.x > 0.01f ? (1f / transform.localScale.x) : 1f;
            hgo.transform.localScale = Vector3.one * invScale;
            hgo.transform.localPosition = new Vector3(0f, 0.55f * invScale, -0.45f);
            _hintText = hgo.AddComponent<TextMeshPro>();
            _hintText.fontSize = 3.0f;
            _hintText.fontStyle = FontStyles.Bold;
            _hintText.alignment = TextAlignmentOptions.Center;
            _hintText.enableWordWrapping = false;
            _hintText.overflowMode = TextOverflowModes.Overflow;
            _hintText.sortingOrder = 32;
            _hintText.outlineWidth = 0.28f;
            _hintText.outlineColor = new Color32(4, 16, 40, 245);
        }

        _hintText.text = message;
        _hintText.color = new Color(1f, 0.92f, 0.4f, 1f);
        _hintText.gameObject.SetActive(true);

        float inv = transform.localScale.x > 0.01f ? (1f / transform.localScale.x) : 1f;
        Vector3 startPos = new Vector3(0f, 0.55f * inv, -0.45f);
        Vector3 endPos = new Vector3(0f, 0.85f * inv, -0.45f);
        float duration = 1.6f;
        float elapsed = 0f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;
            float t = Mathf.Clamp01(elapsed / duration);
            if (_hintText != null)
            {
                _hintText.transform.localPosition = Vector3.Lerp(startPos, endPos, t);
                float alpha = t < 0.7f ? 1f : Mathf.Clamp01(1f - (t - 0.7f) / 0.3f);
                _hintText.color = new Color(1f, 0.92f, 0.4f, alpha);
            }
            yield return null;
        }

        if (_hintText != null) _hintText.gameObject.SetActive(false);
    }

    public void SetOpen(bool open)
    {
        if (isOpen == open) return;
        isOpen = open;
        UpdateVisuals(immediate: false);
    }

    public bool EvaluatePressure(int currentPressure)
    {
        if (gateType != GateType.PressureGate) return isOpen;

        bool satisfied = currentPressure >= requiredPressure;
        SetOpen(satisfied);

        if (_pressureText != null)
        {
            _pressureText.text = satisfied 
                ? $"P:{currentPressure}/{requiredPressure} OK" 
                : $"P:{currentPressure}/{requiredPressure}";
            _pressureText.color = satisfied ? Color.cyan : Color.yellow;
        }

        return satisfied;
    }

    public void UpdateVisuals(bool immediate)
    {
        if (_barrierSr == null) return;

        var col = GetComponent<Collider2D>();
        if (col != null) col.enabled = !isOpen; // Disable collider when unlocked so clicks directly hit the pipe tile!

        if (isOpen)
        {
            // Hide the barrier square completely so unlocked pipes stay crisp and unblurred
            _barrierSr.enabled = false;
            if (_pressureText != null) _pressureText.gameObject.SetActive(false);

            if (_badgeSr != null)
            {
                _badgeSr.enabled = true;
                _badgeSr.sprite = _spriteUnlocked != null ? _spriteUnlocked : Resources.Load<Sprite>("Sprites/icon_unlocked");
                _badgeSr.color  = new Color(0.2f, 1.0f, 0.45f, 1.0f); // Radiant Emerald Green
                _badgeSr.sortingOrder = 10;
                _badgeSr.transform.localScale = Vector3.one * 0.9f;
            }
            return;
        }

        _barrierSr.enabled = true;
        if (gateType == GateType.PressureGate) EnsurePressureText();
        if (_pressureText != null) _pressureText.gameObject.SetActive(gateType == GateType.PressureGate);

        switch (gateType)
        {
            case GateType.LockedGate:
                _barrierSr.sprite = _spriteBarrier != null ? _spriteBarrier : _spriteLocked;
                if (_badgeSr != null)
                {
                    _badgeSr.enabled = true;
                    _badgeSr.sprite = _spriteLocked;
                    _badgeSr.sortingOrder = 8;
                    _badgeSr.transform.localScale = Vector3.one;
                }
                ApplyVisualColors(Color.white, Color.white, immediate);
                break;

            case GateType.PressureGate:
                _barrierSr.sprite = _spriteBarrier;
                if (_badgeSr != null)
                {
                    _badgeSr.enabled = true;
                    _badgeSr.sprite = _spriteGoldShield;
                    _badgeSr.sortingOrder = 8;
                    _badgeSr.transform.localScale = Vector3.one;
                }
                ApplyVisualColors(new Color(0.95f, 0.72f, 0.2f, 1f), Color.white, immediate);
                break;

            case GateType.ElectricGate:
                _barrierSr.sprite = _spriteBarrier;
                if (_badgeSr != null)
                {
                    _badgeSr.enabled = true;
                    _badgeSr.sprite = _spriteLightning != null ? _spriteLightning : (_spriteBlueShield != null ? _spriteBlueShield : _spriteLocked);
                    _badgeSr.sortingOrder = 8;
                    _badgeSr.transform.localScale = Vector3.one;
                }
                ApplyVisualColors(new Color(0.20f, 0.80f, 1f, 1f), new Color(1f, 0.92f, 0.30f, 1f), immediate);
                break;

            case GateType.BreakableRock:
                _barrierSr.sprite = _spriteRocks != null ? _spriteRocks : _spriteBarrier;
                if (_badgeSr != null)
                {
                    // Keep rocks crisp without a confusing padlock icon overlaid on top
                    _badgeSr.enabled = false;
                }
                ApplyVisualColors(Color.white, Color.white, immediate);
                break;

            case GateType.InkedHazard:
                _barrierSr.sprite = _spriteRedObstacle != null ? _spriteRedObstacle : _spriteBarrier;
                if (_badgeSr != null)
                {
                    bool canOctopusClear = CreatureAbilityController.Instance != null
                        && CreatureAbilityController.Instance.activeCreature == CreatureType.Octopus;
                    _badgeSr.enabled = canOctopusClear && _spriteLocked != null;
                    _badgeSr.sprite = _spriteLocked;
                    _badgeSr.sortingOrder = 8;
                    _badgeSr.transform.localScale = Vector3.one;
                }
                ApplyVisualColors(new Color(0.95f, 0.32f, 0.40f, 1f), Color.white, immediate);
                break;
        }
    }

    private void ApplyVisualColors(Color barrierColor, Color badgeColor, bool immediate)
    {
        if (immediate || !gameObject.activeInHierarchy)
        {
            if (_barrierSr != null) _barrierSr.color = barrierColor;
            if (_badgeSr != null)   _badgeSr.color   = badgeColor;
        }
        else
        {
            if (_animCoroutine != null) StopCoroutine(_animCoroutine);
            _animCoroutine = StartCoroutine(AnimateBarrier(barrierColor, badgeColor));
        }
    }

    private IEnumerator AnimateBarrier(Color barrierTarget, Color badgeTarget)
    {
        Color start = _barrierSr != null ? _barrierSr.color : Color.white;
        Color badgeStart = _badgeSr != null ? _badgeSr.color : Color.white;
        float elapsed = 0f;
        const float duration = 0.25f;

        while (elapsed < duration)
        {
            elapsed += Time.deltaTime;
            float t = elapsed / duration;
            if (_barrierSr != null) _barrierSr.color = Color.Lerp(start, barrierTarget, t);
            if (_badgeSr != null)   _badgeSr.color   = Color.Lerp(badgeStart, badgeTarget, t);
            yield return null;
        }

        if (_barrierSr != null) _barrierSr.color = barrierTarget;
        if (_badgeSr != null)   _badgeSr.color   = badgeTarget;
    }
}
