using TMPro;
using UnityEngine;

/// <summary>
/// Holds references to the Fredoka and Nunito TextMeshPro font assets stored in Assets/Fonts.
/// </summary>
[CreateAssetMenu(fileName = "TypographyTheme", menuName = "Ocean Rescuers/Typography Theme")]
public class TypographyTheme : ScriptableObject
{
    public TMP_FontAsset fredokaRegular;
    public TMP_FontAsset fredokaSemiBold;
    public TMP_FontAsset fredokaBold;

    public TMP_FontAsset nunitoRegular;
    public TMP_FontAsset nunitoSemiBold;
    public TMP_FontAsset nunitoBold;

    [Header("Source TTF Fallbacks (for guaranteed runtime SDF creation)")]
    public Font fredokaRegularTTF;
    public Font fredokaSemiBoldTTF;
    public Font fredokaBoldTTF;
    public Font nunitoRegularTTF;
    public Font nunitoSemiBoldTTF;
    public Font nunitoBoldTTF;

    private static TypographyTheme _cached;
    public static TypographyTheme Load()
    {
        if (_cached == null)
        {
            _cached = Resources.Load<TypographyTheme>("Fonts/TypographyTheme");
        }
        return _cached;
    }
}
