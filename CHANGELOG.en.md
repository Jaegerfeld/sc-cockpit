# Changelog

All notable changes to this project. Format based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), versioning by [SemVer](https://semver.org/). German version: [CHANGELOG.md](CHANGELOG.md).

## [0.59.0] – 2027-01-02

### Changed
- **Book cargo in** (from Handels-Planer 1.96.0): the count starts at 0 instead of 1, so **+5** gives exactly 5. While you hold **Alt**, the buttons read **−1**, **−5**, **−10** and **−50** and subtract, never below 0.

## [0.58.0] – 2027-01-02

### Added
- **Cargo → Ledger: empty a ship or a place with one button** (from Handels-Planer 1.95.0). On the selected ship, **🗑 Empty the hold …**, on the selected place **🗑 Empty the storage …** books out all cargo there; a dialog first names amount, posts and commodities. The bin **🗑** on the right of a commodity books out only that commodity, without asking. You can undo while the page stays open. Meant for quick tidying when the log missed a sale or a change of ship.
- **Book cargo in: raise the count by click** (from Handels-Planer 1.95.0). Beside the **Count** field there are the buttons **+1**, **+5**, **+10** and **+50**; each click raises the number in the field by that step.

## [0.57.0] – 2026-12-31

### Added
- **Default pictures for seven ships:** Aegis Vanguard Warden, Anvil Arrow, Anvil Asgard, Argo MOLE Teach's Special, Drake Clipper, Drake Cutlass Red and MISC Hull B show a picture from the game in Overview and Fleet instead of the top view, as long as you have none of your own. A picture of your own replaces it as before. The pictures are in a file of their own and load after the start.

## [0.56.0] – 2026-12-31

### Added
- **Take over pictures from a ZIP file.** In the picture dialog, **⬆ Take over pictures from ZIP …** takes over the pictures from a ZIP file another player made with “Download all own pictures”. You can also drop the file into the dialog. This works in any browser, also if the file was packed again in Windows. A picture of your own that is newer stays; the dialog says how many pictures were taken over and how many were kept.

## [0.55.0] – 2026-12-31

### Added
- **Pass on your own pictures.** In the picture dialog, **⬇ Download all own pictures** downloads all pictures as one ZIP file, with short instructions. The files are named as in the picture folder. If another player unpacks them into their picture folder, their ships of the same model without a picture of their own show them. The file is made in the browser; nothing is sent.

## [0.54.3] – 2026-12-30

### Fixed
- **Fleet stays when the Star Citizen Wiki is down.** On 30 Dec the Wiki API was unreachable; the build left out the component planner and Fleet showed only a signpost. Now the build takes the last published data of the Schiffskauf-Planer (from 1.36.1) in that case. The “As of” line shows its date.

## [0.54.2] – 2026-12-30

### Fixed
- **Reputation: screenshot alignment with translated faction names** (from Handels-Planer 1.93.2): with a German translation United Resource Workers is called “Vereinten Ressourcenarbeiter” in the mobiGlas; such images are recognised now. The name comes from your language file (picked under “Show mission texts” or in the connected game folder). Pick a previously chosen language file once more.

## [0.54.1] – 2026-12-29

### Fixed
- **Inventory** (from Handels-Planer 1.93.1): entries with game class names, such as “Carryable 1H SQ Pyro Serverblade 7”, or with an appended entity number from the Game.log find their catalogue entry (here “DCHS-07 Engineering Maintenance Comp-Board”).

## [0.54.0] – 2026-12-29

### New
- **The inventory shows what a part is** (from Handels-Planer 1.93.0): ship components and weapons show type, size, class and grade, for example “Bolide – Power Plant · S2 · Military · grade B” or “GVSR Repeater – Laser Repeater · S2”. Details from the game data; what the game does not give is left out.

## [0.53.2] – 2026-12-29

### Fixed
- **People's Service Station Delta** is now drawn right beside Nyx I on the Nyx map, as on the in-game starmap since 5.0, instead of on the outer ring.

## [0.53.1] – 2026-12-29

### Changed
- **Resources of the belts.** In the list entry of Aaron Halo, Glaciem Ring and Keeger Belt, **⛏** now opens the resource table (guide “Resources by location”, now with four belts including the Yela Ring) instead of “no data yet”.

## [0.53.0] – 2026-12-29

### Added
- **Asteroid belts on the map.** Aaron Halo (Stanton, between Crusader and ArcCorp), Glaciem Ring and Keeger Belt (Nyx) as dotted rings with their names. A click on the name opens the list entry with the game's text, the places in the belt (Levski, the People's Service Stations) and, for the Keeger Belt, the number of QV Breaker Stations (60 according to the game data).
- **Transit points** Glaciem Alpha, Bravo and Charlie as diamonds on the Glaciem Ring, where the starmap shows them.
- **Lagrange points** in Stanton and Pyro as small diamonds on their planet's orbit: L3 opposite, L4 60° ahead, L5 60° behind the planet, L1 inside, L2 outside. Their stations now appear in the list under “Lagrange points of …” instead of with the planet, with cargo like any place. Names show for the picked planet or point and where something of yours lies.
- **Gateways clickable.** Hexagons at the edge; their list entry shows the gateway station with cargo and **Open map of … →**, which switches to the target system.
- **Yela Ring** around Yela in Crusader's planet view.

### Changed
- Endgame belongs to Terminus (Pyro VI L3), as in the game data; it used to be listed under Pyro V.

## [0.52.0] – 2026-12-29

### Added
- **Moons on the map.** Every planet shows all its moons as circles on a thin orbit, with “3 moons” below. Moons holding something of yours have a blue rim.
- **Planet view.** A click on a planet zooms in: the planet large in the middle, its moons named in a circle (angles schematic). A click on a moon marks it and shows its places in the list. **← system** or Esc goes back.
- **Link to the resources.** In the planet view and in the opened list entry, **⛏** leads from each planet and moon straight to its resources: Nyx I to the resource map, 25 places in Stanton and Pyro to the resource table (guide “Rohstoffe je Ort”), opened at the right place in a new tab. Where there is no data (Crusader, ArcCorp, Pyro V, Nyx II, Nyx III, Delamar), it says “no data”.

### Changed
- Moons follow the order of the game data instead of the alphabet; one of Pyro V's seven moons was missing on the map so far.

## [0.51.0] – 2026-12-28

### Added
- **Backup folder of your choice (Chrome, Edge).** In the **Backup …** dialog you choose a fixed folder, for example in OneDrive. It always holds the newest backup plus the last 20 under `Verlauf`. Without a folder, saving still downloads a file.
- **Automatic backup per server (two switches, both off).** When you join a server, the cockpit loads a newer backup from the folder – without asking only if you changed nothing here since the last sync, otherwise it asks. When a session ends it backs up: 5 minutes after you leave a server unless you join again, at once when the game is closed or crashes. It never writes over a newer backup from another computer without asking. Joining and leaving come from the Game.log (trade planner 1.91.0); the Star Citizen folder must be connected under **📡 Data sources**.
- **🔓 Allow all** also asks for the backup folder after a browser restart.

## [0.50.1] – 2026-12-21

### Changed
- **All 36 bases with a freight elevator on Nyx I are now on the map and under Cargo** without visiting them first. Their names come from the game data (Handels-Planer 1.89.0). New bases after a patch are still learned through Pilot → Sessions; the note on empty planets now says so.

## [0.50.0] – 2026-12-21

### Added
- **Bases on Nyx I on the map and under Cargo.** Nyx I builds its bases while you play; no data source knows them in advance. Open a freight elevator there and read the log under **Pilot → Sessions**: the cockpit learns the place (e.g. “Shubin Center FTK-723”) with its planet. It then appears on the **map** under Nyx I and under **Cargo** like any station, marked “from the Game.log”. A note says which place is new. A planet without known places now explains how its bases are added. Comes with Handels-Planer 1.88.0.

## [0.49.2] – 2026-12-20

### Changed
- In the “Balance changes” tile the total now reads **“Profit of the game session (since 11:23)”** instead of “Profit this session”. This makes clear it covers the whole game session, not the measurement.

## [0.49.1] – 2026-12-20

### Added
- **Discard a measurement in the overview.** After stopping, the “Balance changes” tile shows **“Discard”** after the result. It deletes the finished measurement, like “Discard measurement” under Pilot → Sessions.

### Fixed
- The “▶ Measure from now” button broke onto two lines in wide tiles. It took over the style of the watch list by mistake.

## [0.49.0] – 2026-12-20

### Added
- **Measurement in the overview.** The “Balance changes” tile has a button **“▶ Measure from now”** or **“■ Stop measuring”** to the right of Entries and Trips; in a narrow tile it reads just “Start” and “Stop”. It is the same measurement as under Pilot → Sessions (from Trade Planner 1.87.2 the sessions view shows a measurement started here at once).
- Below the button you see since when the measurement runs and how the balance has changed since, live with the recorder. After stopping, the result is shown, with a link to the details under Pilot.
- The button appears once a balance recording is connected.

## [0.48.0] – 2026-12-20

### Added
- **Blueprint Tracker in the workshop.** Next to "Blueprints" and "Wikelo" there is the sub-tab **"Blueprint Tracker"** (Blueprint Planner 1.20.0). It shows which mission can give which blueprint. You keep blueprints and missions on a list and tick them off by hand or from Game.log.
- **Overview:** once missions are kept, the Workshop panel shows the line "🎯 Blueprint Tracker" with kept missions, owned wanted blueprints and a jump into the tracker.
- **Backup:** the tracker's list is now included, as a section of its own, "Blueprint Tracker (my list)".

## [0.47.1] – 2026-12-19

### Fixed
- **Reputation: screenshot alignment when the mobiGlas sits slightly apart.** Filled bars were sometimes read as empty (Adagio, Eckhart Security, Northrock), and screenshots with higher tiles (Red Wind) were rejected. Both are recognised now (Trade Planner 1.87.1).

## [0.47.0] – 2026-12-19

### Added
- **Reputation: the guilds of Star Citizen 5.0.** Mercenary Guild, Interstellar Transport Guild, United Resource Workers and Academy of Science have a card with their “Standing” ladder (six ranks up to Head Contractor); their contracts count and the screenshot alignment recognises them (Trade Planner 1.87.0).

## [0.46.1] – 2026-12-19

### Fixed
- **Reputation: screenshot of the wrong ladder.** “Read screenshot …” in a ladder's alignment now checks the heading above the tiles. An image of the other ladder (such as Foxwell's “Security” in the “Standing” form) is no longer filled in; until now it gave a far too low rank (Trade Planner 1.86.1).

## [0.46.0] – 2026-12-19

### Added
- **Reputation: Security ladder for Foxwell Enforcement.** The Foxwell card shows the second ladder “Security” below “Standing”, as in the mobiGlas. According to the game data no contract pays into it; an alignment gives its standing, by hand or from a screenshot (Trade Planner 1.86.0).

## [0.45.1] – 2026-12-19

### Changed
- **Map: game data of Star Citizen 5.0.** The map is rebuilt from patch 5.0.0. Planets and moons are unchanged from 4.10.3, so nothing changes on the map. The build warning that the map does not match the game version of the trade data is gone.

## [0.45.0] – 2026-12-19

### Changed

- **Star Citizen 5.0: telemetry with a passphrase.** The overview now says why no live data comes: "passphrase missing or wrong" or "telemetry off in the game", instead of only "game disconnected". The recorder setup names the new step in the game (Options → Comms, FOIP, VR & Head Tracking → Game Telemetry). This goes with balance recorder 3.0.0 (Trade Planner 1.84.0); older recorders get no data in 5.0, and the overview points to the required update.

## [0.44.1] – 2026-12-18

### Added

- **Components: Drake Corsair and Aegis Avenger Titan, plus Avenger Stalker, Warlock and Titan Renegade**, 47 ships in all. Top view from own top screenshots, mount positions from the game data (Ship Purchase Planner 1.35.0).

## [0.44.0] – 2026-12-16

### Added

- **Managing crafted ship parts.** Under Cargo → Inventory, “🛠 Crafted” takes the green values from the game; the cockpit works out the material quality (Trade Planner 1.82.0).
- **Assigning pieces to ships.** Under Fleet → Components your crafted parts are at the top of the selection. A click fits the piece, and the planner asks before moving it from another ship (Ship Purchase Planner 1.34.0). The inventory shows where it is.

### Changed

- **Inventory filters by kind and sub-kind,** the same kinds as in the selection of what is taken over from the log. Several apply at once (Trade Planner 1.83.0).
- **Map and guides** no longer count crafted parts that are fitted or carried as an item at the place.

## [0.43.1] – 2026-12-16

### Fixed

- **Components: quality now calculates like the game.** Where two material slots raise the same value, their changes add up instead of being multiplied. The values were slightly too high at high quality (Ship Purchase Planner 1.33.1).

## [0.43.0] – 2026-12-16

### Added

- **Components: calculate with quality.** In the selection of a slot you set the quality a part is crafted with. Values, totals and link follow, and below each part you can unfold all quality levels (Ship Purchase Planner 1.33.0).
- **“To craft yourself”** below the shopping list names the planned parts with quality and material. The overview counts them separately from the parts to buy.

## [0.42.0] – 2026-12-16

### Added

- **Note on a new version of the recorder.** If your balance recorder is outdated, the top of the overview now says so: what is new, the download and the three steps. “Later” hides the note until the next version.
- **Version of the recorder** under “📡 Data sources”, from recorder 2.0.0 on.

## [0.41.2] – 2026-12-16

### Changed

- **Setting up the recorder: note on Python.** The “Data sources” panel now says that only the recorder needs Python, not the cockpit, and links to the download.

## [0.41.1] – 2026-12-15

### Fixed

- **Pilot: links to a sub-tab.** `#/pilot/sessions` now opens “Sessions” and `#/pilot/gamelog` the “Game.log” tab. Until now both ended up at “Reputation”.

## [0.41.0] – 2026-12-15

### Added

- **“What's new?” in English.** In the English cockpit the changelog now reads in English, all versions back to 0.1.0. The link at the bottom leads to the English file on GitHub. The tools built in (trade planner, ship purchase planner, blueprint planner, Wikelo planner, screenshot reader) still keep theirs in German.

## [0.40.0] – 2026-12-15

### Added

- **Streamer mode.** The button **🎥 Streamer mode** in the sidebar hides server address, shard, player names and IDs: on the overview, under **Pilot → Sessions** and in the **Game.log**. Region, place and ship stay visible. Your choice is remembered.

## [0.39.0] – 2026-12-15

### Added

- **Balance recorder in English.** In the English cockpit, **📡 Data sources** and **Pilot → Sessions** now offer an English package, with English start files, messages and instructions. It writes to the same files as the German one. If you already record, you do not have to change anything.

## [0.38.4] – 2026-12-15

### Changed

- **Starts in your browser's language.** On the first visit the cockpit shows German if your browser is set to German, otherwise English. Your choice with DE/EN is remembered.
- **Guides in the cockpit's language.** In the English cockpit a guide opens in English, in the German one in German. Until now the German version always came first.
- **English view without German leftovers:** guild, source line and contract titles under **Pilot → Reputation** are now English. Several hints on buttons come in both languages.
- **Sources in English:** the list of sources is now complete in English too; the “Sources” link leads straight to it.

### Fixed

- **Overview, “Ship” tile:** “last used” wrapped letter by letter in narrow columns.
- **Guides:** the name appeared twice in the title bar, in German and in English.
- **Pilot → Reputation:** the guilds now only count organizations as aligned that you have really aligned, not those you merely expanded. Old and translated contract titles no longer appear twice in “Contracts by rank”.
- **Fleet → Components:** the Reclaimer shows the power of its built-in power plant instead of 0.

## [0.38.3] – 2026-12-15

### Changed

- **Mission texts built in, in English.** Under **Pilot → Reputation** the mission texts are available in the English original, without a language file. The hint in the data sources now says so.

## [0.38.2] – 2026-12-15

### Changed

- **External tools: VerseGuide.** The tile now opens the regular site verseguide.com instead of the PTU version.

## [0.38.1] – 2026-12-15

### Fixed

- **Nomad on the overview.** The Nomad and the Nomad Teach's Special now show their top view instead of the rocket.

## [0.38.0] – 2026-12-15

### Added

- **Frequently asked questions.** Nine answers on ships and pictures, inventory, shard names, reputation, several PCs and the internet, in German and English. The overview shows the questions in a panel of their own and as a button at the top; a click opens the answer in the manual. This works offline too.

### Fixed

- **Manual on the phone.** With long sections the row of tabs was squashed; now it keeps its height.

## [0.37.0] – 2026-12-15

### Added

- **Your own pictures.** A click on a ship's picture in the overview or the fleet assigns a picture of your own: choose it, drag it in or paste it with Ctrl+V. This also works for the tiles of the external tools (button 🖼).
- **Picture folder.** The cockpit stores the pictures as files in a folder of your choice and also loads them from there in the offline copy or another browser. You can change the folder at any time (Chrome and Edge). In the fleet this needs ship purchase planner 1.29.0.

## [0.36.0] – 2026-12-15

### Added

- **Overview: “External tools”.** Three tiles lead to sites by others: Aaron Halo calculator (scminer.rocks), Erkul and VerseGuide (PTU version). They open in a new tab. The pictures are part of the page; a connection to the providers is only made when you click.

## [0.35.0] – 2026-12-15

### Added

- **Overview: “Project on GitHub”.** A button at the top right, next to “❓ How it works”, opens the project with source code and versions on GitHub.

## [0.34.0] – 2026-12-15

### Added

- **Pilot: “Game.log” tab.** Shows the content of the game logs (current log and backups): search, filter by errors and category, view a line in context, follow along live (trade planner 1.70.0). The logs stay on your computer.
- **Fleet → Components: parts from your inventory.** Selection, cards and shopping list show what you already own and where it is; the shopping list and the reminders only count what is missing. Plus the **livery** as a slot of its own (ship purchase planner 1.25.0).

## [0.33.17] – 2026-12-10

### Fixed

- Pilot → Sessions: purchases and sales in the measurement now also carry the game's English name for Taranite, Ranta Dung, Quantum Fuel, Organics and seven other commodities, instead of a German one of our own (trade planner 1.65.1).

## [0.33.16] – 2026-12-10

### Changed

- Proper names always in the English original (trade planner 1.65.0, blueprint planner 1.14.1): Pilot → Reputation shows ranks and rank ladders in English (for example “Jr. Contractor”, “Standing”), Cargo → Inventory shows the items with their English name (the search still finds the German one), Workshop → Blueprints shows the minimum rank in English.

## [0.33.15] – 2026-12-10

### Added

- Cargo → Inventory (trade planner 1.64.0): **search, sort, filter** – column headers sort by item/place, quality, pieces (remembered), a filter “Quality from …”, and the view of a single storage place now has search, group and quality filters.

## [0.33.14] – 2026-12-10

### Added

- Fleet → My ships (ship purchase planner 1.24.0): a **Blades** bar below the top view with each ship's Flight Blade; on seven ships you can choose between PHB and TSB. At the top the ship's technical data (dimensions, mass, cargo, doors, speed, acceleration, turn rates; speed and turn rates follow the blade), the description as hover text above the name.

## [0.33.12] – 2026-12-10

### Added

- Workshop → Wikelo (Wikelo planner 1.11.0): the button **⇄ Sync with storage** copies the amounts from Cargo → Inventory into the Wikelo stock, with undo; the switch “Include inventory” is gone so that nothing counts twice.

## [0.33.11] – 2026-12-09

### Added

- Fleet → My ships (ship purchase planner 1.23.0): **Anvil Asgard** in the components tab, 37 ships in total. Top view from our own screenshot, mounting points from the game data.

## [0.33.10] – 2026-12-09

### Added

- Fleet → My ships (ship purchase planner 1.22.0): **MISC Starfarer** and **Starfarer Gemini** in the components tab, 36 ships in total. Top view from our own screenshot, all mounting points from the game data; the Gemini with a fixed missile launcher at the nose.

## [0.33.9] – 2026-12-09

### Added

- Fleet → My ships (ship purchase planner 1.21.0): **Anvil F7C-M Super Hornet Mk II** and **Vanduul Scythe** in the components tab, 34 ships in total. Top view from our own screenshot, all mounting points from the game data; on the Scythe weapons and missile racks are built in.

## [0.33.8] – 2026-12-09

### Added

- Fleet → My ships (ship purchase planner 1.20.0): **nine variants of ships already covered** in the components tab, 32 ships in total: F7C-R and F7C-S Hornet Mk II, F8C Lightning Executive Edition, C8 Pisces, Freelancer MIS and DUR, Vanguard Hoplite, Harbinger and Sentinel. They use the top view and picture of their base ship; the position of their own slots comes from the game data.

## [0.33.7] – 2026-12-09

### Changed

- Fleet → My ships (ship purchase planner 1.19.1): for the **MISC Freelancer** the mounting points of the weapons (side cannons, rear turret, four wing racks) now come from the game data instead of being marked by hand.

## [0.33.6] – 2026-12-09

### Changed

- Manual (DE/EN) updated: new section **“Inventory and matching with the Game.log”** (turning the matching on, what is watched, zero point, “delete all” with undo) and, under “Fleet and components”, **sorting** the selection.

## [0.33.5] – 2026-12-09

### Added

- Fleet → My ships (ship purchase planner 1.19.0): **four new ships** with their own top view, picture and marked mounting points: Consolidated Outland Nomad, Crusader Mercury Star Runner, MISC Freelancer and MISC Prospector (with mining laser and module slot). 23 ships in total.

## [0.33.4] – 2026-12-08

### Added

- Fleet → My ships (ship purchase planner 1.18.0): the selection for a slot can be **sorted** by any value of the matching parts (default: main value), by grade, class, price or name; a button reverses the order. The choice applies per component type and is saved.

## [0.33.3] – 2026-12-07

### Added

- Cargo → Inventory (trade planner 1.63.0): **zero point for matching with the log.** In the panel “Recognised in the log”, “⏱ Set zero point …” sets a point in time (default: now); older events are no longer offered, without discarding them one by one. “Take back zero point” brings them back. When turning the matching on there is “Turn on from now (skip older)”.

## [0.33.2] – 2026-12-07

### Added

- Cargo → Ledger and Inventory (trade planner 1.62.0): buttons **“🗑 Cargo: delete all …”** and **“🗑 Inventory: delete all …”** in the bar. A dialog asks first and says what goes and what stays; undo works as long as the page stays open.

## [0.33.1] – 2026-12-07

### Added

- Cargo → Ledger → Inventory (trade planner 1.61.0): in the panel “Recognised in the log” you choose what is watched in the Game.log: **everything**, **important only** (like the previous switch) or a selection of your own from 19 kinds and their sub-kinds, plus “Always watch Wikelo items”. What is not watched is hidden but not marked as done; of mixed events only the watched part goes into the inventory.

### Fixed

- The inventory's panel “Recognised in the log” was hidden in inventory mode (a CSS rule of the trade planner, corrected in 1.61.0).

## [0.33.0] – 2026-12-07

### Changed
- **Map from the game data instead of the wiki.** The order of the planets and the moons per planet now come from `karte_spiel.json`. The file is created per patch from the game data (StarMapObject in `Game2.dcb`) with the new script `werkzeuge/spieldaten/karte_bauen.py`. The build no longer asks the Star Citizen Wiki for this.
- That Pyro IV is a moon of Pyro V on the star map now follows from the game data instead of a manual rule. The angles on the star map still follow screenshots.
- If `karte_spiel.json` does not match the patch of the trade data, the build uses it anyway and warns.

### Fixed
- microTech now shows all three moons: Euterpe was missing because the wiki writes its designation in lower case.

## [0.32.2] – 2026-12-06

### Changed
- The fan notice now uses the wording CIG requires for fan works (Fankit Agreement, section 2.7: “This site is not endorsed by or affiliated with …”) instead of a sentence of our own; it names the rights holders Cloud Imperium Rights LLC and Ltd.

## [0.32.1] – 2026-12-06

### Changed

- Sources brought up to date: new file `QUELLEN.md` with all third-party sources (star-head, UEX, Star Citizen Wiki API, seeknd, sc-market.space, game data, community translation, SC-Deutsch-Launcher, wiki pictures, Google Fonts, tesseract.js, qrcode-generator). Until now the cockpit did not name UEX and the wiki.
- Sidebar: a notice “Unofficial fan site … pictures and game content © CIG” (wording per the RSI terms of service) with a link to the sources; the manual has a “Sources” section.

## [0.32.0] – 2026-12-06

### Added

- Workshop → Blueprints (blueprint planner 1.13.0): where a blueprint comes from is now taken from the game data – organization, system, minimum rank, contract title and “1 of n in the pool” instead of “100%”. With the reputation from “Pilot”, each group says “✓ unlocked” or “≈ n XP to go”.

## [0.31.8] – 2026-12-06

### Added

- Pilot → Reputation (trade planner 1.59.0): the expanded card of an aligned organization names the fastest way to the next rank: up to three unlocked contracts with the most reputation and the approximate number of completions needed (“≈ 5×”), with “already flown n×”, ⚠ for deductions with rivals and ✱ for contracts without a minimum level in the game data. The tool does not know how long a contract takes.

## [0.31.7] – 2026-12-05

### Changed

- Pilot → Reputation (trade planner 1.58.0): an organization's second rank ladder now has its own bar and its own alignment. According to a check in the game on 5 Dec 2026, the mobiGlas shows it further down the reputation page under “Standing”; the note in 0.31.6, “cannot be aligned in the mobiGlas”, was wrong. Aligning with many screenshots recognises the ladder by the heading above the tiles. The ladder names are those from the game. For Northrock the upper ladder is now bounty hunting; existing Northrock alignments move to “Standing”.

## [0.31.6] – 2026-12-05

### Changed

- Pilot → Reputation (trade planner 1.57.0): reputation counts separately per rank ladder. The bar only contains the organization's own ladder; reputation on another ladder (for example Covalex deliveries on the contractor ladder) is shown as a line of its own and cannot be aligned in the mobiGlas. “Missions by rank” names the ladder a minimum level applies to (Ling: hauling). Contracts that cost reputation with a rival on completion (CFP ↔ Headhunters) carry a warning; the decay at the CDF is shown but not included in the calculation. Not checked in the game.

## [0.31.5] – 2026-12-05

### Changed

- Pilot → Reputation: with trade planner 1.56.0, missions and reputation amounts come from the game data (Data.p4k) instead of the annotations of the community translation. Completed missions are matched exactly through the contract ID in the log. “Missions by rank” knows 771 titles instead of 510; Ling Family Hauling shows 8 titles instead of 1. Saved mission texts: choose the language file again once.
- This makes the Pilot area about 400 KB larger.

## [0.31.4] – 2026-12-05

### Fixed

- Pilot → Reputation: mission texts were still missing with 0.31.3. The real cause: Chrome does not hand out `.ini` files from a connected folder. With trade planner 1.55.5 you choose the language file there once with “📄 Pick language file …”, and the mission texts stay saved in the browser.

### Changed

- Data sources: the line “Star Citizen folder” now says when Chrome blocks the language file, and afterwards names the saved mission texts (number, date of the file).

## [0.31.3] – 2026-12-05

### Fixed

- Pilot → Reputation: mission texts reported “language file missing” although the Star Citizen folder was connected and the file was in it. The page only looked for it once; if the file changed during the session, it was not found again. Fixed in trade planner 1.55.4, which the cockpit takes in with its build.

### Changed

- Data sources: the line “Star Citizen folder” now also names the language file (for example “language file german_(germany)”) or says that there is none. “3 of 3 connected” still counts the three sources; the language file is not a source of its own but lies in the folder and only exists with a translation installed.

## [0.31.2] – 2026-12-03

### Fixed

- Guides: the tile “SC Cockpit · flyer” now opens the English PDF in the English view.

## [0.31.1] – 2026-12-03

### Fixed
- **“To the sessions →” stayed in German.** The link in the overview's “Last session” panel was built once while loading, before the language was known. It is now built when drawing and follows the language.
- **Error message after leaving the fleet.** When you left the fleet, the component planner calculated the lines to the mounting points once more and no longer found its picture (“Cannot read properties of null”). Switching the language afterwards stopped with a second error. The planner now looks for its parts in its own area and finds them even while another area is open.

## [0.31.0] – 2026-12-02

### Added
- **Places in Routes & commodities lead to the ledger** (trade planner 1.54.0): places to buy and sell in routes, the commodity list, detail rows and place lists are links if the cargo ledger knows the place. A click opens it under Cargo → Ledger. For this the build gives the embedded tool the ledger's list of places (`lbplaces`). New is `Cockpit.open(kind, value)`: the same jump as with the place links, from code, even if you are already in the target area.

## [0.30.1] – 2026-12-02

### Changed (UX audit #5–#7)
- **Sub-tabs on one line:** on the phone “Routes & commodities” wrapped to three lines and all tabs became 86 px high. Now the tabs stay on one line, and the bar scrolls sideways if there is not enough room.
- **Larger targets:** place links in the lists (map, overview) now reach 24 px in height with a mouse too (WCAG 2.2 AA, 2.5.8), previously 17 px. Checkboxes are 20 px, in the cockpit and in the embedded tools, previously 16–18 px. The plus and minus buttons in the Wikelo planner are 28 px, previously 22 px.
- **Clearer manual:** the sections “Shared data”, “Backup” and “Offline use” are merged into “Data, backup and offline use”, which makes 10 tabs instead of 12. On the phone the tabs sit in one row that scrolls sideways instead of six wrapped rows.

## [0.30.0] – 2026-12-02

### Changed
- **Same header in all areas (UX audit #2/#3).** Overview, map, fleet, cargo, workshop, guides and pilot show the same header: title, one sentence on the purpose (previously 0 to 60 words) and, on the right, the button **❓ How it works**. It opens the manual right at the section for that area. The operating hints that used to be in the introduction are now in the manual.
- **Manuals of the embedded tools clearly named (UX audit #1).** In Routes & commodities, the reader, ship purchase, blueprints and Wikelo, the tool's buttons had the same names as the cockpit's (“📖 Manual + how-to”, “🆕 What's new?”) but opened other texts. Now they say whose text they open, for example “📖 Manual “Routes & commodities”” and “🆕 New in “Routes & commodities””. In the workshop they are called “Blueprints” and “Wikelo”.

## [0.29.0] – 2026-12-02

### Added
- **Storage value in the inventory** (trade planner 1.53.0, stage G5): the build puts the shop prices of the items (UEX through the Star Citizen Wiki API) into `bereiche/katalog.js`. If it cannot reach the API, it uses the trade planner's last saved state. The inventory under Cargo shows “≈ … aUEC” in the full list and per place, with a note on entries without a price.

## [0.28.2] – 2026-12-02

### Fixed
- **Workshop without inventory on first start:** blueprint and Wikelo planner read the stock the inventory publishes (trade planner 1.51.0). Until now that only happened once you had opened the Cargo area. Now the cockpit checks 2.5 s after the start whether this stock is missing or older than the ledger. If so, it starts the Cargo area once, invisibly, and the inventory publishes the stock. If everything is up to date or the inventory is empty, nothing happens.

## [0.28.1] – 2026-12-01

### Fixed
- **Vitals:** “Gravity” showed the pulse (about “60.89 g”), and the pulse was missing. The telemetry fields come from the probe of 29 Nov and were off by one place there. Checked against the running game (mobiGlas: 60 bpm, 1.00 G): pulse is field 6.1.7, gravity field 6.1.8. What field 6.1.6 means is open; the game leaves it out while the value is 0.

## [0.28.0] – 2026-12-01

### Changed
- **Cargo → Inventory** (previously “Items”), with the catalogue from the game (trade planner 1.48.0): suggestions from 7,839 items, quality band for resources, group filter. The build stores the catalogue as a file of its own, `bereiche/katalog.js` (about 700 KB, with a version stamp). The inventory only loads it when first opened, in the offline copy too. `Cockpit.asset()` gives the address with the version stamp for this.

## [0.27.0] – 2026-12-01

### Added
- **Balance recorder right in the overview.** The panel **📡 Data sources** now leads through everything it needs in three numbered steps:
  - **① Balance recorder (Windows):** download button for the ZIP, the four setup steps (unpack, `Telemetrie_einrichten.bat`, restart the launcher through its icon in the notification area, `Kontostand_aufzeichnen.bat` with the autostart question), short and detailed instructions and the note for installations under C:\Program Files.
  - **② Connect the Star Citizen folder.**
  - **③ Install as an app (optional).**
  - As long as no recorder data arrives, the bar shows **⬇ Set up the recorder …** and jumps to step ①. Once the recorder delivers data, the step shrinks to one line with a link to a new version.
  - Until now the download was only under Pilot → Sessions. It stays there too.

## [0.26.0] – 2026-12-01

### Added
- **📲 Install as an app, right in the overview.** In the bar next to “📡 Data sources” there is “📲 Install as an app …”. The button opens a section of its own in the data sources panel:
  - **Why:** the permission for the folder stays, the cockpit reads right after every start, it opens in its own window with its own icon.
  - **How:** if the browser offers its installation dialog, “📲 Install now” is enough. Otherwise there are numbered steps for Chrome (icon in the address bar or ⋮ → Cast, save and share → Install page as app) or Edge (… → Apps → Install this site as an app), and afterwards once “Allow all”. It also says how to remove the app again.
  - If the cockpit already runs as an app, it says “✓ as an app”. In the offline copy there is a pointer to the online version.
- **Minimal service worker** (`sw.js`, online only): it passes every request on to the network and caches nothing. Chrome only hands its installation dialog to the page if there is a fetch handler.

## [0.25.0] – 2026-12-01

### Added
- **📡 Data sources in the overview.** Instead of “Connect live data”, a foldout panel in the bar manages all connections to the game: Star Citizen folder (logs), balance and live state, each with its status (✓, 🔓 permission needed, ⚠ not found), the time it was last read and buttons to choose, change and switch back. It opens by itself as long as there is something to do.
- **One folder for everything.** If you choose the folder `StarCitizen`, the cockpit finds logs (`LIVE`, otherwise `PTU`), `SC-Cockpit\kontostand.jsonl` and `SC-Cockpit\zustand.json` by itself (with trade planner 1.47.0). Files chosen individually take precedence.
- **Reads by itself, in the background too.** With a remembered folder the cockpit loads the session reader in the background at the start: logs every 30 s, balance every 15 s, live state every 2.5 s, each only if the file has changed. Pilot does not have to be open for this, and “Read again” is not needed.
- **🔓 Allow all**: after a browser start one click asks for all permissions. If you choose “Allow on every visit” in Chrome's prompt, this is no longer needed.
- **Installable as an app** (Chrome/Edge: menu ⋮ → “Install”): manifest and an icon of its own. According to Chrome, installed apps keep the file permissions by themselves.

### Changed
- The overview only redraws when the session's summary has really changed (the reader now writes it every 15–30 s).

## [0.24.0] – 2026-12-01

### Added
- **On-board display live (stage 2).** With “📡 Connect live data …” in the bar at the top you choose once the file `zustand.json`, which the balance recorder writes next to `kontostand.jsonl` from trade planner 1.46.0 on. The cockpit remembers the file (Chrome/Edge) and reads it every 2.5 seconds while the overview is visible.
  - **Bar:** balance live with a green dot, state of the live stream (live, as of when, game disconnected) and “Other file …”.
  - **Ship:** the ship you are sitting in, from the telemetry, with hydrogen (bar, red below 15%), weapons and decoys. Without live data it stays the last ship from the Game.log.
  - **Vitals** as a panel of their own on the right: health, oxygen, hunger, thirst, body temperature and pulse, plus posture, gravity, outside temperature and air. Health and oxygen are marked as critical below 50%.
  - Values older than 10 seconds are shown in grey with the time instead of silently frozen. A denied permission or a vanished file is reported together with the way to fix it.
  - The meaning of the field numbers is kept in one place (`LM`). It is worked out from the probe of 29 Nov, not documented.

## [0.23.0] – 2026-12-01

### Changed
- **The overview is now an on-board display** modelled on the mobiGlas home screen, in a look of its own:
  - **At the top a bar** with balance, profit today, profit of the session and shard.
  - **On the left** are To do, Balance changes, and Jurisdiction and reputation. The balance changes can be switched between **Entries** (latest changes with the reason) and **Trips** (buy → sell per commodity with profit); the choice is remembered.
  - **In the middle** is the ship last used, with the top view from the component planner, location, cargo on board and loadout, below it session and trip with place, shard, duration, end, losses and the last trip.
  - **On the right** are cargo with the route and the guide to the place.
  - Fleet, items, map and workshop are in a foldout row below.
  - On the phone, ship, balance changes, To do and session come first.
- The session data comes from the summary that the tab **Pilot → Sessions** stores when reading (from trade planner 1.45.0 on). If the trade planner reads the logs in the same browser, the summary appears here too.

### Fixed
- The overview read the last session from an outdated cache (`scha_sessions_cache_v2`) that the trade planner no longer writes. The panel stayed empty or showed old data. “Guide to the place” now also takes the place from the new summary.

## [0.22.0] – 2026-12-01

### Added
- **Cargo → Ledger: commodity names lead to Routes & commodities.** A click on the name of a commodity (for example “Beryl”) opens the tab **Routes & commodities** at **All commodities**, searches for it and expands its row with all places to buy and sell (with trade planner 1.43.0).

### Fixed
- “all sell places ↗” in the ledger did nothing in the cockpit (the jump looked for the commodity list on its own page). It now also opens **Routes & commodities**.

## [0.21.0] – 2026-11-30

### Added
- **Cargo → Ledger recognises the commodity from the log by its price.** The build gives the Cargo area the prices per place from the trade planner. So under “Recognised in the log” the ledger suggests the commodity if the price at that place fits exactly one, as in trade planner 1.41.0. Remembered ID numbers and the fixed table `waren_kennnummern.json` come with the trade planner.

## [0.20.0] – 2026-11-30

### Changed
- **Backup: you can see which file it was.** In the comparison the column is headed “In the file “SC_Cockpit_Sicherung_….json” (date)”. After taking it over, the **Backup** window shows “✓ Last read: “…” (saved …) on …” until the next backup is read. No browser shows a full path; what you see is the file name.
- The tools built in also show after loading what was loaded (trade planner 1.40.0, blueprint planner 1.10.0, Wikelo planner 1.8.0); the cockpit takes this over with the next build.

## [0.19.0] – 2026-11-30

### Added
- **What is in this build?** The cockpit builds the tools (trade planner, ship purchase, blueprint and Wikelo planner, screenshot reader) in afresh on every run, even without a new cockpit version. So that you can see whether a correction is already in:
  - Below “SC Cockpit” is the **build date**.
  - **“What's new?”** lists the versions of the tools built in at the top, for example “Trade Planner 1.38.1”. The tooltip of the version number shows the same list.
  - The build reads the versions from the sources (`version.py`) or from the header of the published pages; if one is missing, it is silently left out.

## [0.18.0] – 2026-11-27

### Changed
- **Map: positions as on the star map.** Planets, jump points and the stations in Nyx now sit in the direction in which the in-game star map shows them (from above, not rotated; read off screenshots, as of 4.10.3). The distances stay compressed, the order from the star is correct.
  - **Pyro** has five planets: **Pyro IV is a moon of Pyro V** (the star map draws no orbit of its own for it; the wiki lists it as a planet). Places on Pyro IV are listed at Pyro V.
  - **Nyx** shows Nyx I–III and the Glaciem Ring with Delamar (Levski) as a belt. Nyx I–III are already on the star map but cannot be reached yet (Nyx I comes with 5.0); until then they stay grey. As soon as UEX lists places there, they appear without a change to the map.
  - The angles are kept in the build as a small table maintained by hand (`KARTE_LAGE`). It only needs updating when a patch changes celestial bodies or jump points (new systems 2027/2028).

## [0.17.0] – 2026-11-27

### Added
- **“Map” area** (system map concept, variant A). One schematic map per system, not to scale: star in the middle, planets on rings in their order, moons as small dots, places without a planet on the outer ring, jump points as exits at the edge. Each planet says what is there: 📦 cargo, 🎖 items, 🚀 ships, ☑ open reminders, 🏠 home base, ★ favourites, ⏱ last here. Empty planets stay visible in grey.
  - On the right the list of places per planet with the same details; a click on a planet opens its entry, a place leads to the ledger. On narrow screens only the list remains.
  - Switch between Stanton / Pyro / Nyx; the system of your home base comes first.
  - The position comes from UEX (planet, moon, orbit per place, from trade planner 1.31.0 on), the order of the planets and the moons from the Star Citizen Wiki. The daily build fetches both anew; nothing is maintained by hand.
- **Overview:** a “Map” panel with the systems in which something of yours is stored.

## [0.16.0] – 2026-11-27

### Added
- **Overview after the situation report concept (sketch C).**
  - **Cargo:** storage value in aUEC, calculated as in the ledger (UEX selling price; posts without a price are named), and the first of the “Top legal bulk routes” from “Routes & commodities” with profit per SCU and the date of the prices.
  - **Fleet:** per ship, how many swapped parts still have to be bought (like the rows of the shopping list, without “I have it”).
  - **Workshop:** selected blueprints and how many of their materials the stock you entered covers (like the blueprint planner's procurement table); Wikelo trades your stock already covers (without completed and withdrawn ones).
  - **Guide to the place:** replaces the guides panel. It names the guides for your places (home base, favourites, places with cargo, items or ships, last session) and opens them in the Guides area. Which guide belongs to which place is maintained by hand: Contested Zones, Onyx, Hathor OLP/PAF, QV Breaker, ASD Labs, loot places.
- If a source does not arrive during the build, the panel says “not available at build time”.

## [0.15.0] – 2026-11-27

### Added
- **Favourites and ship locations** in the cargo ledger (from trade planner 1.30.0): mark places as ★ favourites, they come right after the home base; record at a place which ships are there.
- **Overview, “Fleet” panel:** each ship shows its location if it is entered in the ledger; the place name is a jump point.

## [0.14.0] – 2026-11-27

### Added
- **Home base.** In the cargo ledger you can mark a place as your home base (from trade planner 1.29.0). It then comes first in all lists of places and destinations, marked with 🏠. In the overview the home base leads the “Cargo” panel, even if nothing is stored there right now.

### Changed
- **Cargo → Items: choose the place as in the ledger.** Instead of a selection field you choose a ship on the left or a place on the right; the middle shows the items there and the form. Without a chosen place it shows all items with search and grouping. The chosen place is kept when you switch between ledger and items.

## [0.13.1] – 2026-11-27

### Fixed
- **New versions of the areas reached the browser late.** Fleet, cargo, pilot, workshop and the embedded tools were loaded with the cockpit version as the cache key. If only a tool built in changes (most recently the ship purchase planner with “I have it”), the cockpit version stays the same, and the browser was allowed to keep using the old file. Each file now carries a key made from its content: changed files are fetched anew, unchanged ones stay in the cache.
- Still true: the browser keeps the start page itself for up to ten minutes (set by GitHub Pages), and an open tab does not reload an area. If in doubt, reload with Ctrl+F5.

## [0.13.0] – 2026-11-27

### Added
- **Overview: place and ship of the last session are jump points.** The last place opens the cargo ledger at that place, the last ship opens the fleet with that ship.
  - The place becomes a jump point once the “Pilot” area has read the session; there the name from the game log is matched to a place in the ledger (the same matching as in the “Sessions” tab).
  - The ship becomes a jump point if its name from the game log fits exactly one model in your fleet. If you have several ships of this model, the first one opens.
  - If a name cannot be matched clearly, it stays plain text as before.

## [0.12.0] – 2026-11-27

### Added
- **Cargo: “Items” sub-tab.** Next to the ledger there is the book for important items (from trade planner 1.27.0): medals, MG Scrip, barter goods and resources with quality, per place or ship, with search and grouping. Address: `#/fracht/items`.
- **Overview: “Items” panel** with the number of items and places and the five with the most pieces. The names are jump points: a click shows the item at all places.
- The items are part of the ledger's state. The backup file and “To the phone” therefore take them along without any extra step.

## [0.11.0] – 2026-11-27

### Added
- **Names are jump points.** A name now leads to the thing it means: a ship's name opens the fleet with exactly that ship, a place name the cargo ledger at that place, the name of a client its entry in the reputation. This applies in the overview (To do, Fleet, Cargo, Reputation) and in the reminder bar. Jump points are underlined and can be reached by keyboard.
- **Fleet: shopping list by price or by few places** and **assignable nose turret of the Hornet Mk II** (from ship purchase planner 1.15.0).

### Changed
- In “To do” the place name replaces the button “In the ledger →”; it leads to the same spot.

### Not yet
- Place and ship of the “Last session” are not jump points yet: the names from the game log are not yet matched to the ledger's places and the fleet's ships.

## [0.10.1] – 2026-11-26

### Changed
- **Preparation for redirecting the single pages.** The addresses of the trade, ship purchase, blueprint and Wikelo planners and of the screenshot reader will redirect to the cockpit; each page itself is then next to it under `app.html`. “Open in the existing tool” therefore points to `app.html`, and the build fetches the pages from there.
- The workshop has one address per tool: `#/werkstatt/bauplan` and `#/werkstatt/wikelo`.

## [0.10.0] – 2026-11-26

### Added
- **“To the phone” in the cockpit.** The cargo ledger and the reputation now have the button **To the phone …** as in the trade planner: the state is packed as a link and QR code; the part after “#” is never sent to a server.
- **The link leads to the cockpit.** On the phone it opens the cockpit right in the matching area: the ledger under “Cargo”, the reputation under “Pilot”. The ledger asks before replacing an existing state; undo is possible.

### Known
- As before, the ledger (ships, cargo, notes) and the reputation are transferred. Reminders, fleet and loadouts travel with the backup file.
- Links from the trade planner still open the trade planner, links from the cockpit the cockpit.
- The QR code needs a connection; without one the link remains for copying.

## [0.9.0] – 2026-11-26

### Added
- **Routes and commodities in the cockpit.** “Cargo” now has three sub-tabs: Ledger, **Routes & commodities** (routes, all commodities, by place to sell, by place to buy) and **Reader**.
- **Screenshot reader in the cockpit.** The “Reader” sub-tab reads prices from screenshots of the trading consoles, like the existing page. It loads the text recognition from the internet.
- **Ship purchase in the cockpit.** “Fleet” has two sub-tabs: My ships and **Ship purchase** (prices and locations of purchasable ships, wish list with a budget).
- **One address per sub-tab.** `#/fracht/handel`, `#/fracht/auswerter` and `#/flotte/schiffskauf` open the sub-tab directly.

### Changed
- The pointers “Still in the existing tool” at the bottom of Cargo and Fleet are gone.
- The three tools only load when you open their sub-tab. If that fails, there is a message with “Try again” and a link to the existing page.

### Known
- The sub-tab “Routes & commodities” shows the data from star-head. Your own reader exports that you build into the trade planner locally are not included here.
- “To the phone” is still only in the trade planner.
- Without a connection the reader starts but cannot read pictures; a note at the top of the sub-tab says so.

## [0.8.0] – 2026-11-26

### Added
- **One backup file for everything.** “Backup …” in the settings saves a file with everything you have created: fleet, loadouts, reminders, cargo ledger with notes, reputation alignments, selection and stock of the blueprint and Wikelo planners, the ship purchase wish list. That lets you take your data along: to the offline package, to a second computer or to another browser.
- **Reading with a comparison.** Before taking it over, the dialog shows per area what is in the browser now and what is in the file; differences are highlighted. Taking it over replaces the state in all areas.
- **A way back.** The state before reading stays in the browser; “Restore the state before the import” brings it back. If the browser's storage is not large enough, the cockpit saves it as a file instead.

### Known
- Not backed up are price data and sessions read (they can be loaded again; the sessions contain server addresses from the game logs) and language and light/dark (they belong to the device).
- The backup is saving and reading by hand. The cargo ledger's save file, which writes itself, stays separate from it.
- If other tabs have the cockpit or a planner open while you read a backup, they may write the old state back. Close them first.

## [0.7.0] – 2026-11-26

### Added
- **The guides have moved in.** The “Guides” area shows the overview of all field manuals and flyers with their cards. A click on a guide opens it in the cockpit in a reading frame; “← All guides” leads back, “In a new tab ↗” opens it on its own. Flyers and PDFs open in a new tab.
- The overview follows the cockpit's language and light/dark.
- With this, all six areas have moved in.

### Known
- The guides themselves are on the guide site and need the internet, in the offline package too. An open guide keeps its own choice of language and colours.
- The section “Planners & tools” of the guide overview is hidden in the cockpit; here the planners are the areas in the sidebar.
- Not moved in yet are the trade planner's routes and commodity lists, the ship purchase and the screenshot reader. They are linked at the bottom of “Cargo” and “Fleet”.

## [0.6.0] – 2026-11-26

### Added
- **The workshop has moved in.** The “Workshop” area now contains the **blueprint planner** and the **Wikelo planner** as sub-tabs, on the same page, without a new tab. Selection, stock and progress are the same as in the single tools; online your state from there is already present.
- Both follow the cockpit's language and light/dark. Their own row with “Manual + how-to”, “What's new?”, “Load latest build” and the tool buttons stays, so that you have each planner's manual at hand.

### Technical
- The two planners are whole pages made from a template. They are not rewritten; instead each finished page runs in a shielded area (shadow root): styles and identifiers stay there, and the page's script works on this area instead of the whole document. For this the build takes each tool's published page.

### Known
- The pictures in the blueprint planner come from the internet, as they do there; offline they stay empty.
- In a narrow window both planners follow the width of the window, not of their column. “Collapse »” on the reminder bar gives them more room.
- The workshop is not in the overview yet and creates no reminders.

## [0.5.0] – 2026-11-26

### Added
- **Pilot has moved in.** The “Pilot” area now contains the tabs **Reputation** and **Sessions** from the trade planner: reputation per organization as a bar to the next rank (aligned with the mobiGlas, also by screenshot), and the game sessions with shard, place, ship and crash. Online, alignments and the remembered log folder from there are already present. Both read the game logs only on your computer.
- **Reputation in the overview.** The overview shows the aligned organizations with rank and estimated progress to the next rank: favourites first, then whoever is closest to the next rank. The state is the one the Pilot area last saw.
- The last place of a session leads to the place in the cargo ledger with one click. “To the sessions” in the overview opens the Sessions tab directly.

### Known
- For now, “To the phone” for the reputation is only in the trade planner.
- The reputation in the overview only changes when you open the Pilot area; the overview does not read the logs itself.

## [0.4.0] – 2026-11-26

### Added
- **The overview as a situation report.** The start page now shows the current state instead of tiles:
  - **To do:** all open reminders, grouped by place, with the purchase total per place. You tick them off right there. “In the ledger →” opens the place in the cargo ledger.
  - **Fleet:** per ship, how many parts are swapped, how much cargo is on board and how many reminders are open.
  - **Cargo:** SCU in total, number of places and notes, the five places and ships with the most cargo.
  - **Last session:** time, end (also a crash), last place, last ship and shard of the session last read, from the trade planner's “Sessions” tab.

### Known
- The overview only reads what the areas have saved in the browser. Commodity names and storage value are therefore only in the ledger itself.
- “Last session” shows the last completed session that was read, not the current one. Place and ship appear with the name from the game log.

## [0.3.0] – 2026-11-26

### Added
- **Cargo has moved in.** The “Cargo” area now contains the cargo ledger: book cargo in and move it, ships with their cargo hold, notes per place and ship, search, export and save file. It is the same ledger as in the trade planner; online your state from there is already present.
- **Reminders at their place.** A chosen place shows under “To do here” the open reminders that belong there. Purchase reminders from the fleet land at their dealer's place, with ship, dealer and price. You tick them off there and create new reminders for the place or the ship. Places with reminders carry “☑ n reminders” in the list.
- **Collapse the reminder bar.** “Collapse »” turns the bar into a narrow strip with the number of open reminders and gives the area more room; the cockpit remembers your choice.

### Known
- The ledger in the cockpit does not name the best place to sell per commodity yet (only the UEX average price); that comes with the routes. For now “To the phone” is only in the trade planner.
- Three dealers cannot be matched to a place yet (two in GrimHEX, one at Kabir's Post); their reminders are only in the bar.

## [0.2.0] – 2026-11-26

### Added
- **The fleet has moved in.** The “Fleet” area now contains the component planner: view ships, add them to the fleet, name them, swap parts, shopping list. These are the same ships and data as in the ship purchase planner; online your fleet and loadouts from there are already present.
- **Shopping list as reminders.** Below the shopping list a button takes over the swapped parts as reminders, per part with number, cheapest dealer and price. After that the open reminders follow the shopping list by themselves; ticked ones stay as they are. “Stop keeping reminders” ends this for a ship.
- **Reminders with a ship.** You can assign a reminder of your own to a ship in your fleet. Reminders show ship, dealer and price.
- **Link to a loadout** (`#kp=…`) opens the fleet in the cockpit with the ship as a preview.

### Changed
- On phone and tablet, language, light/dark, manual, “What's new?” and offline package are folded into “Settings” so that the content starts earlier.
- Up to a window width of 1560 px, sidebar and reminder bar are a little narrower so that the component planner has room for its three columns.
- The build fetches the component planner's source from the repository StarCitizen-Schiffskauf-Planer and runs daily so that game data and prices stay fresh.

## [0.1.0] – 2026-11-26

### Added
- **Framework of the cockpit.** One page with a sidebar for the areas **Overview**, **Fleet**, **Cargo**, **Workshop**, **Guides** and **Pilot**. Each area is only loaded when first opened.
- **Reminder bar** on the right, always visible: create reminders of your own, tick them off, remove them (with “Undo”), remove completed ones together.
- **Shared data:** the overview and the areas show what the cockpit already knows from the shared fleet and the cargo ledger (ships, SCU, places with cargo, notes). Online the cockpit shares this data with the existing tools.
- **Areas as signposts:** fleet, cargo, workshop, guides and pilot have not moved in yet. Their pages lead to the existing tool.
- **Offline package:** start file `SC_Cockpit.html` plus the folder `bereiche`, runs with a double click without a server.
- Language DE/EN, light/dark, “Manual + how-to” and “What's new?” as in the single tools.
