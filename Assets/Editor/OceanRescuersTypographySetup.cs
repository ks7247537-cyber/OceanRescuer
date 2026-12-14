#if UNITY_EDITOR
using System.Collections.Generic;
using System.IO;
using TMPro;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

/// <summary>
/// Automatically creates Fredoka and Nunito TMP_FontAssets in Assets/Fonts
/// and applies the Ocean Rescuers typography theme across all scenes and prefabs.
/// </summary>
[InitializeOnLoad]
public static class OceanRescuersTypographySetup
{
    private const string PREF_APPLIED_KEY = "OceanRescuers_TypographyApplied_v3";

    private const string FREDOKA_REG_TTF  = "Assets/Fonts/Fredoka/Fredoka-Regular.ttf";
    private const string FREDOKA_SEMI_TTF = "Assets/Fonts/Fredoka/Fredoka-SemiBold.ttf";
    private const string FREDOKA_BOLD_TTF = "Assets/Fonts/Fredoka/Fredoka-Bold.ttf";
    private const string NUNITO_REG_TTF   = "Assets/Fonts/Nunito/Nunito-Regular.ttf";
    private const string NUNITO_SEMI_TTF  = "Assets/Fonts/Nunito/Nunito-SemiBold.ttf";
    private const string NUNITO_BOLD_TTF  = "Assets/Fonts/Nunito/Nunito-Bold.ttf";

    private const string FREDOKA_REG_SDF  = "Assets/Fonts/Fredoka-Regular SDF.asset";
    private const string FREDOKA_SEMI_SDF = "Assets/Fonts/Fredoka-SemiBold SDF.asset";
    private const string FREDOKA_BOLD_SDF = "Assets/Fonts/Fredoka-Bold SDF.asset";
    private const string NUNITO_REG_SDF   = "Assets/Fonts/Nunito-Regular SDF.asset";
    private const string NUNITO_SEMI_SDF  = "Assets/Fonts/Nunito-SemiBold SDF.asset";
    private const string NUNITO_BOLD_SDF  = "Assets/Fonts/Nunito-Bold SDF.asset";

    static OceanRescuersTypographySetup()
    {
        EditorApplication.delayCall += RunOnceAfterImport;
    }

    private static void RunOnceAfterImport()
    {
        if (EditorApplication.isPlayingOrWillChangePlaymode) return;
        if (!File.Exists(FREDOKA_REG_TTF) || !File.Exists(NUNITO_REG_TTF)) return;
        if (EditorPrefs.GetBool(PREF_APPLIED_KEY, false) && File.Exists(FREDOKA_BOLD_SDF) && File.Exists(NUNITO_BOLD_SDF))
            return;

        SetupAndApplyAll(saveScenes: false);
        EditorPrefs.SetBool(PREF_APPLIED_KEY, true);
    }

    [MenuItem("Tools/Ocean Rescuers/Setup & Apply Google Fonts")]
    public static void MenuSetupAndApply()
    {
        SetupAndApplyAll(saveScenes: true);
    }

    public static void SetupAndApplyAll(bool saveScenes)
    {
        var fredokaReg  = GetOrCreateTMPFont(FREDOKA_REG_TTF,  FREDOKA_REG_SDF);
        var fredokaSemi = GetOrCreateTMPFont(FREDOKA_SEMI_TTF, FREDOKA_SEMI_SDF);
        var fredokaBold = GetOrCreateTMPFont(FREDOKA_BOLD_TTF, FREDOKA_BOLD_SDF);
        var nunitoReg   = GetOrCreateTMPFont(NUNITO_REG_TTF,   NUNITO_REG_SDF);
        var nunitoSemi  = GetOrCreateTMPFont(NUNITO_SEMI_TTF,  NUNITO_SEMI_SDF);
        var nunitoBold  = GetOrCreateTMPFont(NUNITO_BOLD_TTF,  NUNITO_BOLD_SDF);

        if (fredokaReg == null || nunitoReg == null)
        {
            Debug.LogWarning("[TypographySetup] Waiting for TTF fonts to finish importing.");
            return;
        }

        // Save font theme asset in Resources so runtime dynamic UI uses the exact same TMP_FontAssets
        EnsureResourcesTheme(fredokaReg, fredokaSemi, fredokaBold, nunitoReg, nunitoSemi, nunitoBold);

        // Apply to all UI prefabs
        string[] prefabGuids = AssetDatabase.FindAssets("t:Prefab", new[] { "Assets/Resources/Prefabs" });
        foreach (string guid in prefabGuids)
        {
            string path = AssetDatabase.GUIDToAssetPath(guid);
            var root = PrefabUtility.LoadPrefabContents(path);
            if (root != null)
            {
                bool changed = ApplyToHierarchy(root, fredokaReg, fredokaSemi, fredokaBold, nunitoReg, nunitoSemi, nunitoBold);
                if (changed) PrefabUtility.SaveAsPrefabAsset(root, path);
                PrefabUtility.UnloadPrefabContents(root);
            }
        }

        // Apply to currently loaded scene(s) and build scenes when invoked from menu
        if (saveScenes)
        {
            string activePath = SceneManager.GetActiveScene().path;
            foreach (var s in EditorBuildSettings.scenes)
            {
                if (!s.enabled || string.IsNullOrEmpty(s.path)) continue;
                var scene = EditorSceneManager.OpenScene(s.path, OpenSceneMode.Single);
                foreach (var rootGo in scene.GetRootGameObjects())
                {
                    ApplyToHierarchy(rootGo, fredokaReg, fredokaSemi, fredokaBold, nunitoReg, nunitoSemi, nunitoBold);
                }
                EditorSceneManager.MarkSceneDirty(scene);
                EditorSceneManager.SaveScene(scene);
            }
            if (!string.IsNullOrEmpty(activePath))
            {
                EditorSceneManager.OpenScene(activePath, OpenSceneMode.Single);
            }
        }
        else
        {
            var scene = SceneManager.GetActiveScene();
            if (scene.IsValid())
            {
                foreach (var rootGo in scene.GetRootGameObjects())
                {
                    ApplyToHierarchy(rootGo, fredokaReg, fredokaSemi, fredokaBold, nunitoReg, nunitoSemi, nunitoBold);
                }
                EditorSceneManager.MarkSceneDirty(scene);
            }
        }

        AssetDatabase.SaveAssets();
        AssetDatabase.Refresh();
        Debug.Log("[TypographySetup] Fredoka & Nunito TMP font assets created in Assets/Fonts and applied.");
    }

    private static TMP_FontAsset GetOrCreateTMPFont(string ttfPath, string sdfAssetPath)
    {
        var existing = AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(sdfAssetPath);
        if (existing != null)
        {
            if (existing.material != null && existing.atlasTexture != null)
                return existing;
            AssetDatabase.DeleteAsset(sdfAssetPath);
        }

        var font = AssetDatabase.LoadAssetAtPath<Font>(ttfPath);
        if (font == null) return null;

        var tmpFont = TMP_FontAsset.CreateFontAsset(
            font, 90, 9,
            UnityEngine.TextCore.LowLevel.GlyphRenderMode.SDFAA,
            1024, 1024, AtlasPopulationMode.Dynamic);
        if (tmpFont == null) return null;

        tmpFont.name = Path.GetFileNameWithoutExtension(sdfAssetPath);

        if (tmpFont.material == null)
        {
            var shader = Shader.Find("TextMeshPro/Mobile/Distance Field") ?? Shader.Find("TextMeshPro/Distance Field");
            if (shader != null)
            {
                tmpFont.material = new Material(shader);
                if (tmpFont.atlasTexture != null)
                    tmpFont.material.SetTexture("_MainTex", tmpFont.atlasTexture);
            }
        }

        AssetDatabase.CreateAsset(tmpFont, sdfAssetPath);
        if (tmpFont.material != null)
        {
            tmpFont.material.name = tmpFont.name + " Material";
            AssetDatabase.AddObjectToAsset(tmpFont.material, tmpFont);
        }
        if (tmpFont.atlasTextures != null)
        {
            for (int i = 0; i < tmpFont.atlasTextures.Length; i++)
            {
                if (tmpFont.atlasTextures[i] != null)
                {
                    tmpFont.atlasTextures[i].name = $"{tmpFont.name} Atlas {i}";
                    AssetDatabase.AddObjectToAsset(tmpFont.atlasTextures[i], tmpFont);
                }
            }
        }
        EditorUtility.SetDirty(tmpFont);
        return tmpFont;
    }

    private static void EnsureResourcesTheme(
        TMP_FontAsset fReg, TMP_FontAsset fSemi, TMP_FontAsset fBold,
        TMP_FontAsset nReg, TMP_FontAsset nSemi, TMP_FontAsset nBold)
    {
        if (!AssetDatabase.IsValidFolder("Assets/Resources/Fonts"))
        {
            if (!AssetDatabase.IsValidFolder("Assets/Resources"))
                AssetDatabase.CreateFolder("Assets", "Resources");
            AssetDatabase.CreateFolder("Assets/Resources", "Fonts");
        }

        const string themePath = "Assets/Resources/Fonts/TypographyTheme.asset";
        var theme = AssetDatabase.LoadAssetAtPath<TypographyTheme>(themePath);
        if (theme == null)
        {
            theme = ScriptableObject.CreateInstance<TypographyTheme>();
            AssetDatabase.CreateAsset(theme, themePath);
        }
        theme.fredokaRegular  = fReg;
        theme.fredokaSemiBold = fSemi;
        theme.fredokaBold     = fBold;
        theme.nunitoRegular   = nReg;
        theme.nunitoSemiBold  = nSemi;
        theme.nunitoBold      = nBold;
        theme.fredokaRegularTTF  = AssetDatabase.LoadAssetAtPath<Font>(FREDOKA_REG_TTF);
        theme.fredokaSemiBoldTTF = AssetDatabase.LoadAssetAtPath<Font>(FREDOKA_SEMI_TTF);
        theme.fredokaBoldTTF     = AssetDatabase.LoadAssetAtPath<Font>(FREDOKA_BOLD_TTF);
        theme.nunitoRegularTTF   = AssetDatabase.LoadAssetAtPath<Font>(NUNITO_REG_TTF);
        theme.nunitoSemiBoldTTF  = AssetDatabase.LoadAssetAtPath<Font>(NUNITO_SEMI_TTF);
        theme.nunitoBoldTTF      = AssetDatabase.LoadAssetAtPath<Font>(NUNITO_BOLD_TTF);
        EditorUtility.SetDirty(theme);
    }

    private static bool ApplyToHierarchy(
        GameObject root,
        TMP_FontAsset fReg, TMP_FontAsset fSemi, TMP_FontAsset fBold,
        TMP_FontAsset nReg, TMP_FontAsset nSemi, TMP_FontAsset nBold)
    {
        bool changed = false;
        var tmps = root.GetComponentsInChildren<TMP_Text>(true);
        foreach (var t in tmps)
        {
            if (t == null) continue;
            if (TypographyStyler.ApplyStyleToText(t, fReg, fSemi, fBold, nReg, nSemi, nBold))
            {
                EditorUtility.SetDirty(t);
                changed = true;
            }
        }
        return changed;
    }
}
#endif
