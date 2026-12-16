using UnityEngine;
using UnityEngine.SceneManagement;
using System.Collections;

/// <summary>
/// Splash screen — shows logo then navigates to MainMenuScene.
/// </summary>
public class SplashManager : MonoBehaviour
{
    [Header("Splash Settings")]
    [SerializeField] private float displayTime = 2.5f;
    [SerializeField] private float fadeInTime  = 0.8f;
    [SerializeField] private float fadeOutTime = 0.5f;

    [Header("References")]
    [SerializeField] private CanvasGroup logoGroup;
    [SerializeField] private RectTransform loadingHighlight;
    private AsyncOperation menuLoad;

    private void Update()
    {
        if (loadingHighlight == null) return;

        float progress = menuLoad == null ? 0f : Mathf.Clamp01(menuLoad.progress / 0.9f);
        Vector2 max = loadingHighlight.anchorMax;
        max.x = Mathf.Lerp(loadingHighlight.anchorMin.x, 0.92f, progress);
        loadingHighlight.anchorMax = max;
    }

    private void Start()
    {
        SaveManager.InitializeDefaultData();
        menuLoad = SceneManager.LoadSceneAsync(SceneLoader.MAIN_MENU);
        if (menuLoad != null) menuLoad.allowSceneActivation = false;

        if (SceneLoader.Instance == null)
        {
            var go = new GameObject("SceneLoader");
            go.AddComponent<SceneLoader>();
        }

        if (logoGroup != null)
        {
            if (logoGroup.GetComponent<UISafeAreaHandler>() == null)
            {
                logoGroup.gameObject.AddComponent<UISafeAreaHandler>();
            }
            StartCoroutine(SplashSequence());
        }
        else StartCoroutine(DelayedLoad());
    }

    private IEnumerator SplashSequence()
    {
        logoGroup.alpha = 0f;
        float t = 0f;
        while (t < fadeInTime) { t += Time.deltaTime; logoGroup.alpha = Mathf.Clamp01(t / fadeInTime); yield return null; }
        logoGroup.alpha = 1f;
        yield return new WaitForSeconds(displayTime);
        yield return WaitForMenu();
        t = 0f;
        while (t < fadeOutTime) { t += Time.deltaTime; logoGroup.alpha = 1f - Mathf.Clamp01(t / fadeOutTime); yield return null; }
        SceneLoader.LoadPreloadedScene(SceneLoader.MAIN_MENU, menuLoad);
    }

    private IEnumerator DelayedLoad()
    {
        yield return new WaitForSeconds(displayTime);
        yield return WaitForMenu();
        SceneLoader.LoadPreloadedScene(SceneLoader.MAIN_MENU, menuLoad);
    }

    private IEnumerator WaitForMenu()
    {
        while (menuLoad != null && menuLoad.progress < 0.9f) yield return null;
    }
}
