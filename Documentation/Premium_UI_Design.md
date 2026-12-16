# OceanRescuer premium UI

The approved OceanRescuer artwork drives the redesigned UI. Royal Match served as a benchmark for contrast, visual hierarchy, tactile buttons, and reward presentation. OceanRescuer retains its own imagery, branding, and pipe puzzle layout.

| Element | Treatment |
| --- | --- |
| HUD | Sapphire resource capsules, a gold level shield and moves star, a live aqua energy indicator, and a gold-rimmed Pause button. |
| Power-ups | An illustrated brass-trimmed dock, square enamel tiles, and separate pink quantity badges. The companion portrait uses a porthole frame and retains its existing ability action. |
| Actions | Green for primary navigation and replay, orange for restart and collection, sapphire for secondary navigation, and red for cancel or leave. |
| Panels | Rounded, illustrated ocean frames share aqua rims, coral corner detail, and a clear central area. Settings keeps its original illustrated label art. |
| World and level selection | The world frames use crops from the game's corresponding backgrounds. Level numbers, earned stars, progression, and locked states remain live. |
| Typography | Use Fredoka for action labels and counters, Nunito for supporting instructions, and pearl on navy or navy on light surfaces. |
| Loading | The aqua progress fill reflects Unity's asynchronous menu load. Existing splash timing and scene fades are retained. |

New UI sprites are under Assets/Art/OceanRescuerPremiumUI. The original TextMeshPro font assets are under Assets/Fonts. Edit sprite assignments, layout, typography, and button components in the scenes and prefabs. Counters, level numbers, power-up quantities, and button text remain separate from the illustrations.

## Artwork decisions

- **Keep** the original backgrounds, game logo, marine characters, pipe art, Settings panel, and clear existing glyphs.
- **Refine** card crops, typography, spacing, counter alignment, purchase offer presentation, and locked-state contrast.
- **Replace** old button surfaces, popup frames, dock surfaces, quantity badges, and level tile faces with the corresponding artwork from the supplied sheets.

## Unity verification

The Android Pixel 5 simulator was used in Play Mode for the splash-to-menu transition, Play navigation, world and level selection, the gameplay HUD, pipe rotation, Pause, Resume, Restart, Home, the leave dialog, Settings, and shop navigation. Level Complete and Level Failed were visually previewed in Play Mode. Those screenshots show the panel layouts with preview data. Store transactions, every reward path, and physical Android devices require separate validation.
