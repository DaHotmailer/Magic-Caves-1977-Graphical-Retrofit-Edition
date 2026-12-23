# Magic Caves (1977) — Graphical Retrofit Edition

A modern, offline-playable **Graphical Retrofit** of the classic 1977 Business BASIC text adventure **Magic Caves**, originally created by **John B. Trenholme**.

👉 **[Play it live in your browser on GitHub Pages!](https://dahotmailer.github.io/Magic-Caves-1977-Graphical-Retrofit-Edition/)**

This project preserves the authentic 1977 command-line parser, gameplay mechanics, and original prose, while pairing the retro CRT terminal with a full set of dark-fantasy illustrations, synthesized Web Audio sound effects, JSON savegames, and full smartphone/tablet touch controls.

---

## Background & Provenance

**Magic Caves** was originally written in 1977 by **John B. Trenholme** in Business BASIC.

* **1977:** Original game created and copyrighted by **John B. Trenholme**.
* **1999:** Original BASIC source code preserved and surfaced by **gschmidl**.
* **2026:** Featured and made available by **Jason Dyer** on his interactive fiction history blog *Renga in Blue*: [Magic Caves (1977)](https://bluerenga.blog/2026/11/19/magic-caves-1977/).
* **Graphical Retrofit:** Conceived, directed, tested, and curated by **Jeroen van Dinther (DaHotmailer)**.

---

## Features

* **100% Faithful 1977 Gameplay:** Classic one- or two-word verb/noun parser (`Move Down` / `M D`, `Get Lamp` / `G L`, `Use Wand` / `U W`, etc.), 3D 5x5x5 cave grid generation, treasures, weapons, magic words, the wizard, and even the original hidden debug map command (`Z`).
* **Split-Screen Retro UI:** Full 16:9 dark-fantasy illustrations on top (`object-fit: contain` so no artwork is ever cropped), paired with a retro CRT terminal (switchable between Green, Amber, and Modern themes, with toggleable CRT scanlines) underneath.
* **Mobile & Tablet Support (Touch UI):** Automatically detects touchscreens and smaller viewports (or can be toggled manually via `Touch: On/Off`). Features responsive `100dvh` scaling, dedicated directional/action buttons (`N`, `S`, `W`, `E`, `Up`, `Down`, `Examine`, `Inv`, `Help`, `Quit`), and context-sensitive buttons (`Get`, `Drop`, `Use`, `Yes/No`, and discovered magic words) so you can play comfortably without a virtual keyboard blocking the screen.
* **Save & Load Game State (JSON):** Use the `Save` and `Load` buttons in the top bar to export your exact progress (current cave, coordinates, inventory, score, monsters, discovered magic words, and exact PRNG state) to a `.json` file and resume later.
* **Procedural Web Audio SFX (`SFX: On/Off`):** Real-time synthesized sound effects generated directly by the browser's Web Audio API — zero external `.mp3` or `.wav` files required. Includes monster-specific sounds (bat screeches, dragon fire, pirate/dwarf blade clashes, snake hisses, spider ticks, bear/ogre growls), cave ambience, footsteps, combat, magic, and treasure chimes.
* **Fully Offline & Zero Dependencies:** Runs directly in any modern browser — no server, build step, or API keys required.
* **Automatic Asset Loading:** Automatically loads all 39 caves (`cave_1.jpg`–`cave_39.jpg`), 8 monsters (`monster_*.jpg`), and 3 special event screens (`event_wizard.jpg`, `event_dark.jpg`, `event_death.jpg`) from the `assets/` folder, with a built-in procedural canvas fallback if an image is missing.

---

## Bug Fixes & Improvements

### Original 1977 Business BASIC Bugs Fixed
1. **Crash in Cave 35 (Line `9108`):** The original `ON ... GOTO` jumped to non-existent line `5940` instead of `9540` (*"Dwarves have been digging for treasure."*).
2. **First Magic Word Locked to Layer `Z=0` (Line `0850`):** A typo (`Z6=FNA(Z1)` instead of `Z5=FNA(Z1)`) left `Z5` permanently at `0`.
3. **Coordinate Reset on Reincarnation / Wizard Teleport:** Returning to Cave 1 after death or accepting the Wizard's help now cleanly resets the player's `X, Y, Z` coordinates to the entrance pit.
4. **Modern Quality-of-Life:** Case-insensitive commands (`m d` works just as well as `M D`), command history via Up/Down arrow keys, and proper timing pauses instead of 1977 CPU busy-wait loops (`FOR J=0 TO 3000`).

### Retrofit Updates & Fixes
* **Asset-Loader Priority Fix:** Fixed a caching bug where an already-cached lower-priority cave background (e.g., `cave_33`) could shadow a higher-priority event or monster image (e.g., `event_wizard.jpg`, `event_death.jpg`, or `monster_*.jpg`) that had not yet been probed. The loader now strictly enforces priority order.
* **Full-Frame Viewport Scaling:** Updated the viewport to `aspect-ratio: 16 / 9` with `object-fit: contain` so foreground details (such as the oil lamp in Cave 1) remain fully visible across all screen resolutions.

---

## How to Play

### Play Online
Simply visit the live GitHub Pages deployment:  
**[https://dahotmailer.github.io/Magic-Caves-1977-Graphical-Retrofit-Edition/](https://dahotmailer.github.io/Magic-Caves-1977-Graphical-Retrofit-Edition/)**

### Play Offline (Local)
1. Clone or download this repository.
2. Make sure the `assets/` folder is in the same directory as the HTML file.
3. Double-click either **`index.html`** or **`magic_caves_gfx.html`** (both files are identical; `index.html` serves GitHub Pages while `magic_caves_gfx.html` is provided for convenient local use) to open it in any modern web browser.

*(Optional: If you prefer the pure text-only terminal experience, you can also run `python magic_caves.py` with Python 3.)*

### Quick Command Reference
* `Move` (`M`) + direction: `North`, `South`, `East`, `West`, `Up`, `Down`
* `Get` (`G`) / `Drop` (`D`) + item (e.g., `G L` for Lamp)
* `Use` (`U`) + weapon to defend yourself against monsters
* `Inventory` (`I`) — list what you are carrying
* `Xamine` (`X`) — look around the current cave again
* `Help` (`H`) — summon the wizard (costs 100 points)
* `Quit` (`Q`) — end the game

---

## Transparency & AI Disclosure

In the spirit of openness with the retro-computing and open-source community, this project was built through a human-directed collaboration with AI tools:

* **Creative Direction, Curation & Testing:** **Jeroen van Dinther (DaHotmailer)** — initiated the project, directed the conversion from Business BASIC (first to Python, then to a graphical web retrofit), defined the visual style, reviewed and iterated on image consistency (removing modern elements, text, and extra people to preserve the solitary 1977 dungeon atmosphere), conceived the JSON savegame, touch UI, and Web Audio SFX features, and playtested across desktop and mobile devices.
* **Code Conversion & Web Application:** **Google Gemini** — translated the 1977 Business BASIC source code, identified and fixed the original and retrofit bugs, and built the standalone HTML/CSS/JS split-screen interface, automatic asset loader, JSON save/load system, responsive touch UI, and Web Audio API sound engine.
* **Illustrations:** **Nano Banana 2** — generated the 50 dark-fantasy illustrations (39 caves, 8 monsters, and 3 event screens) under iterative art direction.

No other AI models or external libraries were used.

---

## Credits & Copyright

* **Original Game:** *Magic Caves* © 1977 **John B. Trenholme**
* **Source Preservation:** **gschmidl** (1999) and **Jason Dyer** ([Renga in Blue](https://bluerenga.blog/2026/11/19/magic-caves-1977/))
* **Graphical Retrofit & Direction:** **Jeroen van Dinther (DaHotmailer)** (with Gemini & Nano Banana 2)