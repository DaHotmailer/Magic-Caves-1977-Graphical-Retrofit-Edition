# Magic Caves (1977) — Graphical Retrofit Edition

A modern, browser-playable graphical retrofit of **Magic Caves**, the classic 1977 Business BASIC text adventure originally created by **John B. Trenholme**.

🎮 **[Play it live in your browser!](https://dahotmailer.github.io/Magic-Caves-1977-Graphical-Retrofit-Edition/)**

![Magic Caves (1977) — Graphical Retrofit Edition Screenshot](Example/Example.jpg)

---

## Features

* **100% Faithful 1977 Gameplay:** Classic one- or two-word verb/noun parser (`Move Down` / `M D`, `Get Lamp` / `G L`, `Use Wand` / `U W`, etc.), 3D 5x5x5 cave grid generation, treasures, weapons, magic words, the wizard, and even the original hidden debug map command (`Z`).
* **Split-Screen Retro UI:** Full 16:9 graphical viewport (scaled cleanly with `object-fit: contain` so no artwork is ever cropped), paired with a retro CRT terminal featuring toggleable scanlines, Green / Amber / Modern color themes, and a custom oil lamp favicon.
* **50 Dark-Fantasy Illustrations:** Dedicated artwork for all 39 unique caves, 8 monsters, and 3 special event screens (`event_wizard`, `event_dark`, `event_death`), automatically loaded from the `assets/` folder with a built-in procedural HTML5 Canvas fallback.
* **Procedural Web Audio SFX:** Synthesized sound effects generated natively in the browser via the Web Audio API (no external MP3/WAV files required), featuring unique monster sounds, cave ambience, footsteps, combat effects, and treasure chimes.
* **Mobile & Tablet Touch Support:** Responsive `100dvh` layout with an automatic on-screen touch control panel (directional navigation + context-sensitive `Get`, `Drop`, `Use`, and magic word buttons) so the game can be played comfortably without a virtual keyboard blocking the screen.
* **JSON Save & Load System:** Export your exact game progress—including cave layout, inventory, score, monster positions, and deterministic PRNG state—to a `.json` file and resume anytime.

---

## How to Play

### Play Online
Simply visit the GitHub Pages link above. No installation or plugins required.

### Play Offline (Locally)
1. Download the repository (or the latest release ZIP).
2. Keep `index.html` (or `magic_caves_gfx.html`, which is an identical copy for local play) next to the `assets/` folder.
3. Open the HTML file directly in any modern web browser.

### Basic Commands
The parser reads the first letter of each word (one or two words at a time):
* **`Move [N/S/E/W/U/D]`** (e.g. `M D`) — Move North, South, East, West, Up, or Down
* **`Get [item]`** (e.g. `G L`) — Pick up a treasure, weapon, or the oil Lamp
* **`Drop [item]`** (e.g. `D C`) — Drop an item you are carrying
* **`Use [weapon]`** (e.g. `U W`) — Defend yourself against a dangerous creature
* **`Inventory`** (`I`) — List everything you are carrying
* **`Xamine`** (`X`) — Re-examine the current cave
* **`Help`** (`H`) — Summon the wizard (costs 100 points to return to the entrance)
* **`Quit`** (`Q`) — End the current game

---

## Technical Notes & Fixes

* **1977 BASIC Port:** Converted from the original Business BASIC source code (initially prototyped in Python before moving to a zero-dependency vanilla HTML/JS web app).
* **Viewport Scaling:** Updated from `object-fit: cover` to `aspect-ratio: 16 / 9` with `object-fit: contain` so foreground details (such as the flickering oil lamp in Cave 1) remain fully visible across all monitor resolutions.
* **Asset-Loader Priority Fix:** Fixed a caching bug where an already-cached cave background could shadow a higher-priority event or monster image (such as `event_wizard.jpg` when calling `Help`).

---

## Origins, Credits & AI Transparency

This project was created out of enthusiasm for retro computing and digital preservation, with full transparency regarding both historical sources and modern tooling:

* **Original Game & Concept:** Copyright © 1977 **John B. Trenholme** **(licensed via Sam Trenholme)**.
* **Historical Source Preservation:** Preserved in 1999 by **gschmidl** and published by **Jason Dyer** on his blog: [Magic Caves (1977) — Bluerenga](https://bluerenga.blog/2026/11/19/magic-caves-1977/).
* **Retrofit & Adaptation:** Copyleft 2026 **Jeroen van Dinther (DaHotmailer)** (for human-authored modifications, bug fixes, and adaptation), directed, tested, and assembled from the 1977 original.
* **Artwork:** Location illustrations generated with Nano Banana 2 and dedicated to the public domain (CC0) so they may be freely reused or remixed.
* **AI Tooling Used:**
  * **Gemini Pro:** Used for converting the 1977 BASIC logic, bug fixing, building the HTML/CSS/JavaScript architecture, implementing the Web Audio API SFX engine, JSON save/load system, and responsive touch UI.
  * **Nano Banana 2:** Used to generate the 50 dark-fantasy cave, monster, and event illustrations as well as the oil lamp favicon.

**SPDX-License-Identifier: GPL-2.0-or-later**

This program is free software; you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation; either version 2 of the License, or
(at your option) any later version.