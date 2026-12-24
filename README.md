# Kozu design system

[Interactive guide](web/guide.html) · [Try the examples](web/index.html) · [Linked PDF](Kozu%20Universal%20UI%20Kit.pdf) · [Editable FigCraft kit](Kozu%20Universal%20UI%20Kit.figcraft)

Kozu Group uses one set of controls and layouts for Accounts, Tasks and Activity. Start with a white or dark reading surface. Give the top controls a short, static tint. Center the three icon-only tabs above the home indicator. Keep the current screen name in the header. Use frost where controls float above content and solid fills for longer text.

![Kozu account overview, conversation and travel checklist](Previews/01%20Kozu%20UI.png)

## Build a screen

1. Open the [compact layout](Previews/58%20Layout%20%E2%80%94%20Compact%20screen.png) and choose a [navigation pattern](docs/patterns.md#page-structure-and-navigation).
2. Set [type, color and spacing](docs/foundations.md) from [the tokens](Kozu.tokens.json). The web guide lets you search 46 entries, switch appearance and inspect usage and code.
3. Use the [component reference](docs/components.md) to choose controls. In FigCraft, start with an instance from the [inventory](Component%20inventory.json) so changes to a master propagate.
4. Check the [platform rules](docs/platforms.md) for safe areas, text scaling, focus and input. Test both appearances, Reduce Motion and Reduce Transparency.

## Find a board

The PDF opens on the overview. Select Contents for a chapter index, or use the bookmark sidebar to reach any of the 60 boards. Each FigCraft page groups related boards. The prototype and PDF share the same navigation targets. Timed states play in FigCraft and the web examples.

| FigCraft chapter | PDF pages | What to review |
| --- | --- | --- |
| 01 · Kozu UI | 1 | Compare the balance, conversation and checklist layouts. |
| 02 · Materials and typography | 2 | Compare header tints, frost, reading surfaces and type roles. |
| 03 · Accounts | 3–12 | Open Pay or Request, then compare time ranges in Analytics. |
| 04 · Tasks | 13–19 | Stop listening, review the request and check agent progress. |
| 05 · Activity | 20–22 | Follow the command, evidence and outcome of an incident. |
| 06 · Activity and progress | 23 | Compare [whole-dot grids](docs/foundations.md#dot-matrices) at different widths. |
| 07 · Component catalog | 24–27 | Find reusable controls for each destination and adaptive examples. |
| 08 · Platform adaptations | 28–30 | Compare TV, wearable, widget and wide layouts. |
| 09 · Icon library | 31 | Inspect the Lucide source grid and icon sizes. |
| 10 · Foundations | 32–36 | Review seven color ramps, semantic roles, type, geometry and frost fallbacks. |
| 11 · Core controls | 37–39 | Inspect buttons, fields, selection and range controls. |
| 12 · Core patterns | 40–43 | Explore lists, cards, tables, overlays, navigation and data views. |
| 13 · Apple platform refinements | 44–46 | Check safe areas, focus, larger text and the reduced-motion waveform. |
| 14 · Everyday tasks | 47–54 | Read a conversation, scan a briefing, compare stays, finish a trip plan and filter suggestions. |
| 15 · App components | 55–57 | Reuse header, tab, message, result, checklist and suggestion components. |
| 16 · Layout and appearance | 58–60 | Inspect dimensions, dark examples and the linked contents page. |

## Assets and implementation

[Web implementation](web/README.md) · [SwiftUI and Compose indicators](platforms/README.md) · [Palette exporter](tools/export_colors.py) · [Platform sources](Platform%20references.json)

The four [Kozu marks](Assets/Brand) are scalable SVGs. The [portraits](Assets/People) and optional [material samples](Assets/Materials) are bundled locally. The editable document includes the images it uses. Keep `web`, `Fonts` and `Assets` together for offline use. [Font setup and licenses](Fonts/README.md) · [Lucide license](Icons/LICENSE.txt)

## Verification

Run these checks from the checkout. The browser check uses a disposable local directory for its Chrome profile.

```sh
python3 -B tools/verify_geometry.py --self-test
python3 -B tools/verify_geometry.py
python3 -B tools/verify_system.py
python3 -B tools/export_colors.py --check
node web/check.mjs /path/to/task-scratch
```

The [QA record](Design%20QA.json) lists the exported boards and test scope. The prototypes use sample data. Verify accessibility, host sizing, keyboard, remote and rotary input, and blur performance in the shipping app.


To rebuild the linked handbook, export all boards in document order to a temporary PDF outside the checkout. With pypdf 6 available, run the following command from the checkout. It validates page sizes, converts the on-click regions to internal links and checks their destinations. Keep the document, inventory, preview set and QA manifest in sync before publishing.

```sh
python3 -B tools/link_handbook.py /path/to/export.pdf /path/to/linked.pdf
```
