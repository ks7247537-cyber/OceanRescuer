using TMPro;
using UnityEngine;
using UnityEngine.UI;

public sealed class SanctuarySwimmer : MonoBehaviour
{
    [SerializeField] private RectTransform body;
    [SerializeField] private RectTransform bubbleBurst;
    [SerializeField] private TMP_Text nameTag;
    [SerializeField] private Vector2 travel;
    [SerializeField] private float speed = .65f;
    [SerializeField] private float phase;
    private RectTransform root;
    private Vector2 origin;
    private float reactionUntil;
    private bool initialized;

    private void OnEnable()
    {
        if (!initialized)
        {
            root = (RectTransform)transform;
            origin = root.anchorMin;
            initialized = true;
        }
        reactionUntil = 0;
        nameTag.gameObject.SetActive(false);
        bubbleBurst.gameObject.SetActive(false);
    }

    public void React()
    {
        AudioManager.Instance?.PlayButtonClick();
        reactionUntil = Time.unscaledTime + 1.2f;
    }

    private void Update()
    {
        float now = Time.unscaledTime;
        float angle = now * speed + phase;
        float reaction = Mathf.Clamp01((reactionUntil - now) / 1.2f);
        bool reacting = reaction > 0;
        var current = origin + new Vector2(Mathf.Sin(angle) * travel.x,
            Mathf.Sin(angle * 1.23f) * travel.y + Mathf.Sin(reaction * Mathf.PI) * .033f);
        root.anchorMin = root.anchorMax = current;
        float facing = travel.x <= .02f || Mathf.Cos(angle) > 0 ? 1 : -1;
        float pulse = 1 + Mathf.Sin(angle * 2.4f) * .025f + Mathf.Sin(reaction * Mathf.PI) * .22f;
        body.localScale = new Vector3(facing * pulse, pulse, 1);
        body.localRotation = Quaternion.Euler(0, 0, Mathf.Sin(angle * 2) * 4 + Mathf.Sin(reaction * Mathf.PI * 2) * 13);
        nameTag.gameObject.SetActive(reacting);
        bubbleBurst.gameObject.SetActive(reacting);
        if (reacting)
        {
            bubbleBurst.anchoredPosition = new Vector2(35, 48 + (1 - reaction) * 110);
            bubbleBurst.localScale = Vector3.one * (1.4f - .5f * reaction);
        }
    }
}
