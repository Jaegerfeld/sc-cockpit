# Changelog

Alle nennenswerten Änderungen an diesem Projekt. Format nach [Keep a Changelog](https://keepachangelog.com/de/1.0.0/), Versionierung nach [SemVer](https://semver.org/lang/de/).

## [0.59.0] – 2027-01-02

### Geändert
- **Fracht einbuchen** (aus Handels-Planer 1.96.0): Die Anzahl startet bei 0 statt 1, so ergibt **+5** genau 5. Solange du **Alt** gedrückt hältst, heißen die Knöpfe **−1**, **−5**, **−10** und **−50** und ziehen ab, nie unter 0.

## [0.58.0] – 2027-01-02

### Neu
- **Fracht → Logbuch: ein Schiff oder einen Ort per Knopf leeren** (aus Handels-Planer 1.95.0). Am gewählten Schiff bucht **🗑 Laderaum leeren …**, am gewählten Ort **🗑 Lager leeren …** alle Fracht dort aus; ein Dialog nennt vorher Menge, Posten und Sorten. Der Papierkorb **🗑** rechts an einer Ware bucht nur diese Sorte aus, ohne Rückfrage. Rückgängig geht, solange die Seite offen bleibt. Gedacht zum schnellen Aufräumen, wenn das Log einen Verkauf oder Schiffswechsel nicht erkannt hat.
- **Fracht einbuchen: Anzahl per Klick hochzählen** (aus Handels-Planer 1.95.0). Neben dem Feld **Anzahl** stehen die Knöpfe **+1**, **+5**, **+10** und **+50**; jeder Klick zählt die Zahl im Feld um diesen Schritt hoch.

## [0.57.0] – 2026-12-31

### Neu
- **Vorgabebilder für sieben Schiffe:** Aegis Vanguard Warden, Anvil Arrow, Anvil Asgard, Argo MOLE Teach's Special, Drake Clipper, Drake Cutlass Red und MISC Hull B zeigen in Übersicht und Flotte ein Bild aus dem Spiel statt der Draufsicht, solange du kein eigenes hast. Ein eigenes Bild ersetzt es wie bisher. Die Bilder liegen in einer eigenen Datei und werden nach dem Start nachgeladen.

## [0.56.0] – 2026-12-31

### Neu
- **Bilder aus einer ZIP-Datei übernehmen.** Im Bilder-Dialog übernimmt **⬆ Bilder aus ZIP übernehmen …** die Bilder aus einer ZIP-Datei, die ein Mitspieler mit „Alle eigenen Bilder herunterladen“ erstellt hat. Man kann die Datei auch in den Dialog ziehen. Das geht in jedem Browser, auch wenn die Datei unter Windows neu gepackt wurde. Ein eigenes Bild, das neuer ist, bleibt; der Dialog sagt, wie viele Bilder übernommen und wie viele behalten wurden.

## [0.55.0] – 2026-12-31

### Neu
- **Eigene Bilder weitergeben.** Im Bilder-Dialog lädt **⬇ Alle eigenen Bilder herunterladen** alle Bilder als eine ZIP-Datei herunter, mit einer kurzen Anleitung. Die Dateien heißen wie im Bilderordner. Entpackt ein Mitspieler sie in seinen Bilderordner, zeigen seine Schiffe desselben Modells ohne eigenes Bild sie. Die Datei entsteht im Browser; versendet wird nichts.

## [0.54.3] – 2026-12-30

### Behoben
- **Flotte bleibt, wenn das Star Citizen Wiki ausfällt.** Am 30.12. war die Wiki-API nicht erreichbar; der Bau ließ den Komponenten-Planer weg, die Flotte zeigte nur einen Wegweiser. Jetzt nimmt der Bau in dem Fall den zuletzt veröffentlichten Stand des Schiffskauf-Planers (ab 1.36.1). Die Zeile „Stand“ zeigt dessen Datum.

## [0.54.2] – 2026-12-30

### Behoben
- **Ruf: Screenshot-Abgleich mit übersetzten Fraktionsnamen** (aus Handels-Planer 1.93.2): Mit deutscher Übersetzung heißt United Resource Workers im mobiGlas „Vereinten Ressourcenarbeiter“; solche Bilder werden jetzt erkannt. Der Name kommt aus deiner Sprachdatei (unter „Missionstexte anzeigen“ gewählt oder im verbundenen Spielordner). Eine früher gewählte Sprachdatei einmal neu wählen.

## [0.54.1] – 2026-12-29

### Behoben
- **Inventar** (aus Handels-Planer 1.93.1): Einträge mit Spiel-Klassennamen, etwa „Carryable 1H SQ Pyro Serverblade 7“, oder mit angehängter Objektnummer aus dem Game.log finden ihren Katalogeintrag (hier „DCHS-07 Engineering Maintenance Comp-Board“).

## [0.54.0] – 2026-12-29

### Neu
- **Inventar zeigt, was ein Teil ist** (aus Handels-Planer 1.93.0): Unter Schiffskomponenten und Waffen stehen Art, Größe, Klasse und Güte, zum Beispiel „Bolide – Kraftwerk · S2 · Military · Güte B“ oder „GVSR Repeater – Laser-Repetierer · S2“. Angaben aus den Spieldaten; was das Spiel nicht nennt, entfällt.

## [0.53.2] – 2026-12-29

### Behoben
- **People's Service Station Delta** steht auf der Nyx-Karte jetzt direkt neben Nyx I, wie seit 5.0 auf der Sternkarte im Spiel, statt auf dem äußeren Ring.

## [0.53.1] – 2026-12-29

### Geändert
- **Rohstoffe der Gürtel.** Im Listeneintrag von Aaron Halo, Glaciem Ring und Keeger Belt führt **⛏** jetzt zur Rohstofftabelle (Guide „Rohstoffe je Ort“, dort neu mit vier Gürteln samt Yela Ring) statt „noch keine Daten“.

## [0.53.0] – 2026-12-29

### Neu
- **Asteroidengürtel auf der Karte.** Aaron Halo (Stanton, zwischen Crusader und ArcCorp), Glaciem Ring und Keeger Belt (Nyx) als gepunktete Ringe mit Namen. Ein Klick auf den Namen öffnet den Listeneintrag mit dem Text aus dem Spiel, den Orten im Gürtel (Levski, die People's Service Stations) und beim Keeger Belt der Zahl der QV Breaker Stations (60 laut Spieldaten).
- **Transitpunkte** Glaciem Alpha, Bravo und Charlie als Rauten auf dem Glaciem Ring, an ihrer Stelle auf der Sternenkarte.
- **Lagrange-Punkte** in Stanton und Pyro als kleine Rauten auf der Bahn ihres Planeten: L3 gegenüber, L4 60° vor, L5 60° hinter dem Planeten, L1 innen, L2 außen. Ihre Stationen stehen in der Liste jetzt unter „Lagrange-Punkte von …“ statt beim Planeten, mit Fracht wie jeder Ort. Namen erscheinen beim gewählten Planeten oder Punkt und wo etwas von dir liegt.
- **Gateways anklickbar.** Sechsecke am Rand; ihr Listeneintrag zeigt die Gateway-Station mit Fracht und **Karte … öffnen →**, das zum Zielsystem wechselt.
- **Yela Ring** um Yela in der Planetenansicht von Crusader.

### Geändert
- Endgame gehört zu Terminus (Pyro VI L3), wie in den Spieldaten; bisher stand es bei Pyro V.

## [0.52.0] – 2026-12-29

### Neu
- **Monde auf der Karte.** Jeder Planet zeigt alle seine Monde als Kreise auf einer dünnen Bahn, darunter steht „3 Monde“. Monde, auf denen etwas von dir liegt, haben einen blauen Rand.
- **Planetenansicht.** Ein Klick auf einen Planeten zoomt hinein: der Planet groß in der Mitte, seine Monde mit Namen im Kreis (Winkel schematisch). Ein Klick auf einen Mond markiert ihn und zeigt in der Liste seine Orte. **← System** oder Esc führt zurück.
- **Link zu den Rohstoffen.** In der Planetenansicht und im aufgeklappten Listeneintrag führt **⛏** je Planet und Mond direkt zu seinen Rohstoffen: Nyx I zur Rohstoffkarte, 25 Orte in Stanton und Pyro zur Rohstofftabelle (Guide „Rohstoffe je Ort“), geöffnet am richtigen Ort in einem neuen Tab. Wo es keine Daten gibt (Crusader, ArcCorp, Pyro V, Nyx II, Nyx III, Delamar), steht „keine Daten“.

### Geändert
- Monde stehen in der Reihenfolge der Spieldaten statt alphabetisch; bei Pyro V fehlte bisher einer der sieben Monde auf der Karte.

## [0.51.0] – 2026-12-28

### Neu
- **Sicherungsordner wählbar (Chrome, Edge).** Im Dialog **Sicherung …** wählst du einen festen Ordner, zum Beispiel in OneDrive. Dort liegt immer die neueste Sicherung, dazu die letzten 20 unter `Verlauf`. Ohne Ordner bleibt es beim Download.
- **Automatik je Server (zwei Schalter, beide aus).** Beim Beitritt zu einem Server lädt das Cockpit eine neuere Sicherung aus dem Ordner – ohne Rückfrage nur, wenn du hier seit dem letzten Abgleich nichts geändert hast, sonst fragt es. Am Ende einer Sitzung sichert es: 5 Minuten nach dem Verlassen eines Servers, wenn du nicht wieder beitrittst, sofort beim Beenden oder Absturz des Spiels. Über eine neuere Sicherung von einem anderen Rechner schreibt es nie ohne Rückfrage. Beitritt und Trennung kommen aus dem Game.log (Handels-Planer 1.91.0); der Star-Citizen-Ordner muss unter **📡 Datenquellen** verbunden sein.
- **🔓 Alles erlauben** fragt nach einem Browser-Neustart auch nach dem Sicherungsordner.

## [0.50.1] – 2026-12-21

### Geändert
- **Alle 36 Basen mit Frachtaufzug auf Nyx I stehen jetzt auf der Karte und unter Fracht**, ohne dass du sie erst besuchen musst. Die Namen kommen aus den Spieldaten (Handels-Planer 1.89.0). Neue Basen nach einem Patch lernt das Cockpit weiter über Pilot → Sitzungen; der Hinweis an leeren Planeten sagt das jetzt so.

## [0.50.0] – 2026-12-21

### Neu
- **Basen auf Nyx I auf der Karte und unter Fracht.** Nyx I baut seine Basen beim Spielen selbst, keine Datenquelle kennt sie vorher. Öffnest du dort einen Frachtaufzug und liest unter **Pilot → Sitzungen** das Log ein, lernt das Cockpit den Ort (z. B. „Shubin Center FTK-723“) mit Planet. Er steht dann auf der **Karte** unter Nyx I und unter **Fracht** wie jede Station, mit dem Zusatz „aus dem Game.log“. Eine Meldung sagt, welcher Ort neu ist. Ein Planet ohne bekannte Orte erklärt jetzt, wie seine Basen dazukommen. Dazu Handels-Planer 1.88.0.

## [0.49.2] – 2026-12-20

### Geändert
- In der Kachel „Kontobewegungen“ heißt die Summe jetzt **„Gewinn der Spielsitzung (seit 11:23)“** statt „Gewinn dieser Sitzung“. So ist klar, dass sie die ganze Spielsitzung meint und nicht die Messung.

## [0.49.1] – 2026-12-20

### Hinzugefügt
- **Messung verwerfen in der Übersicht.** Nach dem Beenden steht in der Kachel „Kontobewegungen“ hinter dem Ergebnis **„Verwerfen“**. Es löscht die beendete Messung, wie „Messung verwerfen“ unter Pilot → Sitzungen.

### Behoben
- Der Knopf „▶ Messung ab jetzt“ brach in breiten Kacheln in zwei Zeilen um. Er übernahm versehentlich den Stil der Merkliste.

## [0.49.0] – 2026-12-20

### Hinzugefügt
- **Messung in der Übersicht.** In der Kachel „Kontobewegungen“ steht rechts neben Buchungen und Fahrten ein Knopf **„▶ Messung ab jetzt“** bzw. **„■ Messung beenden“**; in einer schmalen Kachel heißt er kurz „Start“ und „Ende“. Es ist dieselbe Messung wie unter Pilot → Sitzungen (ab Handels-Planer 1.87.2 zeigt die Sitzungen-Ansicht eine hier gestartete Messung sofort).
- Unter dem Knopf steht, seit wann die Messung läuft und wie sich der Kontostand seitdem geändert hat, live mit dem Rekorder. Nach dem Beenden steht das Ergebnis da, mit Link zu den Einzelheiten unter Pilot.
- Der Knopf erscheint, sobald eine Kontostand-Aufzeichnung verbunden ist.

## [0.48.0] – 2026-12-20

### Hinzugefügt
- **Blueprint Tracker in der Werkstatt.** Neben „Baupläne“ und „Wikelo“ gibt es den Unterreiter **„Blueprint Tracker“** (Bauplan-Planer 1.20.0). Er zeigt, welche Mission welchen Bauplan geben kann. Baupläne und Missionen merkst du dir auf einer Merkliste und hakst sie von Hand oder aus dem Game.log ab.
- **Übersicht:** Sind Missionen gemerkt, zeigt das Feld Werkstatt die Zeile „🎯 Blueprint Tracker“, mit gemerkten Missionen, erworbenen Wunsch-Bauplänen und einem Sprung in den Tracker.
- **Sicherung:** Die Merkliste des Trackers ist jetzt mit drin, als eigener Abschnitt „Blueprint Tracker (Merkliste)“.

## [0.47.1] – 2026-12-19

### Behoben
- **Ruf: Screenshot-Abgleich bei leicht verschobenem mobiGlas.** Gefüllte Balken wurden manchmal als leer gelesen (Adagio, Eckhart Security, Northrock), und Screenshots mit höher sitzenden Kacheln (Red Wind) wurden abgelehnt. Beides wird jetzt erkannt (Handels-Planer 1.87.1).

## [0.47.0] – 2026-12-19

### Hinzugefügt
- **Ruf: die Gilden von Star Citizen 5.0.** Mercenary Guild, Interstellar Transport Guild, United Resource Workers und Academy of Science haben eine Karte mit ihrer Leiter „Standing“ (sechs Ränge bis Head Contractor); ihre Aufträge zählen, der Screenshot-Abgleich erkennt sie (Handels-Planer 1.87.0).

## [0.46.1] – 2026-12-19

### Behoben
- **Ruf: Screenshot der falschen Leiter.** „Screenshot auswerten …“ im Abgleich einer Leiter prüft jetzt die Überschrift über den Kacheln. Ein Bild der anderen Leiter (etwa Foxwells „Security“ im Formular für „Standing“) wird nicht mehr eingetragen; bisher ergab es einen viel zu niedrigen Rang (Handels-Planer 1.86.1).

## [0.46.0] – 2026-12-19

### Hinzugefügt
- **Ruf: Security-Leiter bei Foxwell Enforcement.** Die Foxwell-Karte zeigt unter „Standing“ die zweite Leiter „Security“, wie im mobiGlas. Kein Auftrag zahlt laut Spieldaten darauf ein; ihren Stand bringt ein Abgleich, von Hand oder per Screenshot (Handels-Planer 1.86.0).

## [0.45.1] – 2026-12-19

### Geändert
- **Karte: Spieldaten von Star Citizen 5.0.** Die Karte ist aus Patch 5.0.0 neu gebaut. Planeten und Monde sind gegenüber 4.10.3 unverändert, auf der Karte ändert sich also nichts. Die Warnung beim Bau, die Karte passe nicht zum Spielstand der Handelsdaten, entfällt.

## [0.45.0] – 2026-12-19

### Geändert

- **Star Citizen 5.0: Telemetrie mit Passphrase.** Die Übersicht sagt jetzt, warum keine Live-Daten kommen: „Passphrase fehlt oder falsch“ oder „Telemetrie im Spiel aus“, statt nur „Spiel getrennt“. Die Einrichtung des Rekorders nennt den neuen Schritt im Spiel (Options → Comms, FOIP, VR & Head Tracking → Game Telemetry). Dazu gehört Kontostand-Rekorder 3.0.0 (Handels-Planer 1.84.0); ältere Rekorder bekommen in 5.0 keine Daten mehr, die Übersicht weist auf das Pflicht-Update hin.

## [0.44.1] – 2026-12-18

### Hinzugefügt

- **Komponenten: Drake Corsair und Aegis Avenger Titan, dazu Avenger Stalker, Warlock und Titan Renegade**, damit 47 Schiffe. Draufsicht nach eigenen Top-Screenshots, Einbauorte aus den Spieldaten (Schiffskauf-Planer 1.35.0).

## [0.44.0] – 2026-12-16

### Hinzugefügt

- **Gecraftete Schiffsteile verwalten.** Unter Fracht → Inventar trägst du mit „🛠 Gecraftet“ die grünen Werte aus dem Spiel ein; das Cockpit rechnet daraus die Materialqualität (Handels-Planer 1.82.0).
- **Stücke den Schiffen zuweisen.** Unter Flotte → Komponenten stehen deine gecrafteten Teile oben in der Auswahl. Ein Klick setzt das Stück ein, und vor einem Umzug aus einem anderen Schiff fragt der Planer nach (Schiffskauf-Planer 1.34.0). Das Inventar zeigt, wo es steckt.

### Geändert

- **Inventar-Filter nach Art und Unterart,** mit denselben Arten wie in der Auswahl, was aus dem Log übernommen wird. Mehrere gelten zugleich (Handels-Planer 1.83.0).
- **Karte und Guides** zählen gecraftete Teile, die eingebaut sind oder die du dabeihast, nicht mehr als Gegenstand am Ort.

## [0.43.1] – 2026-12-16

### Behoben

- **Komponenten: Qualität rechnet jetzt wie das Spiel.** Heben zwei Materialplätze denselben Wert, zählen ihre Änderungen zusammen, statt sich zu multiplizieren. Die Werte lagen bei hoher Qualität etwas zu hoch (Schiffskauf-Planer 1.33.1).

## [0.43.0] – 2026-12-16

### Hinzugefügt

- **Komponenten: Rechnen mit Qualität.** In der Auswahl eines Steckplatzes stellst du ein, mit welcher Qualität ein Teil gecraftet ist. Werte, Summen und Link rechnen mit, und unter jedem Teil lassen sich alle Qualitätsstufen aufklappen (Schiffskauf-Planer 1.33.0).
- **„Selbst craften“** unter der Einkaufsliste nennt die geplanten Teile mit Qualität und Material. Die Übersicht zählt sie getrennt von den Teilen, die zu kaufen sind.

## [0.42.0] – 2026-12-16

### Hinzugefügt

- **Hinweis auf eine neue Fassung des Rekorders.** Ist dein Kontostand-Rekorder veraltet, steht das jetzt oben auf der Übersicht: was neu ist, Download und die drei Schritte. „Später“ blendet den Hinweis bis zur nächsten Fassung aus.
- **Fassung des Rekorders** unter „📡 Datenquellen“, ab Rekorder 2.0.0.

## [0.41.2] – 2026-12-16

### Geändert

- **Rekorder einrichten: Hinweis zu Python.** Das Feld „Datenquellen“ sagt jetzt, dass nur der Rekorder Python braucht und nicht das Cockpit, und verlinkt den Download.

## [0.41.1] – 2026-12-15

### Behoben

- **Pilot: Links auf einen Unterreiter.** `#/pilot/sessions` öffnet jetzt „Sitzungen“ und `#/pilot/gamelog` den Reiter „Game.log“. Bisher landeten beide bei „Ruf“.

## [0.41.0] – 2026-12-15

### Hinzugefügt

- **„Was ist neu?“ auf Englisch.** Im englischen Cockpit erscheint das Changelog jetzt auf Englisch, alle Versionen zurück bis 0.1.0. Der Link unten führt zur englischen Datei auf GitHub. Die eingebauten Werkzeuge (Handels-, Schiffskauf-, Bauplan-, Wikelo-Planer, Screenshot-Auswerter) führen ihres weiter auf Deutsch.

## [0.40.0] – 2026-12-15

### Hinzugefügt

- **Streamer-Modus.** Der Knopf **🎥 Streamer-Modus** in der Seitenleiste verbirgt Server-Adresse, Shard, Spielernamen und Kennungen: auf der Übersicht, unter **Pilot → Sitzungen** und im **Game.log**. Region, Ort und Schiff bleiben sichtbar. Die Wahl bleibt gemerkt.

## [0.39.0] – 2026-12-15

### Hinzugefügt

- **Kontostand-Rekorder auf Englisch.** Im englischen Cockpit lädst du unter **📡 Datenquellen** und **Pilot → Sitzungen** jetzt ein englisches Paket, mit englischen Startdateien, Meldungen und Anleitung. Es schreibt in dieselben Dateien wie das deutsche. Wer schon aufzeichnet, muss nichts umstellen.

## [0.38.4] – 2026-12-15

### Geändert

- **Start in der Sprache des Browsers.** Beim ersten Besuch zeigt das Cockpit Deutsch, wenn der Browser auf Deutsch steht, sonst Englisch. Deine Wahl mit DE/EN bleibt gemerkt.
- **Guides in der Sprache des Cockpits.** Im englischen Cockpit öffnet ein Guide auf Englisch, im deutschen auf Deutsch. Bisher kam immer zuerst die deutsche Fassung.
- **Englische Ansicht ohne deutsche Reste:** Gilde, Quellenzeile und Auftragstitel unter **Pilot → Ruf** sind jetzt englisch. Mehrere Hinweise an Knöpfen stehen zweisprachig da.
- **Quellen auf Englisch:** Die Quellenliste gibt es jetzt vollständig auch auf Englisch; der Link „Sources“ führt direkt dorthin.

### Behoben

- **Übersicht, Kachel „Schiff“:** „zuletzt genutzt“ brach in schmalen Spalten Buchstabe für Buchstabe um.
- **Guides:** In der Titelzeile stand der Name zweimal, deutsch und englisch.
- **Pilot → Ruf:** Die Gilden zählen nur noch Organisationen als abgeglichen, bei denen du wirklich abgeglichen hast, nicht schon aufgeklappte. Alte und übersetzte Auftragstitel stehen nicht mehr doppelt in „Aufträge nach Rang“.
- **Flotte → Komponenten:** Der Reclaimer zeigt die Energie seines fest verbauten Kraftwerks statt 0.

## [0.38.3] – 2026-12-15

### Geändert

- **Missionstexte auf Englisch eingebaut.** Unter **Pilot → Ruf** stehen die Missionstexte im englischen Original bereit, ohne Sprachdatei. Der Hinweis in den Datenquellen sagt das jetzt so.

## [0.38.2] – 2026-12-15

### Geändert

- **Externe Tools: VerseGuide.** Die Kachel öffnet jetzt die normale Seite verseguide.com statt der PTU-Fassung.

## [0.38.1] – 2026-12-15

### Behoben

- **Nomad auf der Übersicht.** Die Nomad und die Nomad Teach's Special zeigen jetzt ihre Draufsicht statt der Rakete.

## [0.38.0] – 2026-12-15

### Hinzugefügt

- **Häufige Fragen.** Neun Antworten zu Schiffen und Bildern, Inventar, Shard-Namen, Ruf, mehreren PCs und Internet, deutsch und englisch. Die Übersicht zeigt die Fragen in einem eigenen Feld und oben als Knopf; ein Klick öffnet die Antwort in der Anleitung. Das geht auch offline.

### Behoben

- **Anleitung auf dem Handy.** Bei langen Abschnitten war die Reiterzeile zusammengedrückt, jetzt behält sie ihre Höhe.

## [0.37.0] – 2026-12-15

### Hinzugefügt

- **Eigene Bilder.** Ein Klick auf ein Schiffsbild in der Übersicht oder der Flotte ordnet ein eigenes Bild zu: wählen, hineinziehen oder mit Strg+V einfügen. Das geht auch für die Kacheln der externen Tools (Knopf 🖼).
- **Bilderordner.** Das Cockpit legt die Bilder als Dateien in einem Ordner deiner Wahl ab und lädt sie daraus auch in der Offline-Kopie oder einem anderen Browser. Der Ordner lässt sich jederzeit wechseln (Chrome und Edge). In der Flotte braucht es den Schiffskauf-Planer 1.29.0.

## [0.36.0] – 2026-12-15

### Hinzugefügt

- **Übersicht: „Externe Tools“.** Drei Kacheln führen zu Seiten anderer Anbieter: Aaron-Halo-Rechner (scminer.rocks), Erkul und VerseGuide (PTU-Fassung). Sie öffnen in einem neuen Tab. Die Bilder stecken in der Seite; erst beim Klick geht eine Verbindung zu den Anbietern auf.

## [0.35.0] – 2026-12-15

### Hinzugefügt

- **Übersicht: „Projekt auf GitHub“.** Ein Knopf oben rechts neben „❓ So geht’s“ öffnet das Projekt mit Quelltext und Versionen auf GitHub.

## [0.34.0] – 2026-12-15

### Hinzugefügt

- **Pilot: Reiter „Game.log“.** Zeigt den Inhalt der Spiel-Logs (aktuelles Log und Sicherungen): suchen, nach Fehlern und Kategorie filtern, eine Zeile im Zusammenhang ansehen, live mitlesen (Handels-Planer 1.70.0). Die Logs bleiben auf deinem Rechner.
- **Flotte → Komponenten: Teile aus deinem Inventar.** Auswahl, Karten und Einkaufsliste zeigen, was du schon besitzt und wo es liegt; die Einkaufsliste und die Merker zählen nur noch, was fehlt. Dazu die **Lackierung** als eigener Steckplatz (Schiffskauf-Planer 1.25.0).

## [0.33.17] – 2026-12-10

### Behoben

- Pilot → Sitzungen: Käufe und Verkäufe in der Messung tragen jetzt auch für Taranite, Ranta Dung, Quantum Fuel, Organics und sieben weitere Waren den englischen Namen des Spiels statt eines eigenen deutschen (Handels-Planer 1.65.1).

## [0.33.16] – 2026-12-10

### Geändert

- Eigennamen immer im englischen Original (Handels-Planer 1.65.0, Bauplan-Planer 1.14.1): Pilot → Ruf zeigt Ränge und Rangleitern englisch (z. B. „Jr. Contractor“, „Standing“), Fracht → Inventar die Gegenstände mit englischem Namen (Suche findet weiter auch den deutschen), Werkstatt → Baupläne den Mindestrang englisch.

## [0.33.15] – 2026-12-10

### Hinzugefügt

- Fracht → Inventar (Handels-Planer 1.64.0): **suchen, sortieren, filtern** – Spaltenköpfe sortieren nach Gegenstand/Ort, Qualität, Stück (gemerkt), Filter „Qualität ab …“, und die Ansicht eines einzelnen Lagers hat jetzt Suche, Gruppen- und Qualitätsfilter.

## [0.33.14] – 2026-12-10

### Hinzugefügt

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.24.0): Leiste **Blades** unter der Draufsicht mit dem Flight Blade jedes Schiffs; bei sieben Schiffen PHB und TSB zur Wahl. Oben die technischen Daten des Schiffs (Maße, Masse, Fracht, Türen, Tempo, Beschleunigung, Drehraten; Tempo und Drehraten folgen dem Blade), die Beschreibung als Hovertext über dem Namen.

## [0.33.12] – 2026-12-10

### Hinzugefügt

- Werkstatt → Wikelo (Wikelo-Planer 1.11.0): Knopf **⇄ Mit Lager abgleichen** übernimmt die Lagermengen aus Fracht → Inventar in den Wikelo-Bestand, mit Rückgängig; der Schalter „Inventar einbeziehen“ entfällt, damit nichts doppelt zählt.

## [0.33.11] – 2026-12-09

### Hinzugefügt

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.23.0): **Anvil Asgard** im Komponenten-Reiter, damit 37 Schiffe. Draufsicht nach eigenem Top-Screenshot, Einbauorte aus den Spieldaten.

## [0.33.10] – 2026-12-09

### Hinzugefügt

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.22.0): **MISC Starfarer** und **Starfarer Gemini** im Komponenten-Reiter, damit 36 Schiffe. Draufsicht nach eigenem Top-Screenshot, alle Einbauorte aus den Spieldaten; die Gemini mit festem Raketenwerfer an der Nase.

## [0.33.9] – 2026-12-09

### Hinzugefügt

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.21.0): **Anvil F7C-M Super Hornet Mk II** und **Vanduul Scythe** im Komponenten-Reiter, damit 34 Schiffe. Draufsicht nach eigenem Top-Screenshot, alle Einbauorte aus den Spieldaten; bei der Scythe sind Waffen und Raketenträger fest verbaut.

## [0.33.8] – 2026-12-09

### Hinzugefügt

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.20.0): **neun Varianten schon erfasster Schiffe** im Komponenten-Reiter, damit 32 Schiffe: F7C-R und F7C-S Hornet Mk II, F8C Lightning Executive Edition, C8 Pisces, Freelancer MIS und DUR, Vanguard Hoplite, Harbinger und Sentinel. Sie nutzen Draufsicht und Bild ihres Grundschiffs; die Lage ihrer eigenen Steckplätze kommt aus den Spieldaten.

## [0.33.7] – 2026-12-09

### Geändert

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.19.1): Bei der **MISC Freelancer** kommen die Einbauorte der Waffen (Seitenkanonen, Heckturm, vier Flügelracks) jetzt aus den Spieldaten statt aus einer Markierung von Hand.

## [0.33.6] – 2026-12-09

### Geändert

- Handbuch (DE/EN) nachgezogen: neuer Abschnitt **„Inventar und Abgleich mit dem Game.log“** (Abgleich einschalten, was überwacht wird, Nullpunkt, „alles löschen“ mit Rückgängig) und unter „Flotte und Komponenten“ das **Sortieren** der Auswahl.

## [0.33.5] – 2026-12-09

### Neu

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.19.0): **vier neue Schiffe** mit eigener Draufsicht, eigenem Bild und markierten Einbauorten: Consolidated Outland Nomad, Crusader Mercury Star Runner, MISC Freelancer und MISC Prospector (mit Bergbaulaser und Modulplatz). Damit 23 Schiffe.

## [0.33.4] – 2026-12-08

### Neu

- Flotte → Meine Schiffe (Schiffskauf-Planer 1.18.0): Die Auswahl eines Steckplatzes lässt sich **sortieren** nach jedem Wert der passenden Teile (Vorgabe Hauptwert), nach Güte, Klasse, Preis oder Name; ein Knopf kehrt die Reihenfolge um. Die Wahl gilt je Komponententyp und bleibt gespeichert.

## [0.33.3] – 2026-12-07

### Neu

- Fracht → Inventar (Handels-Planer 1.63.0): **Nullpunkt für den Log-Abgleich.** Im Feld „Aus dem Log erkannt“ setzt „⏱ Nullpunkt setzen …“ einen Zeitpunkt (Vorgabe jetzt); ältere Ereignisse werden nicht mehr angeboten, ohne sie einzeln zu verwerfen. „Nullpunkt zurücknehmen“ holt sie wieder. Beim Einschalten gibt es „Ab jetzt einschalten (Älteres überspringen)“.

## [0.33.2] – 2026-12-07

### Neu

- Fracht → Logbuch und Inventar (Handels-Planer 1.62.0): Knopf **„🗑 Fracht: alles löschen …“** bzw. **„🗑 Inventar: alles löschen …“** in der Leiste. Ein Dialog fragt vorher nach und nennt, was wegfällt und was bleibt; Rückgängig geht, solange die Seite offen bleibt.

## [0.33.1] – 2026-12-07

### Neu

- Fracht → Logbuch → Inventar (Handels-Planer 1.61.0): Im Feld „Aus dem Log erkannt“ wählst du, was aus dem Game.log überwacht wird: **Alles**, **Nur Wichtiges** (wie der bisherige Schalter) oder eine eigene Auswahl nach 19 Arten und ihren Unterarten, dazu „Wikelo-Gegenstände immer überwachen“. Nicht Überwachtes wird ausgeblendet, aber nicht als erledigt markiert; bei gemischten Ereignissen kommt nur der überwachte Teil ins Inventar.

### Behoben

- Das Feld „Aus dem Log erkannt“ des Inventars war im Inventar-Modus ausgeblendet (CSS-Regel des Handels-Planers, berichtigt in 1.61.0).

## [0.33.0] – 2026-12-07

### Geändert
- **Karte aus den Spieldaten statt aus dem Wiki.** Reihenfolge der Planeten und Monde je Planet kommen jetzt aus `karte_spiel.json`. Die Datei entsteht je Patch aus den Spieldaten (StarMapObject in `Game2.dcb`) mit dem neuen Skript `werkzeuge/spieldaten/karte_bauen.py`. Der Bau fragt das Star Citizen Wiki dafür nicht mehr ab.
- Dass Pyro IV auf der Sternenkarte ein Mond von Pyro V ist, folgt jetzt aus den Spieldaten statt aus einer Handregel. Die Winkel auf der Sternenkarte bleiben nach Screenshots.
- Passt `karte_spiel.json` nicht zum Patch der Handelsdaten, nutzt der Bau sie trotzdem und warnt.

### Behoben
- microTech zeigt jetzt alle drei Monde: Euterpe fehlte, weil das Wiki ihre Bezeichnung klein schreibt.

## [0.32.2] – 2026-12-06

### Geändert
- Fan-Hinweis jetzt im Wortlaut, den CIG für Fan-Werke vorgibt (Fankit Agreement, Ziff. 2.7: „This site is not endorsed by or affiliated with …“), statt des eigenen Satzes; nennt die Rechteinhaber Cloud Imperium Rights LLC und Ltd.

## [0.32.1] – 2026-12-06

### Geändert

- Quellenangaben nachgezogen: neue Datei `QUELLEN.md` mit allen Drittquellen (star-head, UEX, Star Citizen Wiki API, seeknd, sc-market.space, Spieldaten, Community-Übersetzung, SC-Deutsch-Launcher, Wiki-Bilder, Google Fonts, tesseract.js, qrcode-generator). Bisher nannte das Cockpit UEX und das Wiki nicht.
- Seitenleiste: Hinweis „Inoffizielle Fan-Seite … Bilder und Spielinhalte © CIG“ (Wortlaut nach den RSI-Nutzungsbedingungen) mit Link zu den Quellen; Handbuch mit Abschnitt „Quellen“.

## [0.32.0] – 2026-12-06

### Neu

- Werkstatt → Baupläne (Bauplan-Planer 1.13.0): Die Herkunft eines Bauplans kommt aus den Spieldaten – Organisation, System, Mindest-Rang, Auftragstitel und „1 von n im Pool“ statt „100 %“. Mit dem Ruf aus „Pilot“ steht an jeder Gruppe „✓ freigeschaltet“ oder „noch ≈ n XP“.

## [0.31.8] – 2026-12-06

### Neu

- Pilot → Ruf (Handels-Planer 1.59.0): Die aufgeklappte Karte einer abgeglichenen Organisation nennt den schnellsten Weg zum nächsten Rang: bis zu drei freigeschaltete Aufträge mit dem meisten Ruf und die ungefähre Zahl nötiger Abschlüsse („≈ 5×“), mit „schon n× geflogen“, ⚠ bei Abzügen an Rivalen und ✱ bei Aufträgen ohne Mindeststufe in den Spieldaten. Wie lange ein Auftrag dauert, weiß das Werkzeug nicht.

## [0.31.7] – 2026-12-05

### Geändert

- Pilot → Ruf (Handels-Planer 1.58.0): Die zweite Rangleiter einer Organisation hat jetzt einen eigenen Balken und einen eigenen Abgleich. Laut Roberts Spielprobe vom 05.12.2026 zeigt das mobiGlas sie auf der Ruf-Seite weiter unten unter „Ansehen“; der Hinweis aus 0.31.6 „im mobiGlas nicht abgleichbar“ war falsch. Der Abgleich mit vielen Screenshots erkennt die Leiter an der Überschrift über den Kacheln. Die Leiternamen sind die aus dem Spiel. Bei Northrock ist die obere Leiter jetzt Kopfgeldjagd; bisherige Northrock-Abgleiche ziehen zu „Ansehen“ um.

## [0.31.6] – 2026-12-05

### Geändert

- Pilot → Ruf (Handels-Planer 1.57.0): Ruf zählt je Rangleiter getrennt. Der Balken enthält nur die eigene Leiter der Organisation; Ruf auf einer anderen Leiter (z. B. Covalex-Lieferungen auf der Auftragnehmer-Leiter) steht als eigene Zeile und ist im mobiGlas nicht abgleichbar. „Missionen nach Rufstufe“ nennt die Leiter, auf der eine Mindeststufe gilt (Ling: Transport). Aufträge, die beim Abschluss Ruf beim Rivalen kosten (CFP ↔ Headhunters), tragen eine Warnung; der Verfall bei der CDF wird angezeigt, nicht eingerechnet. Nicht im Spiel geprüft.

## [0.31.5] – 2026-12-05

### Geändert

- Pilot → Ruf: Mit Handels-Planer 1.56.0 kommen Missionen und Ruf-Beträge aus den Spieldaten (Data.p4k) statt aus den Anmerkungen der Community-Übersetzung. Abgeschlossene Missionen werden über die Auftrags-ID im Log exakt zugeordnet. „Missionen nach Rufstufe“ kennt 771 statt 510 Titel; Ling Family Hauling zeigt 8 Titel statt 1. Gespeicherte Missionstexte: die Sprachdatei einmal neu wählen.
- Der Bereich Pilot wird dadurch rund 400 KB größer.

## [0.31.4] – 2026-12-05

### Behoben

- Pilot → Ruf: Missionstexte blieben auch mit 0.31.3 aus. Die eigentliche Ursache: Chrome gibt `.ini`-Dateien aus einem verbundenen Ordner nicht heraus. Mit Handels-Planer 1.55.5 wählt man die Sprachdatei dort einmal über „📄 Sprachdatei wählen …“, die Missionstexte bleiben im Browser gespeichert.

### Geändert

- Datenquellen: Die Zeile „Star-Citizen-Ordner“ sagt jetzt, wenn Chrome die Sprachdatei sperrt, und nennt danach die gespeicherten Missionstexte (Anzahl, Stand der Datei).

## [0.31.3] – 2026-12-05

### Behoben

- Pilot → Ruf: Missionstexte meldeten „Sprachdatei fehlt“, obwohl der Star-Citizen-Ordner verbunden war und die Datei darin lag. Die Seite suchte sie nur einmal; ändert sich die Datei während der Sitzung, fand sie sie nicht mehr. Behoben im Handels-Planer 1.55.4, den das Cockpit beim Bau übernimmt.

### Geändert

- Datenquellen: Die Zeile „Star-Citizen-Ordner“ nennt jetzt auch die Sprachdatei (zum Beispiel „Sprachdatei german_(germany)“) oder sagt, dass keine da ist. „3 von 3 verbunden“ zählt weiter die drei Quellen; die Sprachdatei ist keine eigene Quelle, sondern liegt im Ordner und gibt es nur mit installierter Übersetzung.

## [0.31.2] – 2026-12-03

### Behoben

- Guides: Die Kachel „SC Cockpit · Flyer“ öffnet in der englischen Ansicht jetzt das englische PDF.

## [0.31.1] – 2026-12-03

### Behoben
- **„Zu den Sitzungen →“ blieb auf Deutsch.** Der Link im Feld „Letzte Sitzung“ der Übersicht wurde einmal beim Laden gebaut, bevor die Sprache feststand. Er wird jetzt beim Zeichnen gebaut und folgt der Sprache.
- **Fehlermeldung nach dem Verlassen der Flotte.** Verließ man die Flotte, rechnete der Komponenten-Planer noch einmal die Linien zu den Einbauorten und fand sein Bild nicht mehr („Cannot read properties of null“). Ein Sprachwechsel danach brach mit einem zweiten Fehler ab. Der Planer sucht seine Teile jetzt in seinem eigenen Bereich und findet sie auch, solange ein anderer Bereich offen ist.

## [0.31.0] – 2026-12-02

### Hinzugefügt
- **Orte in Routen & Waren führen ins Logbuch** (Handels-Planer 1.54.0): Kauf- und Verkaufsorte in Routen, Warenliste, Detailzeilen und den Ortslisten sind Links, wenn das Fracht-Logbuch den Ort kennt. Ein Klick öffnet ihn unter Fracht → Logbuch. Der Bau gibt dem eingebetteten Werkzeug dafür die Ortsliste des Logbuchs mit (`lbplaces`). Neu ist `Cockpit.open(art, wert)`: Derselbe Sprung wie bei den Ortslinks, aus Code heraus, auch wenn man schon im Zielbereich ist.

## [0.30.1] – 2026-12-02

### Geändert (UX-Audit #5–#7)
- **Unterreiter einzeilig:** Am Handy brach „Routen & Waren“ auf drei Zeilen um, und alle Reiter wurden 86 px hoch. Jetzt bleiben die Reiter einzeilig, und die Leiste scrollt seitlich, wenn der Platz nicht reicht.
- **Größere Ziele:** Ortslinks in den Listen (Karte, Übersicht) erreichen auch mit Maus 24 px Höhe (WCAG 2.2 AA, 2.5.8), vorher 17 px. Kontrollkästchen sind 20 px groß, im Cockpit und in den eingebetteten Werkzeugen, vorher 16–18 px. Die Plus- und Minus-Knöpfe im Wikelo-Planer haben 28 px, vorher 22 px.
- **Anleitung übersichtlicher:** Die Abschnitte „Gemeinsame Daten“, „Sicherung“ und „Offline nutzen“ sind zu „Daten, Sicherung und offline“ zusammengefasst, das sind 10 statt 12 Reiter. Am Handy stehen die Reiter in einer seitlich scrollbaren Zeile statt in sechs umbrochenen Zeilen.

## [0.30.0] – 2026-12-02

### Geändert
- **Einheitlicher Kopf in allen Bereichen (UX-Audit #2/#3).** Übersicht, Karte, Flotte, Fracht, Werkstatt, Guides und Pilot zeigen denselben Kopf: Titel, ein Satz zum Zweck (vorher 0 bis 60 Wörter) und rechts den Knopf **❓ So geht’s**. Er öffnet die Anleitung direkt beim Abschnitt dieses Bereichs. Die Bedienhinweise, die bisher im Einleitungstext standen, stehen in der Anleitung.
- **Anleitungen der eingebetteten Werkzeuge eindeutig benannt (UX-Audit #1).** In Routen & Waren, Auswerter, Schiffskauf, Baupläne und Wikelo hießen die Knöpfe des Werkzeugs genauso wie die des Cockpits („📖 Anleitung + How-To“, „🆕 Was ist neu?“), öffneten aber andere Texte. Jetzt sagen sie, wessen Text sie öffnen, etwa „📖 Anleitung „Routen & Waren““ und „🆕 Neu in „Routen & Waren““. In der Werkstatt heißen sie „Baupläne“ und „Wikelo“.

## [0.29.0] – 2026-12-02

### Hinzugefügt
- **Lagerwert im Inventar** (Handels-Planer 1.53.0, Stufe G5): Der Bau legt die Shop-Preise der Gegenstände (UEX über die Star-Citizen-Wiki-API) mit in `bereiche/katalog.js`. Erreicht er die API nicht, nimmt er den zuletzt gespeicherten Stand des Handels-Planers. Das Inventar unter Fracht zeigt in der Gesamtliste und je Ort „≈ … aUEC“, mit Hinweis auf Einträge ohne Preis.

## [0.28.2] – 2026-12-02

### Behoben
- **Werkstatt ohne Inventar beim ersten Start:** Bauplan- und Wikelo-Planer lesen den Bestand, den das Inventar veröffentlicht (Handels-Planer 1.51.0). Das geschah bisher erst, wenn man den Bereich Fracht einmal geöffnet hatte. Jetzt prüft das Cockpit 2,5 s nach dem Start, ob dieser Bestand fehlt oder älter ist als das Logbuch. Dann startet es den Bereich Fracht einmal unsichtbar, und das Inventar veröffentlicht ihn. Ist alles aktuell oder das Inventar leer, passiert nichts.

## [0.28.1] – 2026-12-01

### Behoben
- **Vitalwerte:** Unter „Schwerkraft“ stand der Puls (etwa „60,89 g“), und der Puls fehlte. Die Felder der Telemetrie stammen aus dem Probelauf vom 29.11. und waren dort um eine Stelle versetzt. Mit Roberts Spiel abgeglichen (mobiGlas: 60 bpm, 1,00 G): Puls ist Feld 6.1.7, Schwerkraft Feld 6.1.8. Was Feld 6.1.6 bedeutet, ist offen; das Spiel lässt es weg, solange der Wert 0 ist.

## [0.28.0] – 2026-12-01

### Geändert
- **Fracht → Inventar** (bisher „Gegenstände“), mit dem Katalog aus dem Spiel (Handels-Planer 1.48.0): Vorschläge aus 7.839 Gegenständen, Qualitätsband bei Ressourcen, Gruppenfilter. Der Bau legt den Katalog als eigene Datei `bereiche/katalog.js` ab (rund 700 KB, mit Versionsstempel). Das Inventar lädt sie erst beim ersten Öffnen, auch in der Offline-Kopie. `Cockpit.asset()` gibt dafür die Adresse mit Versionsstempel.

## [0.27.0] – 2026-12-01

### Hinzugefügt
- **Kontostand-Rekorder direkt in der Übersicht.** Das Feld **📡 Datenquellen** führt jetzt in drei nummerierten Schritten durch alles, was es braucht:
  - **① Kontostand-Rekorder (Windows):** Download-Knopf für das ZIP, die vier Einrichtungsschritte (entpacken, `Telemetrie_einrichten.bat`, Launcher über das Infobereich-Symbol neu starten, `Kontostand_aufzeichnen.bat` mit Autostart-Frage), Kurz- und ausführliche Anleitung und der Hinweis für Installationen unter C:\Programme.
  - **② Star-Citizen-Ordner verbinden.**
  - **③ Als App installieren (optional).**
  - Solange keine Rekorder-Daten ankommen, steht in der Leiste **⬇ Rekorder einrichten …** und springt zu Schritt ①. Liefert der Rekorder Daten, schrumpft der Schritt auf eine Zeile mit Link für eine neue Fassung.
  - Bisher gab es den Download nur unter Pilot → Sitzungen. Dort bleibt er auch.

## [0.26.0] – 2026-12-01

### Hinzugefügt
- **📲 Als App installieren, direkt in der Übersicht.** In der Leiste neben „📡 Datenquellen“ steht „📲 Als App installieren …“. Der Knopf klappt im Datenquellen-Feld einen eigenen Abschnitt auf:
  - **Warum:** Die Erlaubnis für den Ordner bleibt, das Cockpit liest nach jedem Start sofort, es öffnet im eigenen Fenster mit eigenem Symbol.
  - **Wie:** Bietet der Browser seinen Installationsdialog an, genügt „📲 Jetzt installieren“. Sonst stehen nummerierte Schritte für Chrome (Symbol in der Adressleiste bzw. ⋮ → Streamen, speichern und teilen → Seite als App installieren) oder Edge (… → Apps → Diese Website als App installieren) da, und danach einmal „Alles erlauben“. Dazu kommt, wie man die App wieder entfernt.
  - Läuft das Cockpit schon als App, steht dort „✓ als App“. In der Offline-Kopie steht der Hinweis auf die Online-Fassung.
- **Minimaler Service Worker** (`sw.js`, nur online): Er reicht jede Anfrage an das Netz durch und speichert nichts zwischen. Chrome gibt seinen Installationsdialog nur mit einem Fetch-Handler an die Seite weiter.

## [0.25.0] – 2026-12-01

### Hinzugefügt
- **📡 Datenquellen in der Übersicht.** Statt „Live-Daten verbinden“ verwaltet ein Klappfeld in der Leiste alle Verbindungen zum Spiel: Star-Citizen-Ordner (Logs), Kontostand und Live-Zustand, je mit Zustand (✓, 🔓 Erlaubnis nötig, ⚠ nicht gefunden), Zeit des letzten Lesens und Knöpfen zum Wählen, Wechseln und Zurückschalten. Es klappt von selbst auf, solange etwas zu tun ist.
- **Ein Ordner für alles.** Wählst du den Ordner `StarCitizen`, findet das Cockpit Logs (`LIVE`, sonst `PTU`), `SC-Cockpit\kontostand.jsonl` und `SC-Cockpit\zustand.json` von selbst (mit Handels-Planer 1.47.0). Einzeln gewählte Dateien gehen vor.
- **Liest von selbst, auch im Hintergrund.** Mit gemerktem Ordner lädt das Cockpit beim Start den Sitzungs-Leser im Hintergrund: Logs alle 30 s, Kontostand alle 15 s, Live-Zustand alle 2,5 s, jeweils nur bei geänderter Datei. Pilot muss dafür nicht offen sein, „Neu einlesen“ braucht es nicht.
- **🔓 Alles erlauben**: Nach einem Browserstart fragt ein Klick um alle Rechte. Wählt man in Chromes Abfrage „Bei jedem Besuch zulassen“, entfällt das danach.
- **Als App installierbar** (Chrome/Edge: Menü ⋮ → „Installieren“): Manifest und eigenes Symbol. Installierte Apps behalten laut Chrome die Dateirechte von selbst.

### Geändert
- Die Übersicht zeichnet sich nur noch neu, wenn sich die Kurzfassung der Sitzung wirklich geändert hat (der Leser schreibt sie jetzt alle 15–30 s).

## [0.24.0] – 2026-12-01

### Hinzugefügt
- **Bordanzeige live (Stufe 2).** Mit „📡 Live-Daten verbinden …“ in der Leiste oben wählst du einmal die Datei `zustand.json`, die der Kontostand-Rekorder ab Handels-Planer 1.46.0 neben `kontostand.jsonl` schreibt. Das Cockpit merkt sich die Datei (Chrome/Edge) und liest sie alle 2,5 Sekunden, solange die Übersicht sichtbar ist.
  - **Leiste:** Kontostand live mit grünem Punkt, Zustand des Live-Stroms (live, Stand von wann, Spiel getrennt) und „Andere Datei …“.
  - **Schiff:** Das Schiff, in dem du gerade sitzt, aus der Telemetrie, mit Wasserstoff (Balken, rot unter 15 %), Waffen und Täuschkörpern. Ohne Live-Daten bleibt es das letzte Schiff aus dem Game.log.
  - **Vitalwerte** als eigenes Feld rechts: Gesundheit, Sauerstoff, Hunger, Durst, Körpertemperatur und Puls, dazu Haltung, Schwerkraft, Außentemperatur und Luft. Gesundheit und Sauerstoff werden unter 50 % als kritisch markiert.
  - Werte älter als 10 Sekunden werden grau mit Uhrzeit gezeigt statt still eingefroren. Eine verweigerte Erlaubnis oder eine verschwundene Datei wird mit dem Weg zur Abhilfe gemeldet.
  - Die Bedeutung der Feldnummern steht an einer Stelle (`LM`). Sie ist aus dem Probelauf vom 29.11. erschlossen, nicht belegt.

## [0.23.0] – 2026-12-01

### Geändert
- **Die Übersicht ist jetzt eine Bordanzeige** nach dem Vorbild der mobiGlas-Startseite, in eigener Optik:
  - **Oben eine Leiste** mit Kontostand, Gewinn heute, Gewinn der Sitzung und Shard.
  - **Links** stehen Zu erledigen, Kontobewegungen sowie Rechtsgebiet und Ruf. Die Kontobewegungen lassen sich zwischen **Buchungen** (letzte Kontoänderungen mit Grund) und **Fahrten** (Kauf → Verkauf je Ware mit Gewinn) umschalten, die Wahl wird gemerkt.
  - **In der Mitte** steht das zuletzt genutzte Schiff mit Draufsicht aus dem Komponenten-Planer, Standort, Fracht an Bord und Bestückung, darunter Sitzung und Fahrt mit Ort, Shard, Dauer, Ende, Verlusten und der letzten Fahrt.
  - **Rechts** stehen Fracht mit Route und der Guide zum Ort.
  - Flotte, Gegenstände, Karte und Werkstatt liegen in einer einklappbaren Zeile darunter.
  - Auf dem Handy kommen Schiff, Kontobewegungen, Zu erledigen und Sitzung zuerst.
- Die Daten der Sitzung kommen aus der Kurzfassung, die der Reiter **Pilot → Sitzungen** beim Einlesen ablegt (ab Handels-Planer 1.45.0). Liest der Handels-Planer im selben Browser die Logs, erscheint die Kurzfassung auch hier.

### Behoben
- Die Übersicht las die letzte Sitzung aus einem veralteten Zwischenspeicher (`scha_sessions_cache_v2`), den der Handels-Planer nicht mehr schreibt. Das Feld blieb leer oder zeigte alte Daten. Auch „Guide zum Ort“ nimmt den Ort jetzt aus der neuen Kurzfassung.

## [0.22.0] – 2026-12-01

### Hinzugefügt
- **Fracht → Logbuch: Warennamen führen nach Routen & Waren.** Ein Klick auf den Namen einer Ware (z. B. „Beryl“) öffnet den Reiter **Routen & Waren** auf **Alle Waren**, sucht nach dieser Ware und klappt ihre Zeile mit allen Kauf- und Verkaufsorten auf (mit Handels-Planer 1.43.0).

### Behoben
- „alle Verkaufsorte ↗“ im Logbuch tat im Cockpit nichts (der Sprung suchte die Warenliste auf der eigenen Seite). Er öffnet jetzt ebenfalls **Routen & Waren**.

## [0.21.0] – 2026-11-30

### Hinzugefügt
- **Fracht → Logbuch erkennt die Ware aus dem Log nach dem Preis.** Der Bau gibt dem Bereich Fracht die Preise je Ort aus dem Handels-Planer mit. So schlägt das Logbuch bei „Aus dem Log erkannt“ die Ware vor, wenn der Preis an diesem Ort zu genau einer passt, wie im Handels-Planer 1.41.0. Gemerkte Kennnummern und die feste Tabelle `waren_kennnummern.json` kommen mit dem Handels-Planer.

## [0.20.0] – 2026-11-30

### Geändert
- **Sicherung: sichtbar, welche Datei es war.** Im Vergleich steht über der Spalte „In der Datei „SC_Cockpit_Sicherung_….json“ (Datum)“. Nach dem Übernehmen zeigt das Fenster **Sicherung** „✓ Zuletzt eingelesen: „…“ (gesichert …) am …“, bis die nächste Sicherung eingelesen wird. Einen vollständigen Pfad zeigt kein Browser an, sichtbar ist der Dateiname.
- Die eingebauten Werkzeuge zeigen nach dem Laden ebenfalls, was geladen wurde (Handels-Planer 1.40.0, Bauplan-Planer 1.10.0, Wikelo-Planer 1.8.0); das Cockpit übernimmt das mit dem nächsten Bau.

## [0.19.0] – 2026-11-30

### Hinzugefügt
- **Was steckt in diesem Bau?** Das Cockpit baut die Werkzeuge (Handels-Planer, Schiffskauf-, Bauplan-, Wikelo-Planer, Screenshot-Auswerter) bei jedem Lauf frisch ein, auch ohne neue Cockpit-Version. Damit man sieht, ob eine Korrektur schon drin ist:
  - Unter „SC Cockpit“ steht das **Baudatum**.
  - **„Was ist neu?“** nennt oben die Versionen der eingebauten Werkzeuge, z. B. „Handels-Planer 1.38.1“. Dieselbe Liste zeigt der Tooltip der Versionsnummer.
  - Die Versionen liest der Bau aus den Quellen (`version.py`) bzw. aus dem Kopf der veröffentlichten Seiten; fehlt eine, entfällt sie still.

## [0.18.0] – 2026-11-27

### Geändert
- **Karte: Lage wie auf der Sternkarte.** Planeten, Sprungtore und die Stationen in Nyx stehen jetzt in der Richtung, in der die Sternkarte im Spiel sie zeigt (von oben, nicht gedreht; abgelesen aus Screenshots, Stand 4.10.3). Die Abstände bleiben gestaucht, die Reihenfolge vom Stern stimmt.
  - **Pyro** hat fünf Planeten: **Pyro IV ist ein Mond von Pyro V** (die Sternkarte zieht für ihn keine eigene Bahn; das Wiki führt ihn als Planeten). Orte auf Pyro IV stehen bei Pyro V.
  - **Nyx** zeigt Nyx I–III und den Glaciem-Ring mit Delamar (Levski) als Gürtel. Nyx I–III sind auf der Sternkarte schon da, aber noch nicht erreichbar (Nyx I kommt mit 5.0); bis dahin bleiben sie grau. Sobald UEX dort Orte führt, erscheinen sie ohne Änderung an der Karte.
  - Die Winkel stehen als kleine, von Hand gepflegte Tabelle im Bau (`KARTE_LAGE`). Nachziehen nur, wenn ein Patch Himmelskörper oder Sprungtore ändert (neue Systeme 2027/2028).

## [0.17.0] – 2026-11-27

### Hinzugefügt
- **Bereich „Karte“** (Konzept Systemkarte, Variante A). Je System eine Schema-Karte, nicht maßstabsgetreu: Stern in der Mitte, Planeten auf Ringen in ihrer Reihenfolge, Monde als kleine Punkte, Orte ohne Planeten auf dem äußeren Ring, Sprungtore als Ausgang am Rand. An jedem Planeten steht, was dort liegt: 📦 Fracht, 🎖 Gegenstände, 🚀 Schiffe, ☑ offene Merker, 🏠 Homebase, ★ Favoriten, ⏱ zuletzt hier. Leere Planeten bleiben grau sichtbar.
  - Rechts die Ortsliste je Planet mit denselben Angaben; ein Klick auf einen Planeten öffnet seinen Eintrag, ein Ort führt ins Logbuch. Auf schmalen Schirmen bleibt nur die Liste.
  - Umschalter Stanton / Pyro / Nyx; zuerst das System der Homebase.
  - Die Lage kommt aus UEX (Planet, Mond, Orbit je Ort, ab Handels-Planer 1.31.0), die Reihenfolge der Planeten und die Monde aus dem Star Citizen Wiki. Beides holt der tägliche Bau neu; von Hand gepflegt wird nichts.
- **Übersicht:** Feld „Karte“ mit den Systemen, in denen etwas von dir liegt.

## [0.16.0] – 2026-11-27

### Hinzugefügt
- **Übersicht nach dem Lagebild-Konzept (Skizze C).**
  - **Fracht:** Lagerwert in aUEC, gerechnet wie im Logbuch (UEX-Verkaufspreis; Posten ohne Preis werden genannt), und die erste der „Top legalen Bulk-Routen“ aus „Routen & Waren“ mit Gewinn je SCU und Preisstand.
  - **Flotte:** je Schiff, wie viele getauschte Teile noch zu kaufen sind (wie die Zeilen der Einkaufsliste, ohne „Habe ich schon“).
  - **Werkstatt:** ausgewählte Baupläne und wie viele ihrer Materialien der eingetragene Bestand deckt (wie die Beschaffungstabelle des Bauplan-Planers); Wikelo-Tausche, die dein Bestand schon deckt (ohne erledigte und zurückgezogene).
  - **Guide zum Ort:** ersetzt das Guides-Feld. Es nennt die Guides zu deinen Orten (Homebase, Favoriten, Orte mit Fracht, Gegenständen oder Schiffen, letzte Sitzung) und öffnet sie im Bereich Guides. Die Zuordnung Ort → Guide ist von Hand gepflegt: Contested Zones, Onyx, Hathor OLP/PAF, QV Breaker, ASD Labs, Loot-Orte.
- Kommt eine Quelle beim Bau nicht, steht im Feld „beim Bau nicht verfügbar“.

## [0.15.0] – 2026-11-27

### Hinzugefügt
- **Favoriten und Schiffsstandorte** im Fracht-Logbuch (aus dem Handels-Planer 1.30.0): Orte als ★ Favorit merken, sie stehen nach der Homebase vorn; am Ort festhalten, welche Schiffe dort stehen.
- **Übersicht, Feld „Flotte“:** Bei jedem Schiff steht sein Standort, wenn er im Logbuch eingetragen ist; der Ortsname ist ein Sprungpunkt.

## [0.14.0] – 2026-11-27

### Hinzugefügt
- **Homebase.** Im Fracht-Logbuch lässt sich ein Ort als Homebase merken (aus dem Handels-Planer 1.29.0). Er steht dann in allen Ortslisten und Zielauswahlen an erster Stelle, markiert mit 🏠. In der Übersicht führt die Homebase das Feld „Fracht“ an, auch wenn dort gerade nichts liegt.

### Geändert
- **Fracht → Gegenstände: Ortsauswahl wie beim Logbuch.** Statt eines Auswahlfelds wählst du links ein Schiff oder rechts einen Ort; die Mitte zeigt die Gegenstände dort und das Formular. Ohne gewählten Ort zeigt sie alle Gegenstände mit Suche und Gruppierung. Der gewählte Ort bleibt beim Wechsel zwischen Logbuch und Gegenständen erhalten.

## [0.13.1] – 2026-11-27

### Behoben
- **Neue Fassungen der Bereiche kamen im Browser verspätet an.** Flotte, Fracht, Pilot, Werkstatt und die eingebetteten Werkzeuge wurden mit der Cockpit-Version als Cache-Schlüssel geladen. Ändert sich nur ein eingebautes Werkzeug (zuletzt der Schiffskauf-Planer mit „Habe ich schon“), bleibt die Cockpit-Version gleich, und der Browser durfte die alte Datei weiterverwenden. Jede Datei trägt jetzt einen Schlüssel aus ihrem Inhalt: Geänderte Dateien werden neu geholt, unveränderte bleiben im Cache.
- Weiter gilt: Die Startseite selbst hält der Browser bis zu zehn Minuten vor (Vorgabe von GitHub Pages), und ein offener Tab lädt einen Bereich nicht neu. Im Zweifel hilft Neuladen mit Strg+F5.

## [0.13.0] – 2026-11-27

### Hinzugefügt
- **Übersicht: Ort und Schiff der letzten Sitzung sind Sprungpunkte.** Der letzte Ort öffnet das Fracht-Logbuch an diesem Ort, das letzte Schiff die Flotte mit diesem Schiff.
  - Der Ort wird zum Sprungpunkt, sobald der Bereich „Pilot“ die Sitzung gelesen hat; dort wird der Name aus dem Spiel-Log einem Logbuch-Ort zugeordnet (dieselbe Zuordnung wie im Reiter „Sitzungen“).
  - Das Schiff wird zum Sprungpunkt, wenn sein Name aus dem Spiel-Log zu genau einem Modell deiner Flotte passt. Hast du mehrere Schiffe dieses Modells, öffnet sich das erste.
  - Lässt sich ein Name nicht eindeutig zuordnen, bleibt er wie bisher schlichter Text.

## [0.12.0] – 2026-11-27

### Hinzugefügt
- **Fracht: Unterreiter „Gegenstände“.** Neben dem Logbuch steht das Buch für wichtige Gegenstände (aus dem Handels-Planer 1.27.0): Medaillen, MG Scrip, Tauschware und Ressourcen mit Qualität, je Ort oder Schiff, mit Suche und Gruppierung. Adresse: `#/fracht/items`.
- **Übersicht: Feld „Gegenstände“** mit der Zahl der Gegenstände und Orte und den fünf mit den meisten Stück. Die Namen sind Sprungpunkte: Ein Klick zeigt den Gegenstand an allen Orten.
- Die Gegenstände liegen im Logbuch-Stand. Sicherungsdatei und „Aufs Handy“ nehmen sie deshalb ohne weiteres Zutun mit.

## [0.11.0] – 2026-11-27

### Hinzugefügt
- **Namen sind Sprungpunkte.** Ein Name führt jetzt zum gemeinten Ding: Ein Schiffsname öffnet die Flotte mit genau diesem Schiff, ein Ortsname das Fracht-Logbuch an diesem Ort, der Name eines Auftraggebers seinen Eintrag im Ruf. Das gilt in der Übersicht (Zu erledigen, Flotte, Fracht, Ruf) und in der Merker-Leiste. Sprungpunkte sind unterstrichen und per Tastatur erreichbar.
- **Flotte: Einkaufsliste nach Preis oder nach wenigen Orten** und **zuweisbarer Nasenturm der Hornet Mk II** (aus dem Schiffskauf-Planer 1.15.0).

### Geändert
- In „Zu erledigen“ ersetzt der Ortsname den Knopf „Im Logbuch →“; er führt an dieselbe Stelle.

### Noch nicht
- Ort und Schiff der „Letzten Sitzung“ sind noch keine Sprungpunkte: Die Namen aus dem Spiel-Log sind den Orten des Logbuchs und den Schiffen der Flotte noch nicht zugeordnet.

## [0.10.1] – 2026-11-26

### Geändert
- **Vorbereitung für die Weiterleitung der Einzelseiten.** Die Adressen von Handels-, Schiffskauf-, Bauplan- und Wikelo-Planer sowie des Screenshot-Auswerters leiten künftig ins Cockpit weiter; jede Seite selbst liegt dann unter `app.html` daneben. „Im bisherigen Tool öffnen“ zeigt deshalb auf `app.html`, und der Bau holt die Seiten von dort.
- Die Werkstatt hat Adressen je Werkzeug: `#/werkstatt/bauplan` und `#/werkstatt/wikelo`.

## [0.10.0] – 2026-11-26

### Hinzugefügt
- **„Aufs Handy“ im Cockpit.** Im Fracht-Logbuch und im Ruf gibt es jetzt den Knopf **Aufs Handy …** wie im Handels-Planer: Der Stand wird als Link und QR-Code gepackt; der Teil hinter „#“ wird nie an einen Server geschickt.
- **Der Link führt ins Cockpit.** Auf dem Handy öffnet er das Cockpit direkt im passenden Bereich: das Logbuch unter „Fracht“, den Ruf unter „Pilot“. Das Logbuch fragt vor dem Ersetzen eines vorhandenen Stands nach; Rückgängig ist möglich.

### Bekannt
- Übertragen werden wie bisher Logbuch (Schiffe, Fracht, Notizen) und Ruf. Merker, Flotte und Bestückungen nimmst du mit der Sicherungsdatei mit.
- Links aus dem Handels-Planer öffnen weiter den Handels-Planer, Links aus dem Cockpit das Cockpit.
- Der QR-Code braucht eine Verbindung; ohne sie bleibt der Link zum Kopieren.

## [0.9.0] – 2026-11-26

### Hinzugefügt
- **Routen und Waren im Cockpit.** „Fracht“ hat jetzt drei Unterreiter: Logbuch, **Routen & Waren** (Routen, alle Waren, nach Verkaufsort, nach Kaufort) und **Auswerter**.
- **Screenshot-Auswerter im Cockpit.** Der Unterreiter „Auswerter“ liest Preise aus Screenshots der Handelskonsolen, wie die bisherige Seite. Die Texterkennung lädt er aus dem Netz.
- **Schiffskauf im Cockpit.** „Flotte“ hat zwei Unterreiter: Meine Schiffe und **Schiffskauf** (Preise und Standorte kaufbarer Schiffe, Merkliste mit Budget).
- **Adresse je Unterreiter.** `#/fracht/handel`, `#/fracht/auswerter` und `#/flotte/schiffskauf` öffnen den Unterreiter direkt.

### Geändert
- Die Verweise „Noch im bisherigen Tool“ am Fuß von Fracht und Flotte entfallen.
- Die drei Werkzeuge laden erst, wenn du ihren Unterreiter öffnest. Schlägt das fehl, steht dort eine Meldung mit „Erneut versuchen“ und einem Link zur bisherigen Seite.

### Bekannt
- Der Unterreiter „Routen & Waren“ zeigt die Daten von star-head. Eigene Auswerter-Exporte, die du lokal in den Handels-Planer einbaust, sind hier nicht enthalten.
- „Aufs Handy“ gibt es weiterhin nur im Handels-Planer.
- Ohne Verbindung startet der Auswerter, kann aber keine Bilder lesen; ein Hinweis steht dann oben im Unterreiter.

## [0.8.0] – 2026-11-26

### Hinzugefügt
- **Sicherungsdatei für alles.** „Sicherung …“ in den Einstellungen speichert eine Datei mit allem, was du angelegt hast: Flotte, Bestückungen, Merker, Fracht-Logbuch mit Notizen, Ruf-Abgleiche, Auswahl und Bestand von Bauplan- und Wikelo-Planer, Merkliste des Schiffskaufs. Damit nimmst du deine Daten mit: ins Offline-Paket, auf einen zweiten Rechner oder in einen anderen Browser.
- **Einlesen mit Vergleich.** Vor dem Übernehmen zeigt der Dialog je Bereich, was jetzt im Browser steht und was in der Datei; Unterschiede sind hervorgehoben. Übernehmen ersetzt den Stand in allen Bereichen.
- **Rückweg.** Der Stand vor dem Einlesen bleibt im Browser liegen; „Stand vor dem Einlesen wiederherstellen“ holt ihn zurück. Reicht der Browser-Speicher dafür nicht, speichert das Cockpit ihn stattdessen als Datei.

### Bekannt
- Nicht gesichert werden Preisdaten und gelesene Sitzungen (lassen sich neu laden; die Sitzungen enthalten Server-Adressen aus den Spiel-Logs) sowie Sprache und Hell/Dunkel (gehören zum Gerät).
- Die Sicherung ist ein Speichern und Einlesen von Hand. Die Speicherdatei des Fracht-Logbuchs, die sich von selbst mitschreibt, bleibt davon getrennt.
- Haben beim Einlesen andere Tabs das Cockpit oder einen Planer offen, können sie den alten Stand wieder zurückschreiben. Schließ sie vorher.

## [0.7.0] – 2026-11-26

### Hinzugefügt
- **Guides sind eingezogen.** Der Bereich „Guides“ zeigt die Übersicht aller Feldhandbücher und Flyer mit ihren Karten. Ein Klick auf einen Guide öffnet ihn im Cockpit in einem Leserahmen; „← Alle Guides“ führt zurück, „In neuem Tab ↗“ öffnet ihn einzeln. Flyer und PDFs öffnen in einem neuen Tab.
- Die Übersicht folgt Sprache und Hell/Dunkel des Cockpits.
- Damit sind alle sechs Bereiche eingezogen.

### Bekannt
- Die Guides selbst liegen auf der Guide-Seite und brauchen das Netz, auch im Offline-Paket. Ein geöffneter Guide behält seine eigene Sprach- und Farbwahl.
- Der Abschnitt „Planer & Tools“ der Guide-Übersicht ist im Cockpit ausgeblendet; die Planer sind hier die Bereiche der Seitenleiste.
- Noch nicht eingezogen sind Routen und Warenlisten des Handels-Planers, der Schiffskauf und der Screenshot-Auswerter. Sie stehen als Verweis am Fuß von „Fracht“ und „Flotte“.

## [0.6.0] – 2026-11-26

### Hinzugefügt
- **Werkstatt ist eingezogen.** Der Bereich „Werkstatt“ enthält jetzt den **Bauplan-Planer** und den **Wikelo-Planer** als Unterreiter, in derselben Seite, ohne neuen Tab. Auswahl, Bestand und Fortschritt sind dieselben wie in den einzelnen Tools; dein Stand von dort ist online schon da.
- Beide folgen Sprache und Hell/Dunkel des Cockpits. Ihre eigene Zeile mit „Anleitung + How-To“, „Was ist neu?“, „Neuesten Stand laden“ und den Werkzeug-Knöpfen bleibt, damit du die Anleitung des jeweiligen Planers zur Hand hast.

### Technik
- Die beiden Planer sind ganze Seiten aus einer Vorlage. Sie werden nicht umgeschrieben, sondern jede fertige Seite läuft in einem abgeschirmten Bereich (Shadow Root): Stile und Bezeichner bleiben dort, das Skript der Seite arbeitet auf diesem Bereich statt auf dem ganzen Dokument. Der Bau nimmt dafür die veröffentlichte Seite des jeweiligen Tools.

### Bekannt
- Die Bilder im Bauplan-Planer kommen wie dort aus dem Netz; offline bleiben sie leer.
- Bei schmalem Fenster richten sich beide Planer nach der Fensterbreite, nicht nach ihrer Spalte. „Einklappen »“ an der Merker-Leiste gibt ihnen mehr Platz.
- Die Werkstatt steht noch nicht im Lagebild und legt keine Merker an.

## [0.5.0] – 2026-11-26

### Hinzugefügt
- **Pilot ist eingezogen.** Der Bereich „Pilot“ enthält jetzt die Reiter **Ruf** und **Sitzungen** aus dem Handels-Planer: Ruf je Organisation als Balken zum nächsten Rang (Abgleich mit dem mobiGlas, auch per Screenshot), und die Spielsitzungen mit Shard, Ort, Schiff und Absturz. Abgleiche und der gemerkte Log-Ordner von dort sind online schon da. Beide lesen die Spiel-Logs nur auf deinem Rechner.
- **Ruf im Lagebild.** Die Übersicht zeigt die abgeglichenen Organisationen mit Rang und geschätztem Fortschritt zum nächsten Rang: Favoriten zuerst, dann wer dem Aufstieg am nächsten ist. Der Stand ist der, den der Bereich Pilot zuletzt gesehen hat.
- Der letzte Ort einer Sitzung führt mit einem Klick zum Ort im Fracht-Logbuch. „Zu den Sitzungen“ im Lagebild öffnet gleich den Reiter Sitzungen.

### Bekannt
- „Aufs Handy“ für den Ruf gibt es vorerst nur im Handels-Planer.
- Der Ruf im Lagebild ändert sich erst, wenn du den Bereich Pilot öffnest; die Übersicht liest die Logs nicht selbst.

## [0.4.0] – 2026-11-26

### Hinzugefügt
- **Übersicht als Lagebild.** Die Startseite zeigt jetzt den Stand statt Kacheln:
  - **Zu erledigen:** alle offenen Merker, nach Ort gruppiert, mit der Kaufsumme je Ort. Du hakst sie direkt ab. „Im Logbuch →“ öffnet den Ort im Fracht-Logbuch.
  - **Flotte:** je Schiff, wie viele Teile getauscht sind, wie viel Fracht an Bord ist und wie viele Merker offen sind.
  - **Fracht:** SCU gesamt, Zahl der Orte und Notizen, die fünf Orte und Schiffe mit der meisten Fracht.
  - **Letzte Sitzung:** Zeitpunkt, Ende (auch Absturz), letzter Ort, letztes Schiff und Shard der zuletzt gelesenen Sitzung aus dem Reiter „Sitzungen“ des Handels-Planers.

### Bekannt
- Das Lagebild liest nur, was die Bereiche im Browser gespeichert haben. Warennamen und Lagerwert stehen deshalb nur im Logbuch selbst.
- „Letzte Sitzung“ zeigt die zuletzt gelesene abgeschlossene Sitzung, nicht die laufende. Ort und Schiff erscheinen mit dem Namen aus dem Spiel-Log.

## [0.3.0] – 2026-11-26

### Hinzugefügt
- **Fracht ist eingezogen.** Der Bereich „Fracht“ enthält jetzt das Fracht-Logbuch: Fracht einbuchen und verschieben, Schiffe mit Laderaum, Notizen je Ort und Schiff, Suche, Export und Speicherdatei. Es ist dasselbe Logbuch wie im Handels-Planer; dein Stand von dort ist online schon da.
- **Merker am Ort.** Ein gewählter Ort zeigt unter „Hier zu erledigen“ die offenen Merker, die dorthin gehören. Kaufmerker aus der Flotte landen am Ort ihres Händlers, mit Schiff, Händler und Preis. Du hakst sie dort ab und legst neue Merker für den Ort oder das Schiff an. Orte mit Merkern tragen in der Liste „☑ n Merker“.
- **Merker-Leiste einklappen.** „Einklappen »“ macht die Leiste zu einem schmalen Streifen mit der Zahl der offenen Merker und gibt dem Bereich mehr Platz; das Cockpit merkt sich die Wahl.

### Bekannt
- Den besten Verkaufsort je Ware nennt das Logbuch im Cockpit noch nicht (nur den UEX-Durchschnittspreis); das kommt mit den Routen. „Aufs Handy“ gibt es vorerst nur im Handels-Planer.
- Drei Händler lassen sich noch keinem Ort zuordnen (zwei in GrimHEX, einer in Kabir’s Post); ihre Merker stehen nur in der Leiste.

## [0.2.0] – 2026-11-26

### Hinzugefügt
- **Flotte ist eingezogen.** Der Bereich „Flotte“ enthält jetzt den Komponenten-Planer: Schiffe ansehen, zur Flotte hinzufügen, benennen, Teile tauschen, Einkaufsliste. Es sind dieselben Schiffe und Daten wie im Schiffskauf-Planer; deine Flotte und deine Bestückungen von dort sind online schon da.
- **Einkaufsliste als Merker.** Unter der Einkaufsliste übernimmt ein Knopf die getauschten Teile als Merker, je Teil mit Anzahl, günstigstem Händler und Preis. Danach folgen die offenen Merker der Einkaufsliste von selbst; abgehakte bleiben, wie sie sind. „Merker nicht mehr führen“ beendet das für ein Schiff.
- **Merker mit Schiff.** Einen eigenen Merker kannst du einem Schiff deiner Flotte zuordnen. Merker zeigen Schiff, Händler und Preis.
- **Link zu einer Bestückung** (`#kp=…`) öffnet im Cockpit die Flotte mit dem Schiff als Vorschau.

### Geändert
- Auf Handy und Tablet sind Sprache, Hell/Dunkel, Anleitung, „Was ist neu?“ und Offline-Paket unter „Einstellungen“ eingeklappt, damit der Inhalt früher beginnt.
- Bis 1560 px Fensterbreite sind Seitenleiste und Merker-Leiste etwas schmaler, damit der Komponenten-Planer Platz für seine drei Spalten hat.
- Der Bau holt die Quelle des Komponenten-Planers aus dem Repo StarCitizen-Schiffskauf-Planer und läuft täglich, damit Spieldaten und Preise frisch bleiben.

## [0.1.0] – 2026-11-26

### Hinzugefügt
- **Gerüst des Cockpits.** Eine Seite mit Seitenleiste für die Bereiche **Übersicht**, **Flotte**, **Fracht**, **Werkstatt**, **Guides** und **Pilot**. Jeder Bereich wird erst beim ersten Öffnen geladen.
- **Merker-Leiste** rechts, immer sichtbar: eigene Merker anlegen, abhaken, entfernen (mit „Rückgängig“), erledigte gesammelt entfernen.
- **Gemeinsame Daten:** Die Übersicht und die Bereiche zeigen, was das Cockpit aus der gemeinsamen Flotte und dem Fracht-Logbuch schon weiß (Schiffe, SCU, Orte mit Fracht, Notizen). Online teilt das Cockpit diese Daten mit den bisherigen Tools.
- **Bereiche als Wegweiser:** Flotte, Fracht, Werkstatt, Guides und Pilot sind noch nicht eingezogen. Ihre Seiten führen in das bisherige Tool.
- **Offline-Paket:** Startdatei `SC_Cockpit.html` plus Ordner `bereiche`, läuft per Doppelklick ohne Server.
- Sprache DE/EN, Hell/Dunkel, „Anleitung + How-To“ und „Was ist neu?“ wie in den einzelnen Tools.
