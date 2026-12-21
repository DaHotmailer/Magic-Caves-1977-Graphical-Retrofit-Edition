# Magic Caves (1977) — Graphical Retrofit Edition

A modern, offline-playable **Graphical Retrofit** of the classic 1977 Business BASIC text adventure **Magic Caves**, originally created by **John B. Trenholme**.

This project preserves the authentic 1977 command-line parser, gameplay mechanics, and original prose, while pairing the retro CRT terminal with a full set of dark-fantasy illustrations for every cave, monster, and special event.

 ([Play it live in your browser!](https://dahotmailer.github.io/Magic-Caves-1977-Graphical-Retrofit-Edition/))
---

## Background & Provenance

**Magic Caves** was originally written in 1977 by **John B. Trenholme** in Business BASIC.

* **1977:** Original game created and copyrighted by **John B. Trenholme**.
* **1999:** Original BASIC source code preserved and surfaced by **gschmidl**.
* **2026:** Featured and made available by **Jason Dyer** on his interactive fiction history blog *Renga in Blue*: [Magic Caves (1977)](https://bluerenga.blog/2026/11/19/magic-caves-1977/).
* **Graphical Retrofit:** Conceived, directed, tested, and curated by **Jeroen van Dinther (DaHotmailer)**.

---

## Features

* **100% Faithful 1977 Gameplay:** Classic one- or two-word verb/noun parser (`Move Down` / `M D`, `Get Lamp` / `G L`, `Use Wand` / `U W`, etc.), 3D $5 \times 5 \times 5$ cave grid generation, treasures, weapons, magic words, the wizard, and even the original hidden debug map command (`Z`).
* **Split-Screen Retro UI:** Modern 16:9 dark-fantasy illustrations on top, paired with a retro CRT terminal (switchable between Green, Amber, and Modern themes, with toggleable CRT scanlines) underneath.
* **Fully Offline & Zero Dependencies:** Runs directly in any modern browser by opening `magic_caves_gfx.html` — no server, build step, or API keys required.
* **Automatic Asset Loading:** Automatically loads all 39 caves (`cave_1.jpg`–`cave_39.jpg`), 8 monsters (`monster_*.jpg`), and 3 special event screens (`event_wizard.jpg`, `event_dark.jpg`, `event_death.jpg`) from the `assets/` folder, with a built-in procedural canvas fallback if an image is missing.

---

## Original 1977 Bugs Fixed

During the conversion from Business BASIC to modern Python and JavaScript, a few classic bugs from the 1977 listing were resolved:

1. **Crash in Cave 35 (Line `9108`):** The original `ON ... GOTO` jumped to non-existent line `5940` instead of `9540` (*"Dwarves have been digging for treasure."*).
2. **First Magic Word Locked to Layer `Z=0` (Line `0850`):** A typo (`Z6=FNA(Z1)` instead of `Z5=FNA(Z1)`) left `Z5` permanently at `0`.
3. **Coordinate Reset on Reincarnation / Wizard Teleport:** Returning to Cave 1 after death or accepting the Wizard's help now cleanly resets the player's `X, Y, Z` coordinates to the entrance pit.
4. **Modern Quality-of-Life:** Case-insensitive commands (`m d` works just as well as `M D`), command history via Up/Down arrow keys, and proper timing pauses instead of 1977 CPU busy-wait loops (`FOR J=0 TO 3000`).

---

## How to Play

1. Clone or download this repository.
2. Make sure the `assets/` folder is in the same directory as `magic_caves_gfx.html`.
3. Double-click **`magic_caves_gfx.html`** to open it in any modern web browser (Chrome, Edge, Firefox, Safari).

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

* **Creative Direction, Curation & Testing:** **Jeroen van Dinther (DaHotmailer)** — initiated the project, directed the conversion from Business BASIC (first to Python, then to a graphical web retrofit), defined the visual style, reviewed and iterated on image consistency (removing modern elements, text, and extra people to preserve the solitary 1977 dungeon atmosphere), and playtested the final build.
* **Code Conversion & Web Application:** **Google Gemini** — translated the 1977 Business BASIC source code, identified and fixed the original bugs, and built the standalone HTML/CSS/JS split-screen interface and automatic asset loader.
* **Illustrations:** **Nano Banana 2** — generated the 50 dark-fantasy illustrations (39 caves, 8 monsters, and 3 event screens) under iterative art direction.

No other AI models or external libraries were used.

---

## Credits & Copyright

* **Original Game:** *Magic Caves* © 1977 **John B. Trenholme**
* **Source Preservation:** **gschmidl** (1999) and **Jason Dyer** ([Renga in Blue](https://bluerenga.blog/2026/11/19/magic-caves-1977/))
* **Graphical Retrofit & Direction:** **Jeroen van Dinther (DaHotmailer)** (with Gemini & Nano Banana 2)