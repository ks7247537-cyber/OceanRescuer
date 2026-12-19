using System;
using System.IO;
using TMPro;
using UnityEditor;
using UnityEditor.Events;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.UI;

internal static class OceanSanctuaryBuilder
{
    private const string Art = "Assets/Art/OceanRescuerPremiumUI/";
    private const string NewArt = Art + "Sanctuary/";
    private const string Prefab = "Assets/Resources/Sanctuary/OceanSanctuary.prefab";
    private static TMP_FontAsset Heading => AssetDatabase.LoadAssetAtPath<TMP_FontAsset>("Assets/Fonts/Fredoka-SemiBold SDF.asset");
    private static TMP_FontAsset Supporting => AssetDatabase.LoadAssetAtPath<TMP_FontAsset>("Assets/Fonts/Nunito-Bold SDF.asset");

    [MenuItem("OceanRescuer/Sanctuary/Build Editable Prefab")]
    public static void Build()
    {
        if (EditorApplication.isPlayingOrWillChangePlaymode) return;
        var background = Sprite(NewArt + "Habitat.jpg");
        var icon = Sprite(NewArt + "SanctuaryIcon.png");
        var coral = Sprite(NewArt + "CoralGarden.png");
        var pearl = Sprite(NewArt + "PearlGrotto.png");
        var arch = Sprite(NewArt + "RestorationArch.png");
        var counter = Sprite(Art + "TopBar/Reference_Counter.png");
        var header = Sprite(NewArt + "SanctuaryHeader.png");
        var back = Sprite(Art + "Navigation/Button_Back.png");
        var book = Sprite("Assets/UI/Premium/Glossy Underwater Storybook Badge.png");
        var bubble = Sprite(Art + "Decorations/V2_Bubble.png");
        var fill = Sprite(Art + "ProgressBars/ProgressBar_AquaFill.png");

        var root = Box("Ocean Sanctuary", null, 0, 0, 1, 1);
        try
        {
            var view = root.gameObject.AddComponent<OceanSanctuary>();
            var entry = Button("Sanctuary Entry", root, icon, view.Open, .5f, 0);
            entry.anchoredPosition = new Vector2(660, 142);
            entry.sizeDelta = new Vector2(164, 164);
            Label("Menu Label", entry, "Sanctuary", 27, .02f, -.12f, .98f, .15f, true);
            var screen = Box("Sanctuary Screen", root, 0, 0, 1, 1);
            var scenery = ArtImage("Sanctuary Background", screen, background, 0, 0, 1, 1);
            scenery.raycastTarget = true;
            var fit = scenery.gameObject.AddComponent<AspectRatioFitter>();
            fit.aspectRatio = background.rect.width / background.rect.height;
            fit.aspectMode = AspectRatioFitter.AspectMode.EnvelopeParent;
            var zone = Box("Landscape Safe Area", screen, 0, 0, 1, 1);
            var coralView = ArtImage("Coral Garden", zone, coral, .07f, .17f, .30f, .53f);
            var pearlView = ArtImage("Pearl Grotto", zone, pearl, .36f, .175f, .53f, .41f);
            var archView = ArtImage("Restored Arch", zone, arch, .59f, .19f, .93f, .75f);

            var bubbles = new RectTransform[9];
            for (int i = 0; i < bubbles.Length; i++)
            {
                var sprite = ArtImage("Drifting Bubble " + (i + 1), zone, bubble, .3f, .4f, .3f, .4f);
                sprite.rectTransform.sizeDelta = Vector2.one * (19 + i * 3);
                sprite.color = new Color(.86f, .98f, 1, .32f + i * .025f);
                bubbles[i] = sprite.rectTransform;
            }

            var fish = Sprite(Art + "RescueBook/ClownfishPortrait.png");
            var swimmers = new[]
            {
                Swimmer(zone, fish, bubble, "Clownfish", .46f, .58f, 278, new Vector2(.18f,.063f), .63f, 0),
                Swimmer(zone, Sprite("Assets/Resources/Characters/Turtle.png"), bubble, "Turtle · Companion", .24f, .72f, 191, new Vector2(.07f,.046f), .51f, 2),
                Swimmer(zone, Sprite("Assets/Resources/Characters/Octopus.png"), bubble, "Octopus · Companion", .31f, .37f, 184, new Vector2(.05f,.034f), .75f, 4),
                Swimmer(zone, Sprite("Assets/Resources/Characters/Jellyfish.png"), bubble, "Jellyfish · Companion", .77f, .63f, 205, new Vector2(.018f,.075f), .70f, 6)
            };

            var backButton = Button("Back to Main Menu", zone, back, view.Close, .053f, .889f);
            backButton.sizeDelta = new Vector2(126, 126);
            var title = ArtImage("Ocean Sanctuary Title Frame", zone, header, .295f, .81f, .705f, .995f);
            Label("My Ocean Sanctuary", title.rectTransform, "My Ocean Sanctuary", 64, .10f, .22f, .90f, .79f, true).color = new Color(1, .92f, .69f);

            var rescue = Progress(zone, "Rescue Progress", counter, fill, .042f, .305f, out var rescueFill);
            var restoration = Progress(zone, "Restoration", counter, fill, .313f, .574f, out var restorationFill);
            var next = ArtImage("Next Restoration Preview", zone, counter, .582f, .034f, .878f, .16f).rectTransform;
            var preview = ArtImage("Decoration Preview", next, coral, .037f, .10f, .25f, .90f);
            var nextTitle = Label("Next Title", next, "Coral Garden", 41, .245f, .48f, .96f, .88f, true);
            var nextDetail = Label("Rescues Remaining", next, "Next unlock", 26, .235f, .14f, .96f, .52f, false);
            var bookButton = Button("Open Rescue Book", zone, book, view.OpenBook, .931f, .099f);
            bookButton.sizeDelta = new Vector2(137, 137);
            Label("Rescue Book Label", bookButton, "Rescue Book", 25, -.13f, -.12f, 1.13f, .14f, true);

            var toast = ArtImage("Restoration Unlock Notification", zone, counter, .32f, .715f, .68f, .806f).rectTransform;
            var notification = Label("Restoration Message", toast, "Decoration restored", 41, .05f, .08f, .95f, .92f, true);
            var data = new SerializedObject(view);
            Set(data, "habitat", screen.gameObject); Set(data, "safeLayout", zone);
            Set(data, "entry", entry);
            Set(data, "rescues", rescue); Set(data, "restoration", restoration);
            Set(data, "nextTitle", nextTitle); Set(data, "nextDetail", nextDetail);
            Set(data, "notification", notification); Set(data, "preview", preview);
            Set(data, "rescueFill", rescueFill); Set(data, "restorationFill", restorationFill);
            Array(data, "swimmers", swimmers);
            Array(data, "driftingBubbles", bubbles);
            var stages = data.FindProperty("stages");
            stages.arraySize = 3;
            Stage(stages, 0, "Coral Garden", coralView);
            Stage(stages, 1, "Pearl Grotto", pearlView);
            Stage(stages, 2, "Restored Arch", archView);
            data.ApplyModifiedPropertiesWithoutUndo();
            screen.gameObject.SetActive(false);
            Directory.CreateDirectory(Path.GetDirectoryName(Prefab));
            PrefabUtility.SaveAsPrefabAsset(root.gameObject, Prefab);
            AssetDatabase.SaveAssets();
            Debug.Log("Editable Ocean Sanctuary prefab saved at " + Prefab);
        }
        finally { UnityEngine.Object.DestroyImmediate(root.gameObject); }
    }

    private static void Stage(SerializedProperty stages, int i, string title, Image image)
    {
        var stage = stages.GetArrayElementAtIndex(i);
        stage.FindPropertyRelative("title").stringValue = title;
        stage.FindPropertyRelative("worldMilestones").intValue = i + 1;
        stage.FindPropertyRelative("decoration").objectReferenceValue = image.rectTransform;
    }

    private static SanctuarySwimmer Swimmer(RectTransform parent, Sprite sprite, Sprite bubble, string name,
        float x, float y, float size, Vector2 travel, float speed, float phase)
    {
        var root = Box(name, parent, x, y, x, y);
        root.sizeDelta = new Vector2(size, size * .80f);
        var swimmer = root.gameObject.AddComponent<SanctuarySwimmer>();
        var body = ArtImage("Character", root, sprite, 0, 0, 1, 1);
        body.raycastTarget = true;
        body.alphaHitTestMinimumThreshold = 0;
        var button = body.gameObject.AddComponent<Button>();
        button.targetGraphic = body;
        UnityEventTools.AddPersistentListener(button.onClick, swimmer.React);
        var tag = Label("Companion Name", root, name, 33, -.3f, -.22f, 1.3f, .04f, true);
        var burst = Box("Tap Bubbles", root, .5f, .53f, .5f, .53f);
        burst.sizeDelta = new Vector2(120, 120);
        ArtImage("Small Bubble", burst, bubble, .09f, .12f, .27f, .30f);
        ArtImage("Shining Bubble", burst, bubble, .34f, .34f, .66f, .66f);
        ArtImage("Rising Bubble", burst, bubble, .71f, .70f, .94f, .93f);
        var data = new SerializedObject(swimmer);
        Set(data, "body", body.rectTransform);
        Set(data, "bubbleBurst", burst);
        Set(data, "nameTag", tag);
        data.FindProperty("travel").vector2Value = travel;
        data.FindProperty("speed").floatValue = speed;
        data.FindProperty("phase").floatValue = phase;
        data.ApplyModifiedPropertiesWithoutUndo();
        return swimmer;
    }

    private static TMP_Text Progress(RectTransform parent, string name, Sprite frame, Sprite art,
        float left, float right, out Image fill)
    {
        var bar = ArtImage(name, parent, frame, left, .034f, right, .16f).rectTransform;
        var label = Label("Dynamic Progress", bar, name, 38, .06f, .44f, .94f, .88f, true);
        fill = ArtImage("Aqua Percentage Fill", bar, art, .085f, .19f, .915f, .43f);
        fill.type = Image.Type.Filled;
        fill.fillMethod = Image.FillMethod.Horizontal;
        fill.fillAmount = 0;
        return label;
    }

    private static RectTransform Box(string name, Transform parent, float l, float b, float r, float t)
    {
        var rect = new GameObject(name, typeof(RectTransform)).GetComponent<RectTransform>();
        rect.gameObject.layer = 5;
        if (parent != null) rect.SetParent(parent, false);
        rect.anchorMin = new Vector2(l, b);
        rect.anchorMax = new Vector2(r, t);
        rect.offsetMin = rect.offsetMax = Vector2.zero;
        return rect;
    }

    private static Image ArtImage(string name, Transform parent, Sprite sprite, float l, float b, float r, float t)
    {
        var image = Box(name, parent, l, b, r, t).gameObject.AddComponent<Image>();
        image.sprite = sprite;
        image.raycastTarget = false;
        image.preserveAspect = name != "Sanctuary Background" && !name.Contains("Progress")
            && name != "Restoration" && name != "Next Restoration Preview" && !name.Contains("Notification") && !name.Contains("Fill");
        return image;
    }

    private static RectTransform Button(string name, Transform parent, Sprite sprite, UnityEngine.Events.UnityAction action, float x, float y)
    {
        var icon = ArtImage(name, parent, sprite, x, y, x, y);
        icon.raycastTarget = true;
        var button = icon.gameObject.AddComponent<Button>();
        button.targetGraphic = icon;
        var colors = button.colors;
        colors.pressedColor = new Color(.65f, .87f, .97f);
        button.colors = colors;
        UnityEventTools.AddPersistentListener(button.onClick, action);
        return icon.rectTransform;
    }

    private static TMP_Text Label(string name, Transform parent, string value, int size,
        float l, float b, float r, float t, bool heading)
    {
        var label = Box(name, parent, l, b, r, t).gameObject.AddComponent<TextMeshProUGUI>();
        label.text = value;
        label.font = heading ? Heading : Supporting;
        label.fontSize = size;
        label.fontSizeMin = size * .72f;
        label.fontSizeMax = size;
        label.enableAutoSizing = true;
        label.alignment = TextAlignmentOptions.Center;
        label.textWrappingMode = TextWrappingModes.NoWrap;
        label.raycastTarget = false;
        label.color = new Color(.98f, .99f, 1);
        return label;
    }

    private static Sprite Sprite(string path) => AssetDatabase.LoadAssetAtPath<Sprite>(path)
        ?? throw new FileNotFoundException("Sanctuary sprite is unavailable", path);
    private static void Set(SerializedObject obj, string field, UnityEngine.Object value) =>
        obj.FindProperty(field).objectReferenceValue = value;
    private static void Array<T>(SerializedObject obj, string field, T[] values) where T : UnityEngine.Object
    {
        var property = obj.FindProperty(field);
        property.arraySize = values.Length;
        for (int i = 0; i < values.Length; i++)
            property.GetArrayElementAtIndex(i).objectReferenceValue = values[i];
    }

    [MenuItem("OceanRescuer/Sanctuary/Play Open Scene %&F7")]
    private static void PlayOpenScene()
    {
        if (EditorApplication.isPlayingOrWillChangePlaymode) return;
        var prior = EditorSceneManager.playModeStartScene;
        SessionState.SetString("Sanctuary.PriorStart", prior ? AssetDatabase.GetAssetPath(prior) : "");
        SessionState.SetBool("Sanctuary.RestoreStart", true);
        EditorSceneManager.playModeStartScene = null;
        EditorApplication.isPlaying = true;
    }

    [InitializeOnLoadMethod]
    private static void PreservePlayStart()
    {
        EditorApplication.playModeStateChanged += state =>
        {
            if (state != PlayModeStateChange.EnteredEditMode || !SessionState.GetBool("Sanctuary.RestoreStart", false)) return;
            EditorSceneManager.playModeStartScene = AssetDatabase.LoadAssetAtPath<SceneAsset>(SessionState.GetString("Sanctuary.PriorStart", ""));
            SessionState.EraseBool("Sanctuary.RestoreStart");
        };
    }

    [MenuItem("OceanRescuer/Sanctuary/Capture Game View %&F8")]
    private static void Capture()
    {
        if (!EditorApplication.isPlaying) return;
        const string directory = "Library/Sanctuary-Review";
        Directory.CreateDirectory(directory);
        ScreenCapture.CaptureScreenshot(Path.GetFullPath(Path.Combine(directory, $"Sanctuary-{DateTime.Now:HHmmss}.png")), 2);
    }

    [MenuItem("OceanRescuer/Sanctuary/Preview Starting %&1")] private static void Starting() => Preview(0);
    [MenuItem("OceanRescuer/Sanctuary/Preview Growing %&2")] private static void Growing() => Preview(1);
    [MenuItem("OceanRescuer/Sanctuary/Preview Advanced %&3")] private static void Advanced() => Preview(2);
    [MenuItem("OceanRescuer/Sanctuary/Preview Restored %&4")] private static void Restored() => Preview(3);
    private static void Preview(int worlds)
    {
        if (EditorApplication.isPlaying)
            UnityEngine.Object.FindFirstObjectByType<OceanSanctuary>()?.PreviewWorlds(worlds);
    }
}
