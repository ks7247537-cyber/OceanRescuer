using UnityEngine;

public sealed class OceanFeedbackLifetime : MonoBehaviour
{
    public float Duration { private get; set; }
    private float _elapsed;

    private void Update()
    {
        _elapsed += Time.unscaledDeltaTime;
        if (_elapsed > Duration) Destroy(gameObject);
    }
}
