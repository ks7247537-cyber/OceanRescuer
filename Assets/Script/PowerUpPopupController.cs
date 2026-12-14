using System;
using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Reusable, Inspector-editable controller for HintPopupPanel and PowerUpActivationPopup.
/// Does not overwrite manually configured positions, sizes, fonts, or colors at runtime.
/// </summary>
public class PowerUpPopupController : MonoBehaviour
{
    [Header("Editable UI References")]
    [SerializeField] private TextMeshProUGUI titleText;
    [SerializeField] private Image iconImage;
    [SerializeField] private TextMeshProUGUI descriptionText;
    [SerializeField] private TextMeshProUGUI quantityText;
    [SerializeField] private Button actionButton;
    [SerializeField] private Button closeButton;

    private Action _onConfirmAction;
    private bool _actionTriggered;

    private void Awake()
    {
        if (closeButton != null)
        {
            closeButton.onClick.RemoveAllListeners();
            closeButton.onClick.AddListener(Close);
        }
        if (actionButton != null)
        {
            actionButton.onClick.RemoveAllListeners();
            actionButton.onClick.AddListener(OnConfirmClicked);
        }
    }

    public void Show(string title, Sprite icon, string description, int quantity, Action onConfirm)
    {
        _actionTriggered = false;
        _onConfirmAction = onConfirm;

        if (titleText != null && !string.IsNullOrEmpty(title)) titleText.text = title;
        if (iconImage != null && icon != null) iconImage.sprite = icon;
        if (descriptionText != null && !string.IsNullOrEmpty(description)) descriptionText.text = description;
        if (quantityText != null) quantityText.text = $"Available: {quantity}";
        if (actionButton != null) actionButton.interactable = quantity > 0;

        gameObject.SetActive(true);
        transform.SetAsLastSibling();
    }

    private void OnConfirmClicked()
    {
        if (_actionTriggered) return;
        _actionTriggered = true;
        AudioManager.Instance?.PlayButtonClick();
        var cb = _onConfirmAction;
        _onConfirmAction = null;
        gameObject.SetActive(false);
        cb?.Invoke();
    }

    public void Close()
    {
        AudioManager.Instance?.PlayButtonClick();
        _onConfirmAction = null;
        gameObject.SetActive(false);
    }
}
