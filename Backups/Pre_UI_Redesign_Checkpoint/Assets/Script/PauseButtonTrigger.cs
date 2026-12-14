using UnityEngine;
using UnityEngine.EventSystems;

/// <summary>
/// Attached to PauseButton to guarantee that mouse/touch clicks open the Pause Menu
/// via direct IPointerClickHandler, preventing any raycast or UI hierarchy eating.
/// </summary>
public class PauseButtonTrigger : MonoBehaviour, IPointerClickHandler
{
    public GameplayHUD hud;

    public void OnPointerClick(PointerEventData eventData)
    {
        if (eventData != null && eventData.button != PointerEventData.InputButton.Left) return;

        var btn = GetComponent<UnityEngine.UI.Button>();
        if (btn != null && !btn.interactable) return;

        // Avoid double/triple firing when Button.onClick already handles the click
        if (btn != null && btn.onClick.GetPersistentEventCount() > 0) return;

        TriggerPause();
    }

    public void TriggerPause()
    {
        if (hud == null) hud = FindObjectOfType<GameplayHUD>();
        if (hud != null)
        {
            hud.OnPauseClicked();
        }
        else
        {
            Debug.LogWarning("[PauseButtonTrigger] GameplayHUD not found in scene!");
        }
    }
}
