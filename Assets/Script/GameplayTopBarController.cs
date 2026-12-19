using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// Lightweight visual controller for the redesigned Gameplay Top Bar.
/// Updates only dynamic visual states (Energy progress bar, Low-Moves warning pulse,
/// and Coin/Gem increase pop animations) without overwriting manual Inspector layout,
/// sprites, fonts, sizes, or colors.
/// </summary>
public class GameplayTopBarController : MonoBehaviour
{
    public enum LayoutControlMode { AutoResponsive, ManualCustom }

    [Header("Layout Mode (Inspector Editable)")]
    [SerializeField] private LayoutControlMode layoutMode = LayoutControlMode.AutoResponsive;
    [SerializeField] private HorizontalLayoutGroup topBarLayoutGroup;
    [SerializeField] private UISafeAreaHandler topBarSafeArea;

    [Header("Panel & Button References")]
    [SerializeField] private RectTransform levelPanel;
    [SerializeField] private RectTransform movesPanel;
    [SerializeField] private RectTransform energyPanel;
    [SerializeField] private RectTransform coinsPanel;
    [SerializeField] private RectTransform gemsPanel;
    [SerializeField] private Button pauseButton;

    [Header("Text References")]
    [SerializeField] private TextMeshProUGUI levelLabelText;
    [SerializeField] private TextMeshProUGUI levelValueText;
    [SerializeField] private TextMeshProUGUI movesLabelText;
    [SerializeField] private TextMeshProUGUI movesValueText;
    [SerializeField] private TextMeshProUGUI energyLabelText;
    [SerializeField] private TextMeshProUGUI energyValueText;
    [SerializeField] private TextMeshProUGUI energyTimerText;
    [SerializeField] private TextMeshProUGUI coinsLabelText;
    [SerializeField] private TextMeshProUGUI coinsValueText;
    [SerializeField] private TextMeshProUGUI gemsLabelText;
    [SerializeField] private TextMeshProUGUI gemsValueText;

    [Header("Energy Progress Bar")]
    [SerializeField] private Image energyProgressFill;
    [SerializeField] private Color energyNormalColor = new Color(0.282f, 0.902f, 0.698f, 1f); // #48E6B2
    [SerializeField] private Color energyLowColor = new Color(1f, 0.72f, 0.30f, 1f);
    [SerializeField, Range(0f, 0.5f)] private float lowEnergyRatioThreshold = 0.25f;
    [SerializeField, Range(0.08f, 0.5f)] private float energyFillDuration = 0.22f;

    [Header("Low Moves Warning")]
    [SerializeField] private bool enableLowMovesWarning = true;
    [SerializeField, Min(1)] private int lowMovesThreshold = 3;
    [SerializeField] private Color normalMovesColor = Color.white;
    [SerializeField] private Color lowMovesWarningColor = new Color(1f, 0.68f, 0.20f, 1f);
    [SerializeField] private bool enableLowMovesPulse = true;
    [SerializeField, Min(0.5f)] private float lowMovesPulseSpeed = 4.5f;
    [SerializeField, Range(1f, 1.35f)] private float lowMovesPulseScale = 1.12f;

    [Header("Currency Increase Animation")]
    [SerializeField] private bool enableCurrencyPop = true;
    [SerializeField, Min(0.05f)] private float currencyCountDuration = 0.38f;
    [SerializeField, Range(1f, 1.4f)] private float currencyPopScale = 1.18f;
    [SerializeField, Min(0.05f)] private float currencyPopDuration = 0.22f;

    private bool _isLowMovesActive;
    private int _lastCoins = -1;
    private int _lastGems = -1;
    private Coroutine _coinAnimCoroutine;
    private Coroutine _gemAnimCoroutine;
    private float _energyTarget = -1f;
    private float _energyStart;
    private float _energyElapsed;
    private Vector3 _movesBaseScale = Vector3.one;
    private Vector3 _coinsBaseScale = Vector3.one;
    private Vector3 _gemsBaseScale = Vector3.one;

    private void Awake()
    {
        ApplyLayoutMode();
        if (movesValueText != null)
        {
            normalMovesColor = movesValueText.color;
            _movesBaseScale = movesValueText.rectTransform.localScale;
        }
        if (coinsValueText != null) _coinsBaseScale = coinsValueText.rectTransform.localScale;
        if (gemsValueText != null)  _gemsBaseScale  = gemsValueText.rectTransform.localScale;
    }

    private void OnValidate()
    {
        ApplyLayoutMode();
    }

    public void ApplyLayoutMode()
    {
        bool auto = layoutMode == LayoutControlMode.AutoResponsive;
        if (topBarLayoutGroup != null) topBarLayoutGroup.enabled = auto;
        // Keep Safe Area protection independent from AutoResponsive vs ManualCustom layout mode
        if (topBarSafeArea != null && !topBarSafeArea.enabled) topBarSafeArea.enabled = true;
    }

    private void Update()
    {
        if (energyProgressFill != null && _energyTarget >= 0f && _energyElapsed < energyFillDuration)
        {
            _energyElapsed += Time.unscaledDeltaTime;
            energyProgressFill.fillAmount = Mathf.SmoothStep(_energyStart, _energyTarget, _energyElapsed / energyFillDuration);
        }

        if (enableLowMovesWarning && enableLowMovesPulse && _isLowMovesActive && movesValueText != null)
        {
            float t = (Mathf.Sin(Time.unscaledTime * lowMovesPulseSpeed) + 1f) * 0.5f;
            float s = Mathf.Lerp(1f, lowMovesPulseScale, t);
            movesValueText.rectTransform.localScale = _movesBaseScale * s;
        }
    }

    public void UpdateMovesVisual(int remainingMoves)
    {
        if (movesValueText == null) return;

        bool low = enableLowMovesWarning && remainingMoves > 0 && remainingMoves <= lowMovesThreshold;
        _isLowMovesActive = low;

        if (low)
        {
            movesValueText.color = lowMovesWarningColor;
        }
        else
        {
            movesValueText.color = normalMovesColor;
            movesValueText.rectTransform.localScale = _movesBaseScale;
        }
    }

    public void UpdateEnergyVisual(int currentEnergy, int maxEnergy, bool isUnlimited)
    {
        if (energyProgressFill == null) return;

        float ratio = isUnlimited ? 1f : (maxEnergy > 0 ? Mathf.Clamp01((float)currentEnergy / maxEnergy) : 0f);
        if (_energyTarget < 0f || !isActiveAndEnabled)
        {
            energyProgressFill.fillAmount = ratio;
            _energyElapsed = energyFillDuration;
        }
        else if (!Mathf.Approximately(_energyTarget, ratio))
        {
            _energyStart = energyProgressFill.fillAmount;
            _energyElapsed = 0f;
        }
        _energyTarget = ratio;
        energyProgressFill.color = (!isUnlimited && ratio <= lowEnergyRatioThreshold) ? energyLowColor : energyNormalColor;
    }

    public void UpdateCurrencyVisual(int coins, int gems)
    {
        if (_lastCoins < 0)
        {
            _lastCoins = coins;
            if (coinsValueText != null) coinsValueText.text = coins.ToString("N0");
        }
        else if (coins != _lastCoins)
        {
            int from = _lastCoins;
            _lastCoins = coins;
            if (enableCurrencyPop && coins > from && coinsValueText != null && gameObject.activeInHierarchy)
            {
                if (_coinAnimCoroutine != null) StopCoroutine(_coinAnimCoroutine);
                _coinAnimCoroutine = StartCoroutine(AnimateCounterAndPop(coinsValueText, from, coins));
            }
            else if (coinsValueText != null)
            {
                coinsValueText.text = coins.ToString("N0");
            }
        }

        if (_lastGems < 0)
        {
            _lastGems = gems;
            if (gemsValueText != null) gemsValueText.text = gems.ToString("N0");
        }
        else if (gems != _lastGems)
        {
            int from = _lastGems;
            _lastGems = gems;
            if (enableCurrencyPop && gems > from && gemsValueText != null && gameObject.activeInHierarchy)
            {
                if (_gemAnimCoroutine != null) StopCoroutine(_gemAnimCoroutine);
                _gemAnimCoroutine = StartCoroutine(AnimateCounterAndPop(gemsValueText, from, gems));
            }
            else if (gemsValueText != null)
            {
                gemsValueText.text = gems.ToString("N0");
            }
        }
    }

    private IEnumerator AnimateCounterAndPop(TextMeshProUGUI target, int fromVal, int toVal)
    {
        if (target == null) yield break;

        RectTransform rt = target.rectTransform;
        Vector3 baseScale = target == coinsValueText ? _coinsBaseScale : (target == gemsValueText ? _gemsBaseScale : rt.localScale);
        float elapsed = 0f;
        float total = Mathf.Max(currencyCountDuration, currencyPopDuration);

        while (elapsed < total)
        {
            elapsed += Time.unscaledDeltaTime;
            float countT = Mathf.Clamp01(elapsed / currencyCountDuration);
            int current = Mathf.RoundToInt(Mathf.Lerp(fromVal, toVal, countT));
            target.text = current.ToString("N0");

            float popT = Mathf.Clamp01(elapsed / currencyPopDuration);
            float scale = popT < 0.5f
                ? Mathf.Lerp(1f, currencyPopScale, popT * 2f)
                : Mathf.Lerp(currencyPopScale, 1f, (popT - 0.5f) * 2f);
            rt.localScale = baseScale * scale;

            yield return null;
        }

        target.text = toVal.ToString("N0");
        rt.localScale = baseScale;
    }
}
