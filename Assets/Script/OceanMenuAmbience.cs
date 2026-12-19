using System.Collections;
using UnityEngine;

/// <summary>Small, unscaled bursts at the edges of the existing menu composition.</summary>
public sealed class OceanMenuAmbience : MonoBehaviour
{
    [SerializeField] private RectTransform playButton;
    [SerializeField] private Sprite bubble;
    [SerializeField] private Sprite sparkle;
    [SerializeField] private GameObject shopPanel;
    [SerializeField] private GameObject settingsPanel;
    [SerializeField] private RectTransform octopus;
    [SerializeField] private RectTransform turtle;
    [SerializeField, Range(0f, 20f)] private float idleDistance = 9f;
    [SerializeField, Min(2f)] private float interval = 5f;
    private Vector2 _octopusRest;
    private Vector2 _turtleRest;

    private bool IsMenuVisible => playButton != null && playButton.gameObject.activeInHierarchy
        && (shopPanel == null || !shopPanel.activeInHierarchy)
        && (settingsPanel == null || !settingsPanel.activeInHierarchy);

    private void Awake()
    {
        if (octopus != null) _octopusRest = octopus.anchoredPosition;
        if (turtle != null) _turtleRest = turtle.anchoredPosition;
    }

    private void Update()
    {
        if (!IsMenuVisible) return;
        float phase = Time.unscaledTime * 1.2f;
        if (octopus != null) octopus.anchoredPosition = _octopusRest + Vector2.up * (Mathf.Sin(phase) * idleDistance);
        if (turtle != null) turtle.anchoredPosition = _turtleRest + Vector2.up * (Mathf.Sin(phase + 1.8f) * idleDistance);
    }

    private IEnumerator Start()
    {
        if (playButton == null) yield break;
        var wait = new WaitForSecondsRealtime(interval);
        while (true)
        {
            yield return wait;
            if (!IsMenuVisible) continue;

            StartCoroutine(OceanSpriteBurst.Play(playButton, bubble, 85f, 1.6f, .35f, .68f,
                new Vector2(-242f, 138f), new Color(1f, 1f, 1f, .32f)));
            StartCoroutine(OceanSpriteBurst.Play(playButton, sparkle, 64f, .55f, .2f, .8f,
                new Vector2(224f, 42f), new Color(1f, 1f, 1f, .63f)));
        }
    }
}
