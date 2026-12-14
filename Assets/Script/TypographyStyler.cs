using System;
using TMPro;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

/// <summary>
/// Applies consistent Fredoka & Nunito Google Fonts typography across all UI scenes,
/// popups, and dynamically created HUD elements at runtime and in Editor.
/// </summary>
public static class TypographyStyler
{
    private static readonly Color32 SubtleOutlineColor = new Color32(6, 20, 48, 195);
    private static readonly System.Collections.Generic.Dictionary<Font, TMP_FontAsset> _runtimeSdfCache
        = new System.Collections.Generic.Dictionary<Font, TMP_FontAsset>();

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.AfterSceneLoad)]
    private static void InitOnLoad()
    {
        SceneManager.sceneLoaded -= OnSceneLoaded;
        SceneManager.sceneLoaded += OnSceneLoaded;
        ApplyToActiveScene();
    }

    private static void OnSceneLoaded(Scene scene, LoadSceneMode mode)
    {
        ApplyToActiveScene();
        // Also style any dynamic UI created during Start() at end of first frame
        var runnerGo = new GameObject("TypographyFrameSync");
        runnerGo.hideFlags = HideFlags.HideAndDontSave;
        runnerGo.AddComponent<TypographyFrameRunner>();
    }

    private sealed class TypographyFrameRunner : MonoBehaviour
    {
        private System.Collections.IEnumerator Start()
        {
            yield return new WaitForEndOfFrame();
            ApplyToActiveScene();
            Destroy(gameObject);
        }
    }

    private static TMP_FontAsset ResolveValidFont(TMP_FontAsset sdf, Font ttf, string fallbackName)
    {
        if (sdf != null && sdf.material != null && sdf.atlasTexture != null)
            return sdf;

        if (ttf == null) return sdf;
        if (_runtimeSdfCache.TryGetValue(ttf, out var cached) && cached != null && cached.material != null)
            return cached;

        var created = TMP_FontAsset.CreateFontAsset(ttf);
        if (created != null)
        {
            created.name = fallbackName;
            created.atlasPopulationMode = AtlasPopulationMode.Dynamic;
            if (created.material == null)
            {
                var shader = Shader.Find("TextMeshPro/Mobile/Distance Field") ?? Shader.Find("TextMeshPro/Distance Field");
                if (shader != null)
                {
                    created.material = new Material(shader);
                    if (created.atlasTexture != null)
                        created.material.SetTexture("_MainTex", created.atlasTexture);
                }
            }
            _runtimeSdfCache[ttf] = created;
            return created;
        }
        return sdf;
    }

    public static void ApplyToActiveScene()
    {
        var theme = TypographyTheme.Load();
        if (theme == null) return;

        var fReg  = ResolveValidFont(theme.fredokaRegular,  theme.fredokaRegularTTF,  "Fredoka-Regular SDF");
        var fSemi = ResolveValidFont(theme.fredokaSemiBold, theme.fredokaSemiBoldTTF, "Fredoka-SemiBold SDF");
        var fBold = ResolveValidFont(theme.fredokaBold,     theme.fredokaBoldTTF,     "Fredoka-Bold SDF");
        var nReg  = ResolveValidFont(theme.nunitoRegular,   theme.nunitoRegularTTF,   "Nunito-Regular SDF");
        var nSemi = ResolveValidFont(theme.nunitoSemiBold,  theme.nunitoSemiBoldTTF,  "Nunito-SemiBold SDF");
        var nBold = ResolveValidFont(theme.nunitoBold,      theme.nunitoBoldTTF,      "Nunito-Bold SDF");

        if (fReg == null && fSemi == null && fBold == null && nReg == null) return;

        var allTexts = UnityEngine.Object.FindObjectsOfType<TMP_Text>(true);
        int styledCount = 0;
        for (int i = 0; i < allTexts.Length; i++)
        {
            var t = allTexts[i];
            if (t == null) continue;
            // Only style Canvas UI texts (skip 3D world-space pipe/valve badges which have their own scale)
            if (t is TextMeshProUGUI)
            {
                try
                {
                    if (ApplyStyleToText(t, fReg, fSemi, fBold, nReg, nSemi, nBold))
                    {
                        styledCount++;
                    }
                }
                catch (Exception ex)
                {
                    Debug.LogWarning("[TypographyStyler] Skipped '" + t.name + "': " + ex.Message);
                }
            }
        }
        if (styledCount > 0 && Application.isPlaying)
        {
            Debug.Log("[TypographyStyler] Applied Google Fonts to " + styledCount + " UI text components in scene '" + SceneManager.GetActiveScene().name + "'.");
        }
    }

    public static bool ApplyStyleToText(
        TMP_Text text,
        TMP_FontAsset fReg, TMP_FontAsset fSemi, TMP_FontAsset fBold,
        TMP_FontAsset nReg, TMP_FontAsset nSemi, TMP_FontAsset nBold)
    {
        if (text == null || !(text is TextMeshProUGUI)) return false;

        // Preserve any font manually assigned in the Inspector (never overwrite user customizations)
        if (text.font != null && text.font.material != null &&
            text.font.name.IndexOf("LiberationSans", StringComparison.OrdinalIgnoreCase) < 0)
        {
            return false;
        }

        string goName = text.gameObject.name;
        string parentName = text.transform.parent != null ? text.transform.parent.name : string.Empty;
        string combined = (parentName + "/" + goName).ToLowerInvariant();
        bool isButtonChild = text.GetComponentInParent<Button>() != null;

        TMP_FontAsset targetFont = nReg;
        FontStyles targetStyle = FontStyles.Normal;
        float subtleOutline = 0f;

        // 1. Exact element mapping
        if (ContainsAny(combined, "labeltext", "levellabel", "moveslabel", "energylabel", "coinlabel", "gemlabel"))
        {
            targetFont = nBold ?? nSemi ?? nReg;
            subtleOutline = 0f;
        }
        else if (ContainsAny(combined, "timertext", "energytimertext"))
        {
            targetFont = nSemi ?? nReg;
            subtleOutline = 0f;
        }
        else if (ContainsAny(combined, "valuetext", "leveltext", "movestext", "movecount", "movesleft", "movetext", "energytext", "cointext", "gemtext"))
        {
            targetFont = fBold ?? fSemi ?? fReg;
            subtleOutline = 0.08f;
        }
        else if (ContainsAny(combined, "worldtitle", "worldname", "levelnumber", "shopcoin", "shopgem"))
        {
            targetFont = fSemi ?? fBold ?? fReg;
            subtleOutline = 0.10f;
        }
        else if (ContainsAny(combined, "energybadge"))
        {
            targetFont = nBold ?? nSemi ?? nReg;
            subtleOutline = 0.08f;
        }
        else if (ContainsAny(combined, "restartbutton", "retrybutton", "playbutton", "nextlevel", "buybutton", "refillbutton"))
        {
            targetFont = fBold ?? fSemi ?? fReg;
            subtleOutline = 0.12f;
        }
        else if (ContainsAny(combined, "quantitybadge", "counttext", "undocount", "chargescount"))
        {
            targetFont = fSemi ?? fBold ?? fReg;
            subtleOutline = 0.12f;
        }
        else if (ContainsAny(combined, "abilitynametext"))
        {
            targetFont = fSemi ?? fBold ?? fReg;
            subtleOutline = 0.08f;
        }
        else if (ContainsAny(combined, "abilitydescriptiontext"))
        {
            targetFont = nSemi ?? nReg;
        }
        else if (ContainsAny(combined, "abilitystatustext", "rescuer"))
        {
            targetFont = nBold ?? nSemi ?? nReg;
            subtleOutline = 0.08f;
        }
        // 2. General headings & buttons -> Fredoka
        else if (ContainsAny(combined, "title", "header", "banner", "pressurestatetext", "sublabel"))
        {
            targetFont = fSemi ?? fBold ?? fReg;
            subtleOutline = 0.10f;
        }
        else if (isButtonChild)
        {
            targetFont = fSemi ?? fReg;
            subtleOutline = 0.08f;
        }
        // 3. Descriptions, notices, timers, values -> Nunito
        else if (ContainsAny(combined, "value", "progress", "timer", "cooldown", "winmoves"))
        {
            targetFont = nSemi ?? nReg;
        }
        else
        {
            targetFont = nReg;
        }

        if (targetFont == null) return false;

        bool modified = false;
        if (text.font != targetFont)
        {
            text.font = targetFont;
            if (targetFont.material != null)
            {
                text.fontSharedMaterial = targetFont.material;
            }
            modified = true;
        }

        // Static weight font assets already carry SemiBold/Bold weight, so keep Normal style to avoid double-bolding
        if (text.fontStyle != targetStyle)
        {
            text.fontStyle = targetStyle;
            modified = true;
        }

        // Subtle outline only (avoid thick outlines/heavy glow)
        // Guard fontSharedMaterial & activeInHierarchy because TMP's outlineWidth setter accesses fontMaterial
        if (text.fontSharedMaterial != null && text.gameObject.activeInHierarchy)
        {
            try
            {
                if (text.outlineWidth > 0.16f || (subtleOutline > 0f && text.outlineWidth < 0.01f))
                {
                    text.outlineWidth = subtleOutline;
                    text.outlineColor = SubtleOutlineColor;
                    modified = true;
                }
            }
            catch (Exception) { /* Material not ready yet; font assignment above still holds */ }
        }

        // Preserve minimum readable auto-sizing across mobile screens
        if (text.enableAutoSizing && text.fontSizeMin < 9f)
        {
            text.fontSizeMin = 9f;
            modified = true;
        }

        return modified;
    }

    private static bool ContainsAny(string haystack, params string[] needles)
    {
        for (int i = 0; i < needles.Length; i++)
        {
            if (haystack.IndexOf(needles[i], StringComparison.Ordinal) >= 0)
                return true;
        }
        return false;
    }
}
