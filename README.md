# Nordic Main Menu

Nordic-inspired main menu texture replacer for The Elder Scrolls III: Morrowind, targeting OpenMW 0.51.

**Version:** 0.1.0 (experimental; in-game compatibility not yet verified).

## Features

- 1920 × 1080 static background.
- English and Russian button textures, including normal, hover and pressed states.
- Native menu placement and behavior; original music unchanged.
- No ESP required.

## Installation

Download the repository using **Code → Download ZIP**, then extract it. Find the directory containing `textures`, `en` and `ru`. Add that directory to your existing `openmw.cfg` after the base game data directories. Add exactly one language directory after it:

```ini
data="C:/Mods/Nordic-Main-Menu"
data="C:/Mods/Nordic-Main-Menu/en"
```

Replace these example paths with your actual absolute paths. For Russian, replace `/en` with `/ru`. Do not enable both language directories. Do not remove the original game data entries.

## Troubleshooting

- Original background still visible: a `menu_background.bik` video can override the static background. Disable the mod supplying that video if applicable; do not delete original game files.
- Original buttons or wrong language: check directory paths and ordering, and check for conflicting texture replacers loaded later.
- Button size and layout depend on the native OpenMW interface.

## Uninstall

Remove only the two data entries added for this mod.

## Validation

All 43 DDS textures in the original package decoded successfully: one RGB background and 42 RGBA button textures. Runtime behavior, scaling and resource selection in OpenMW still require in-game testing.

## License

Original graphical assets are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) to the extent the contributors hold the necessary rights. Third-party assets and original Bethesda resources are excluded. See [LICENSE](LICENSE).
