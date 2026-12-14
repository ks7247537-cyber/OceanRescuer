using System;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// Inspector-editable controller for ExitConfirmationPopup (Gameplay) and ExitGamePopup (Main Menu).
/// Preserves all designer-configured RectTransforms, fonts, colors, and sprites at runtime.
/// </summary>
public class ExitConfirmationPopupController : MonoBehaviour
{
    [Header("Editable Button References")]
    [SerializeField] private Button keepPlayingButton;
    [SerializeField] private Button confirmExitButton;
    [SerializeField] private Button closeButton;

    private Action _onKeepPlaying;
    private Action _onConfirmExit;
    private Action _onCloseOnly;
    private bool _actionTriggered;

    private void Awake()
    {
        if (keepPlayingButton != null)
        {
            keepPlayingButton.onClick.RemoveAllListeners();
            keepPlayingButton.onClick.AddListener(HandleKeepPlaying);
        }
        if (confirmExitButton != null)
        {
            confirmExitButton.onClick.RemoveAllListeners();
            confirmExitButton.onClick.AddListener(HandleConfirmExit);
        }
        if (closeButton != null)
        {
            closeButton.onClick.RemoveAllListeners();
            closeButton.onClick.AddListener(HandleCloseOnly);
        }
    }

    public void Open(Action onKeepPlaying, Action onConfirmExit, Action onCloseOnly = null)
    {
        _actionTriggered = false;
        _onKeepPlaying = onKeepPlaying;
        _onConfirmExit = onConfirmExit;
        _onCloseOnly = onCloseOnly ?? onKeepPlaying;

        gameObject.SetActive(true);
        transform.SetAsLastSibling();
    }

    public void CloseImmediate()
    {
        _onKeepPlaying = null;
        _onConfirmExit = null;
        _onCloseOnly = null;
        gameObject.SetActive(false);
    }

    private void HandleKeepPlaying()
    {
        if (_actionTriggered) return;
        _actionTriggered = true;
        AudioManager.Instance?.PlayButtonClick();
        var cb = _onKeepPlaying;
        CloseImmediate();
        cb?.Invoke();
    }

    private void HandleConfirmExit()
    {
        if (_actionTriggered) return;
        _actionTriggered = true;
        AudioManager.Instance?.PlayButtonClick();
        var cb = _onConfirmExit;
        CloseImmediate();
        cb?.Invoke();
    }

    public void HandleCloseOnly()
    {
        if (_actionTriggered) return;
        _actionTriggered = true;
        AudioManager.Instance?.PlayButtonClick();
        var cb = _onCloseOnly;
        CloseImmediate();
        cb?.Invoke();
    }
}
