# Quellen und Drittanbieter · Sources and third parties

[English version below](#english)

Stand 06.12.2026. Das Cockpit holt fremde Daten **beim Bau** (Python-Skripte, `urllib`) und legt sie in die Seite. Im Browser lädt es zur Laufzeit nur Schriften, Bilder und zwei Bibliotheken nach (Tabelle 3).

**Belegstufe der Spalte „Bedingungen“:** „gelesen“ = selbst nachgesehen am 06.12.2026; „nicht geprüft“ = keine Nutzungsbedingungen gefunden oder nicht gelesen.

## 1. Daten

| Quelle | Was | Wofür im Cockpit | Weg | Bedingungen |
|---|---|---|---|---|
| [star-head.de](https://star-head.de) (API `api.star-head.de`) | Waren, Shops, Preise, Orte, Baupläne mit Rezepten | Routen & Waren, Werkstatt (Baupläne, Wikelo-Erzpreise) | über Handels-, Bauplan- und Wikelo-Planer | nicht geprüft |
| [UEX](https://uexcorp.space) (API 2.0) | Schiffe mit Laderaum, Kauf-/Mietpreise, Terminals, Waren | Flotte, Schiffskauf, Fracht-Logbuch, Lagerwert (Angebote) | `cockpit_bauen.py` (`vehicles`), Schiffskauf- und Handels-Planer | nicht geprüft |
| [Star Citizen Wiki API](https://api.star-citizen.wiki) | Komponenten mit Kennwerten und UEX-Angeboten, Gegenstandspreise | Flotte/Komponenten, Lagerwert | Schiffskauf- und Handels-Planer | nicht geprüft |
| Spieldaten von Star Citizen (`Game2.dcb`, englische `global.ini`) | Wirkung der Materialqualität auf gecraftete Schiffsteile, deren Normalwerte | Flotte/Komponenten, Inventar | Schiffskauf-Planer, Handels-Planer | © Cloud Imperium Games; nur Zahlen, Kennungen und Namen |
| [seeknd – Wikelo](https://seeknd.github.io/Wikelo/) | Wikelo-Angebote, Rezepte, Tauschkurse | Werkstatt / Wikelo | über den Wikelo-Planer | nicht geprüft |
| [sc-market.space](https://sc-market.space) (API `game-data`) | Ruf-Leitern (nur noch als Ergänzung) | Pilot / Ruf | über den Handels-Planer (`ruf_daten.py --sc-market`) | nicht geprüft |
| Spieldaten von Star Citizen (`Data.p4k` → `Game2.dcb`, `global.ini`) | Aufträge, Ruf-Beträge und -Leitern, Bauplan-Pools, Namen und Kategorien der Baupläne, Waren-Kennungen, Gegenstandskatalog, Planeten und Monde der Karte, Laderaum-Berichtigung | Pilot / Ruf, Werkstatt (Herkunft), Fracht / Inventar, Karte | Skripte in Handels-, Bauplan- und Schiffskauf-Planer sowie `werkzeuge/spieldaten/karte_bauen.py` (→ `karte_spiel.json`), vom eigenen Spielordner | © Cloud Imperium Games; übernommen sind Zahlen, Kennungen und Namen, dazu die englischen Missionsbeschreibungen im Wortlaut (Pilot / Ruf, Text © CIG; eine ausdrückliche Erlaubnis dafür ist uns nicht bekannt) |
| Deutsche Community-Übersetzung der `global.ini` (SC-Deutsch, vom Spieler installiert) | Anmerkungen „# Ruf: … XP“, deutsche Rangnamen | Pilot / Ruf (Rangnamen, Zuordnung Organisation → Leiter) | `ruf_daten.py` im Handels-Planer | nicht geprüft |
| Eigene Bildschirmfotos | mobiGlas-Ruf, Handelskonsolen, Menüs | Ruf-Abgleich, Preise (Auswerter), Draufsichten | von Hand | eigene Aufnahmen; Spielinhalt © CIG |
| Eigene Bildschirmfotos von Schiffen (Robert Seebauer, Dezember 2026) | Vanguard Warden, Arrow, Asgard, MOLE Teach's Special, Clipper, Cutlass Red, Hull B | Vorgabebilder der Schiffe (`bilder/schiffe/`, auf 960 px verkleinert) | von Hand | eigene Aufnahmen; Spielinhalt © CIG |

Deine eigenen Daten (Game.log, Kontostand-Rekorder, Logbuch) liest die Seite nur in deinem Browser; nichts davon wird versendet (siehe README, „Daten und Datenschutz“).

## 2. Bilder

| Quelle | Was |
|---|---|
| [Star Citizen Wiki](https://starcitizen.tools) (`media.starcitizen.tools`) | Kachelbilder der Werkstatt (rund 1.000 Dateien) |
| [Star-Citizen-Wiki (deutsch)](https://star-citizen.wiki) (`cdn.star-citizen.wiki`) | 78 Kachelbilder der Werkstatt |
| Eigene Aufnahmen | Kachelbilder, Draufsichten |
| [scminer.rocks](https://scminer.rocks), [erkul.games](https://www.erkul.games/), [verseguide.com](https://verseguide.com/) | Ausschnitte der Startseiten als Kachelbild der Links unter „Externe Tools“ (aufgenommen 15.12.2026, VerseGuide von der gleich gestalteten PTU-Fassung, `bilder/extern/`); Gestaltung und Logos gehören den Betreibern, Nutzungsbedingungen nicht geprüft |

**Bilder und Spielinhalte © CIG, Herkunft: Star Citizen Wiki.** Die Bilder zeigen Gegenstände aus dem Spiel (Screenshots und Freisteller davon) und werden beim Ansehen vom Wiki geladen (verlinkt, nicht kopiert).

Zur Einordnung: Das Wiki führt viele dieser Dateien als „Own work“ unter CC BY-SA 4.0 oder CC0 (Abfrage aller Dateien am 06.12.2026: 606 × CC BY-SA, 236 × CC0, 205 × CIG/RSI, 24 ohne Angabe). Wir gehen davon aus, dass ein bloßer Screenshot oder Freisteller keine eigenen Rechte des Hochladers begründet und die Rechte bei Cloud Imperium Games liegen (Einschätzung, keine Rechtsauskunft). Wer als Urheber eines Bildes eine Nennung wünscht, meldet sich über ein Issue in diesem Repo.

## 3. Zur Laufzeit nachgeladen

| Was | Von | Lizenz | Wofür |
|---|---|---|---|
| Schriften | Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) | Exo 2 und Rajdhani, SIL Open Font License | Schrift; ohne Verbindung Systemschriften. Google sieht dabei deine IP-Adresse. |
| tesseract.js 5.1.1 | cdn.jsdelivr.net (mit SRI-Prüfsumme) | Apache-2.0 | Texterkennung (Ruf-Abgleich, Auswerter), erst beim ersten Gebrauch. Kern und Sprachdaten lädt die Bibliothek nach ihrer Voreinstellung selbst nach (vermutlich ebenfalls jsDelivr, nicht geprüft) |
| qrcode-generator 1.4.4 | cdn.jsdelivr.net (mit SRI-Prüfsumme) | MIT | QR-Code für die Handy-Ansicht, erst beim ersten Gebrauch |

## 4. Marke und Fan-Hinweis

Hinweis im Wortlaut, den CIG für Fan-Werke vorgibt (Fankit Agreement, Ziff. 2.7):

> This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.

Kostenlos, ohne Werbung, ohne Gebühren. Die Tools nutzen kein Material aus dem Fankit; Spielbilder sind von CIG geduldet, eine ausdrückliche Erlaubnis gibt es dafür nicht (Einschätzung, siehe RSI-Nutzungsbedingungen Abschnitt XIII).

---

## English

As of 6 December 2026, added to on 15 December 2026. The cockpit fetches third-party data **at build time** (Python scripts) and puts it into the page. In the browser it only loads fonts, images and two libraries (table 3).

**Column “Terms”:** “not checked” means no terms of use were found or they were not read.

### 1. Data

| Source | What | Used for | Way | Terms |
|---|---|---|---|---|
| [star-head.de](https://star-head.de) (API `api.star-head.de`) | Commodities, shops, prices, places, blueprints with recipes | Routes & commodities, workshop (blueprints, Wikelo ore prices) | via the trade, blueprint and Wikelo planners | not checked |
| [UEX](https://uexcorp.space) (API 2.0) | Ships with cargo hold, purchase and rental prices, terminals, commodities | Fleet, ship purchase, cargo ledger, stock value (offers) | `cockpit_bauen.py` (`vehicles`), ship purchase and trade planners | not checked |
| [Star Citizen Wiki API](https://api.star-citizen.wiki) | Components with stats and UEX offers, item prices | Fleet / components, stock value | ship purchase and trade planners | not checked |
| Star Citizen game data (`Game2.dcb`, English `global.ini`) | Effect of material quality on crafted ship parts, their normal values | Fleet / components, inventory | ship purchase planner, trade planner | © Cloud Imperium Games; numbers, identifiers and names only |
| [seeknd – Wikelo](https://seeknd.github.io/Wikelo/) | Wikelo offers, recipes, exchange rates | Workshop / Wikelo | via the Wikelo planner | not checked |
| [sc-market.space](https://sc-market.space) (API `game-data`) | Reputation ladders (only as an addition now) | Pilot / reputation | via the trade planner (`ruf_daten.py --sc-market`) | not checked |
| Star Citizen game data (`Data.p4k` → `Game2.dcb`, `global.ini`) | Contracts, reputation amounts and ladders, blueprint pools, names and categories of the blueprints, commodity IDs, item catalogue, planets and moons of the map, cargo hold corrections | Pilot / reputation, workshop (origin), cargo / inventory, map | scripts in the trade, blueprint and ship purchase planners and `werkzeuge/spieldaten/karte_bauen.py` (→ `karte_spiel.json`), from our own game folder | © Cloud Imperium Games; we took numbers, IDs and names, plus the English mission descriptions verbatim (Pilot / reputation, text © CIG; we know of no explicit permission for these) |
| German community translation of `global.ini` (SC-Deutsch, installed by the player) | Notes “# Ruf: … XP”, German rank names | Pilot / reputation (rank names, which ladder belongs to which organisation) | `ruf_daten.py` in the trade planner | not checked |
| Own screenshots | mobiGlas reputation, trade consoles, menus | Reputation alignment, prices (screenshot reader), top views | by hand | own captures; game content © CIG |
| Own screenshots of ships (Robert Seebauer, December 2026) | Vanguard Warden, Arrow, Asgard, MOLE Teach's Special, Clipper, Cutlass Red, Hull B | Default ship pictures (`bilder/schiffe/`, scaled to 960 px) | by hand | own captures; game content © CIG |

The page reads your own data (Game.log, balance recorder, ledger) in your browser only; none of it is sent anywhere (see README).

### 2. Images

| Source | What |
|---|---|
| [Star Citizen Wiki](https://starcitizen.tools) (`media.starcitizen.tools`) | Tile images of the workshop (about 1,000 files) |
| [German Star Citizen Wiki](https://star-citizen.wiki) (`cdn.star-citizen.wiki`) | 78 tile images of the workshop |
| Own captures | Tile images, top views |
| [scminer.rocks](https://scminer.rocks), [erkul.games](https://www.erkul.games/), [verseguide.com](https://verseguide.com/) | Crops of the start pages as tile images of the links under “External tools” (captured 15 December 2026, VerseGuide from its PTU version of the same design, `bilder/extern/`); design and logos belong to the operators, terms of use not checked |

**Images and game content © CIG, taken from the Star Citizen Wiki.** The images show items from the game (screenshots and cut-outs) and load from the wiki when you view them (linked, not copied).

The wiki labels many of these files “own work” under CC BY-SA 4.0 or CC0 (all files queried on 6 December 2026: 606 × CC BY-SA, 236 × CC0, 205 × CIG/RSI, 24 without a label). We assume that a bare screenshot or cut-out gives the uploader no rights of their own and that the rights are with Cloud Imperium Games (assessment, not legal advice). If you made an image and want to be named, please open an issue in this repository.

### 3. Loaded at run time

| What | From | Licence | Used for |
|---|---|---|---|
| Fonts | Google Fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) | Exo 2 and Rajdhani, SIL Open Font License | Type; system fonts without a connection. Google sees your IP address. |
| tesseract.js 5.1.1 | cdn.jsdelivr.net (with SRI checksum) | Apache-2.0 | Text recognition (reputation alignment, screenshot reader), on first use only. The library loads its core and language data by its own defaults (presumably from jsDelivr too, not checked) |
| qrcode-generator 1.4.4 | cdn.jsdelivr.net (with SRI checksum) | MIT | QR code for the phone view, on first use only |

### 4. Trademark and fan notice

Wording that CIG prescribes for fan works (Fankit Agreement, section 2.7):

> This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.

Free, no ads, no fees. The tools use no Fankit material; CIG tolerates game images, but there is no explicit permission for them (assessment, see RSI Terms of Service, section XIII).
