# Anleitung: SC Cockpit

## Kurzanleitung

Das Cockpit führt die Star-Citizen-Werkzeuge in einer App zusammen.

- **Seitenleiste links:** wechselt zwischen **Übersicht**, **Flotte**, **Fracht**, **Werkstatt**, **Guides** und **Pilot**. Auf schmalen Bildschirmen steht sie als Zeile oben.
- **Übersicht:** deine Bordanzeige. Oben stehen Kontostand und Gewinn, darunter Zu erledigen, Kontobewegungen, das zuletzt genutzte Schiff, Sitzung und Fracht.
- **Flotte:** deine Schiffe und der Komponenten-Planer. Hier tauschst du Teile und übernimmst die Einkaufsliste als Merker.
- **Fracht:** das Fracht-Logbuch mit Notizen und den Merkern am Ort, daneben das **Inventar**: wo deine Gegenstände liegen (Waffen, Rüstung, Essen, Werkzeuge, Schiffskomponenten, Paints, Ressourcen mit Qualitätsband, Medaillen), mit Vorschlägen aus dem Katalog des Spiels und derselben Ortsauswahl. Ein Ort lässt sich als **Homebase** merken; er steht dann in allen Ortslisten vorn.
- **Pilot:** dein Ruf je Organisation und deine Spielsitzungen.
- **Werkstatt:** der Bauplan-Planer, der Blueprint Tracker und der Wikelo-Planer.
- **Guides:** alle Feldhandbücher und Flyer; ein Guide öffnet sich direkt im Cockpit.
- **Als Unterreiter:** Routen und Warenlisten sowie der Screenshot-Auswerter unter „Fracht“, der Schiffskauf unter „Flotte“. Sie laden beim ersten Öffnen.
- **Merker rechts:** deine Liste zum Abhaken. Sie bleibt in jedem Bereich sichtbar. **Einklappen »** macht sie zum schmalen Streifen, ein Klick darauf öffnet sie wieder.
- **Unten in der Seitenleiste:** Sprache, Hell/Dunkel, diese Anleitung, „Was ist neu?“ und das Offline-Paket. Auf Handy und Tablet stehen sie unter **Einstellungen**.

Alle Daten liegen in deinem Browser. Es gibt kein Konto und keinen Server.

## Häufige Fragen

### Warum fehlt mein Schiff im Komponenten-Planer?

Der Planer kennt erst einen Teil der Schiffe. Jedes braucht eine eigene Zeichnung und die Einbauorte aus den Spieldaten, deshalb kommen sie nach und nach dazu. Welche schon da sind, siehst du unter **Flotte → ⚙ Schiffe …**.

Hat dein Schiff einen Laderaum, kannst du es trotzdem in deine Flotte aufnehmen: Klick unter **Fracht** links auf **+ Schiff hinzufügen**. Fracht, Inventar, Merker und ein eigenes Bild gehen dann auch ohne Planer. Schiffe ohne Laderaum, die der Planer nicht kennt, kannst du noch nicht aufnehmen.

### Warum zeigt die Übersicht nur einen Umriss oder eine Rakete statt meines Schiffs?

Die Übersicht zeigt von sich aus kein Foto, sondern die Draufsicht aus dem Komponenten-Planer. Findet sie dort keine passende, steht eine Rakete 🚀 an ihrer Stelle.

Beides ersetzt du durch ein eigenes Bild: Klick auf den Umriss oder die Rakete. Die nächste Frage zeigt, wie es weitergeht.

### Wie ordne ich meinen Schiffen eigene Bilder zu?

1. Klick in der **Übersicht** oder der **Flotte** auf das Bild des Schiffs. Alle Schiffe deiner Flotte findest du auch unter **Flotte → ⚙ Schiffe …**; dort klickst du auf das kleine Bild in der Zeile.
2. Klick auf **Bild wählen …**, zieh ein Bild hinein oder füg einen Screenshot mit **Strg+V** ein.
3. Klick beim ersten Mal auf **📁 Bilderordner wählen …** und nimm einen Ordner auf deinem Rechner. Das Cockpit legt die Bilder dort ab und lädt sie später wieder.

Ohne Ordner liegen die Bilder nur in diesem Browser. Den Ordner gibt es in Chrome und Edge. Mehr dazu steht unter „Eigene Bilder“.

### Warum werden Gegenstände nicht erkannt, die ich per Frachtaufzug eingelagert habe?

Beim Einlagern über den Frachtaufzug schreibt das Spiel nur eine Anzahl ins Log, aber nicht, was du eingelagert hast. Das Cockpit kann die Gegenstände deshalb nicht erkennen. So kommen sie trotzdem ins Inventar:

- **Kleine Gegenstände:** Leg sie am Lagerterminal aus dem Rucksack ins Stationslager.
- **Größere Teile:** Leg sie in einen SCU-Container und zieh sie von dort einzeln ins Stationslager.
- **Teile, die in keinen Container passen** (zum Beispiel VariPuck S3): Trag sie unter **Fracht → Inventar** von Hand ein.

Holst du Gegenstände mit dem Frachtaufzug heraus, bemerkt das Cockpit es. Die Namen kennt es, sobald du sie aus dem Aufzug aufhebst.

### Warum werden Gegenstände nicht erkannt, die ich per Container eingelagert habe?

Es kommt darauf an, wie sie aus dem Container ins Lager kommen:

- **Einzeln gezogen:** Das Cockpit erkennt sie.
- **Mit „Alles übernehmen“ im Spiel:** Nach unserer Beobachtung erkennt das Cockpit sie nicht.
- **Container nur eingelagert:** Auch das meldet das Spiel nicht. Öffne den Container einmal am Lagerterminal. Was du vorher hineingelegt hast, bietet dir das Cockpit dann für dieses Lager an.

Fehlt auch einzeln Gezogenes? Dann prüf unter **Fracht → Inventar**:

1. Ist der Abgleich eingeschaltet und unter **📡 Datenquellen** der Ordner `StarCitizen` verbunden?
2. Ist die Art des Gegenstands ausgewählt? **Nur Wichtiges** lässt zum Beispiel Essen, Medizin und Magazine weg. Das änderst du mit **Auswahl ändern**.
3. Liegt die Bewegung vor deinem **Nullpunkt**? Dann bietet das Cockpit sie nicht mehr an.

### Warum zeigt „Sitzungen“ nur Adresse und Kennung des Servers, aber keinen Shard-Namen?

Den Namen, den du beim Beitritt siehst (zum Beispiel „brave_intergalactic“), schreibt das Spiel nicht ins Log. Dort stehen nur die Adresse des Servers und eine Kennung wie `pub_euw1b_13165946_090`.

Die Namen kommen deshalb aus einer Tabelle, die wir aus Screenshots zusammentragen. Fehlt dein Shard darin, siehst du nur die Kennung. Sie enthält die Versionsnummer des Spiels: Nach einem Patch passen die alten Einträge nicht mehr, und die Tabelle beginnt von vorn.

### Warum stimmt mein Ruf bei einer Fraktion nicht genau?

Der Ruf ist eine Schätzung. Im Log steht, welchen Auftrag du abgeschlossen hast, aber nicht, wie viel Ruf er gebracht hat. Den Betrag nimmt das Cockpit aus den Spieldaten. Abweichungen entstehen zum Beispiel so:

- **Geteilte Aufträge:** Wie viel Ruf du bekommst, ist nicht immer gleich. Das Cockpit rechnet mit einer Spanne.
- **Fehlende Logs:** Gezählt wird nur, was in den gelesenen Logs steht. Aufträge, die du an einem anderen PC geflogen bist, fehlen.
- **Zwei Leitern:** Manche Organisationen haben im mobiGlas zwei Balken untereinander. Jeden gleichst du für sich ab.

So stimmt er wieder: Übernimm unter **Pilot → Ruf** Rang und Balken neu aus dem mobiGlas, von Hand oder mit **Screenshots abgleichen …**. Ab dem zweiten Abgleich kann das Cockpit lernen, wie viel Ruf ein Auftrag dort wirklich bringt.

### Ich spiele mit demselben Account auf mehreren PCs. Was muss ich beachten?

Das Cockpit hat kein Konto und gleicht sich zwischen PCs nicht von selbst ab. Jeder PC hat seine eigenen Cockpit-Daten und seine eigenen Spiel-Logs.

- **Alles mitnehmen:** Klick am ersten PC auf **Sicherung …** und **Sicherung speichern**, am zweiten auf **Sicherung einlesen …**. Das ersetzt den Stand am zweiten PC, es führt nichts zusammen. Arbeite also immer mit dem neuesten Stand weiter.
- **Nur Fracht und Inventar:** Leg unter **Fracht** mit **Speicherort …** eine Datei in einen Ordner, den beide PCs sehen, zum Beispiel in OneDrive. Am zweiten PC nimmst du **Vorhandene Datei öffnen …**. Das geht in Chrome und Edge. Öffne das Cockpit nicht an beiden PCs gleichzeitig.
- **Abgleich mit dem Log:** Jeder PC erkennt nur, was du an ihm gespielt hast. Übernimm Käufe und Bewegungen dort, bevor du wechselst.
- **Ruf:** Gleich ihn nach einem Wechsel neu mit dem mobiGlas ab. Aufträge vom anderen PC stehen nicht in den Logs.
- **An jedem PC einrichten:** den Ordner `StarCitizen` unter **📡 Datenquellen** und den Kontostand-Rekorder.
- **Eigene Bilder:** Sie sind nicht in der Sicherung. Leg den Bilderordner dorthin, wo beide PCs ihn sehen, oder kopier ihn.

### Was verbirgt der Streamer-Modus?

Klick in der Seitenleiste auf **🎥 Streamer-Modus**. Er gilt im ganzen Cockpit. Er ersetzt Server-Adresse, Shard, Spielernamen, PC- und Windows-Namen sowie Kennungen durch „verborgen“ oder Platzhalter wie ‹Name›. Beim Kopieren einer Zeile aus dem Game.log gilt das auch.

- **Sichtbar bleiben** Region, letzter Ort, Schiff und Kontostand.
- **Namen anderer Spieler** erkennt der Modus nur dort, wo das Log sie als Spielernamen kennzeichnet. Sieh kurz nach, bevor du das Game.log auf Sendung zeigst.
- **Die Dateien bleiben unverändert.** Wer dein `Game.log` bekommt, sieht alles.
- Die Wahl gilt je Browser. Im Offline-Paket schaltest du ihn einmal eigens ein.

### Brauche ich eine Internetverbindung, und wozu?

Mit dem **Offline-Paket** (unten in der Seitenleiste) startet das Cockpit ohne Internet. Flotte, Fracht, Inventar, Merker, Ruf und Logs gehen dann ohne Verbindung.

Internet brauchst du für:

- die **Online-Fassung** und neue Versionen,
- **aktuelle Preise:** Die Online-Fassung wird täglich neu gebaut, das Offline-Paket bleibt auf dem Stand deines Downloads,
- die **Guides**, die **externen Tools** und einzelne Bilder in der **Werkstatt**,
- die **Texterkennung** für Screenshots und den **QR-Code** fürs Handy; beides lädt das Cockpit beim ersten Gebrauch nach,
- die **Schriften**. Ohne Verbindung nimmt das Cockpit eine Schrift deines Systems.

Deine Logs, Flotte, Fracht und Bilder bleiben auf deinem Rechner. Das Cockpit verschickt sie nicht.

## Übersicht

Die Übersicht ist eine Bordanzeige wie die Startseite des mobiGlas. Oben rechts führt **Projekt auf GitHub** zum Quelltext und zu den Versionen des Cockpits.

- **Oben** stehen Kontostand, Gewinn heute, Gewinn der Sitzung und Shard. Dafür braucht es die Kontostand-Aufzeichnung (Pilot → Sitzungen → Kontostand-Rekorder).
- **Kontobewegungen** zeigen die letzten Buchungen mit Grund, etwa „Kauf 40 SCU Taranite · Samson“. Umgeschaltet auf **Fahrten** zeigen sie je Ware Kauf → Verkauf mit Gewinn. Fahrten gehen auch ohne Kontostand, weil sie aus dem Log kommen.
  - Rechts daneben startest du mit **▶ Messung ab jetzt** eine Messung und beendest sie mit **■ Messung beenden** (in einer schmalen Kachel kurz „Start“ und „Ende“). Es ist dieselbe Messung wie unter Pilot → Sitzungen: Darunter steht, seit wann sie läuft und wie sich der Kontostand seitdem geändert hat, nach dem Beenden das Ergebnis und **Verwerfen**, das die beendete Messung löscht (wie „Messung verwerfen“ unter Pilot). Die Liste aller Buchungen der Messung steht unter Pilot.
- **Schiff** ist das zuletzt genutzte Schiff aus dem Game.log, mit Draufsicht (falls der Komponenten-Planer es kennt), Standort und Fracht laut Logbuch.
- **Sitzung & Fahrt** nennt Ort, Shard, Dauer, Ende, verlorene Schiffe und den Gewinn der letzten Fahrt.
- Alles zur Sitzung entsteht, wenn du unter **Pilot → Sitzungen** deine Logs liest, oder im Handels-Planer im selben Browser.
- **Häufige Fragen** öffnet mit einem Klick die Antwort, oben rechts der Knopf alle auf einmal.
- **Externe Tools** führt zu hilfreichen Seiten anderer Anbieter: Aaron-Halo-Rechner (scminer.rocks), Erkul und VerseGuide. Sie öffnen in einem neuen Tab und gehören nicht zum Cockpit.
- **Mehr** klappt Flotte, Gegenstände, Karte und Werkstatt auf.
- **📡 Datenquellen** (oben in der Leiste) führt in drei Schritten durch alles, was die Übersicht aus dem Spiel braucht:
  - **① Kontostand-Rekorder (Windows):** Download-Knopf und die vier Schritte: entpacken, `Telemetrie_einrichten.bat`, RSI Launcher über das Infobereich-Symbol neu starten, `Kontostand_aufzeichnen.bat` starten (beim ersten Start mit **j** den Autostart einschalten). Der Rekorder braucht Python 3.10 oder neuer, das Cockpit selbst nicht. **Neue Fassung:** Ist dein Rekorder veraltet, steht oben auf der Übersicht ein Hinweis mit Download. ZIP entpacken, darin `Aktualisieren.bat` starten, fertig. **Später** blendet ihn bis zur nächsten Fassung aus. Das Cockpit erkennt die Fassung nur, wenn der Ordner oder der Live-Zustand verbunden und erlaubt ist. Solange keine Daten vom Rekorder ankommen, steht in der Leiste **⬇ Rekorder einrichten …**. Danach schrumpft der Schritt auf „✓ Der Rekorder liefert Daten“.
  - **② Star-Citizen-Ordner verbinden** (siehe unten) und **③ Als App installieren** (optional).
- Zu ②: Klick **📁 Ordner wählen …** und wähl den Ordner `StarCitizen` (darin `LIVE` und `SC-Cockpit`). Dann liest das Cockpit von selbst die Logs (alle 30 s), den Kontostand des Rekorders (alle 15 s) und den Live-Zustand (alle 2,5 s), auch wenn Pilot nicht offen ist. Die Übersicht zeigt dann das Schiff, in dem du gerade sitzt, mit Treibstoff, Waffen und Täuschkörpern, deine **Vitalwerte** und den Kontostand live.
  - Nach einem Browserstart fragt das Feld mit **🔓 Alles erlauben** einmal um Erlaubnis. Wählst du in der Abfrage **Bei jedem Besuch zulassen**, entfällt auch das.
  - **📲 Als App installieren** (in der Leiste neben den Datenquellen): Eine installierte App behält laut Chrome die Erlaubnis für den Ordner und liest nach jedem Start sofort. Sie öffnet in einem eigenen Fenster mit eigenem Symbol. Bietet der Browser es an, genügt **📲 Jetzt installieren**. Sonst:
    1. **Chrome:** rechts in der Adressleiste auf das Symbol **Installieren** klicken (Bildschirm mit Pfeil nach unten). Fehlt es: Menü **⋮** → **Streamen, speichern und teilen** → **Seite als App installieren …**
       **Edge:** Menü **…** (Einstellungen und mehr) → **Apps** → **Diese Website als App installieren**.
    2. In der Abfrage **Installieren** bestätigen.
    3. In der App einmal **📡 Datenquellen** → **🔓 Alles erlauben**.
    Je nach Browserversion heißen die Menüpunkte etwas anders. Entfernen über `chrome://apps` bzw. `edge://apps`, Rechtsklick auf SC Cockpit. Die Offline-Kopie lässt sich nicht installieren, nur die Online-Fassung.
  - Schreibt der Rekorder woanders hin, verbindest du Kontostand oder Live-Zustand mit **Datei einzeln wählen …**. **Aus dem Ordner nehmen** schaltet zurück. Nach einem Umzug des Spiels wählst du **Anderer Ordner …**.
  - Liegt Star Citizen unter `C:\Programme`, sperrt Chrome den Ordner. Dann gehen nur die Dateien einzeln und die Logs unter Pilot → Sitzungen → **Log-Ordner laden …**.

1. **Zu erledigen** gruppiert die offenen Merker nach Ort und nennt je Ort die Kaufsumme. So siehst du, was du an einer Station alles erledigen kannst.
2. Setz den Haken direkt in der Übersicht, wenn etwas erledigt ist.
   Die Felder zeigen außerdem den Lagerwert und die beste Bulk-Route (Fracht), noch zu kaufende Teile je Schiff (Flotte), den Stand deiner Baupläne und bereite Wikelo-Tausche (Werkstatt) und Guides zu deinen Orten.
3. Namen sind Sprungpunkte (unterstrichen): Ein **Ortsname** öffnet den Ort im Fracht-Logbuch, mit Fracht, Merkern und Notiz; ein **Schiffsname** öffnet das Schiff in der Flotte (auch Ort und Schiff der letzten Sitzung, wenn sie sich zuordnen lassen); der Name eines **Auftraggebers** zeigt ihn im Ruf.
4. **Flotte** zeigt je Schiff getauschte Teile, Fracht an Bord und offene Merker. **Fracht** zeigt die Summe und die Orte mit der meisten Fracht.
5. **Letzte Sitzung** zeigt die zuletzt gelesene abgeschlossene Sitzung. Dazu musst du im Handels-Planer unter „Sitzungen“ einmal deinen Log-Ordner gelesen haben.

## Karte

1. **Karte** in der Seitenleiste zeigt je System, wo deine Fracht, Gegenstände, Schiffe und Merker liegen. Die Karte ist schematisch, nicht maßstabsgetreu. Planeten und Monde stammen aus den Spieldaten, die Lage auf der Sternenkarte aus Screenshots.
2. Ein Klick auf einen Planeten öffnet die **Planetenansicht** mit seinen Monden und rechts seine Orte; ein Ort führt ins Fracht-Logbuch. Ein Klick auf einen Mond zeigt dessen Orte. **← System** oder Esc führt zurück zum Überblick.
3. **⛏ Rohstoffe:** In der Planetenansicht und im Listeneintrag öffnet ⛏ die Rohstoffe des Planeten oder Mondes in einem neuen Tab: für Nyx I die Rohstoffkarte, für 25 Orte in Stanton und Pyro die Rohstofftabelle. Bei Aaron Halo, Glaciem Ring und Keeger Belt steht ⛏ im Listeneintrag des Gürtels. „keine Daten“ heißt: dafür gibt es noch keine. Die Seiten liegen online; ohne Internet öffnen sie sich nicht.
4. Oben wechselst du zwischen Stanton, Pyro und Nyx.
5. **Basen auf Nyx I:** Die 36 Basen mit Frachtaufzug stehen ab 0.50.1 aus den Spieldaten auf der Karte unter Nyx I und unter Fracht. Bringt ein Patch neue Basen, öffne dort einen Frachtaufzug und lies danach unter **Pilot → Sitzungen** das Log ein. Dann kommt der Ort dazu, mit dem Zusatz „aus dem Game.log“.
6. **Gürtel, Transitpunkte, Lagrange-Punkte, Gateways:** Gepunktete Ringe sind Asteroidengürtel; ein Klick auf den Namen zeigt Beschreibung, Transitpunkte und Orte darin. Rauten in Akzentfarbe sind Transitpunkte, kleine graue Rauten Lagrange-Punkte (L3 gegenüber, L4 60° vor, L5 60° hinter dem Planeten). Ihre Stationen stehen in der Liste unter „Lagrange-Punkte von …“. Sechsecke am Rand sind Gateways: ihr Eintrag zeigt die Station und **Karte … öffnen →**.

## Merker

1. Schreib rechts unter **Neuer Merker**, was du im Spiel erledigen willst, zum Beispiel „Hull B bei Area18 abholen“, und klick auf **Hinzufügen** (oder Enter). Hast du Schiffe in der Flotte, kannst du darunter ein **Schiff** dazu wählen.
2. Ist etwas erledigt, setz den Haken. Der Merker wandert nach **Erledigt**; dort kannst du den Haken wieder entfernen.
3. Mit **✕** entfernst du einen eigenen Merker. Direkt danach bietet die Meldung unten **Rückgängig** an.
4. **Erledigte entfernen** löscht alle abgehakten Merker auf einmal. Das fragt vorher nach und lässt sich nicht rückgängig machen.

Merker mit dem Zusatz „automatisch“ kommen aus der Einkaufsliste eines Schiffs (siehe „Flotte und Komponenten“). Sie haben kein ✕: Sie verschwinden, wenn das Teil aus der Einkaufsliste fällt, oder du hakst sie ab.

## Flotte und Komponenten

1. Öffne **Flotte** und klick auf **Schiffe …** (beim ersten Mal **Schiffe wählen**). **Ansehen** öffnet ein Schiff zur Probe, **+ Flotte** nimmt es in deine Flotte.
2. Klick auf eine Karte, zum Beispiel einen Kühler, und wähl rechts ein anderes Teil. Mit **Sortieren nach** ordnest du die Auswahl nach einem Wert (Vorgabe: der Hauptwert), nach Güte, Klasse, Preis oder Name; der Knopf daneben kehrt die Reihenfolge um. Die Wahl gilt je Komponententyp. Unten füllt sich die **Einkaufsliste** mit Händler und Preis.
3. Klick unter der Einkaufsliste auf **Einkaufsliste als Merker übernehmen**. Rechts erscheint je Teil ein Merker mit Anzahl, Schiff, günstigstem Händler und Preis.
4. Änderst du die Bestückung danach, passen sich die offenen Merker von selbst an. Abgehakte Merker bleiben, auch wenn du das Teil wieder ausbaust.
5. **Merker nicht mehr führen** beendet das für dieses Schiff und nimmt dessen offene Merker aus der Liste.

**Gecraftete Teile:** Stell in der Auswahl **Rechnen mit Qualität** auf die Qualität deines Materials; 500 ist normal, also wie gekauft. Ein Klick baut das Teil mit dieser Qualität ein. **Qualitätsstufen** unter einem Teil zeigt alle Stufen, das Material je Platz und was es bewirkt. Solche Teile stehen unter **Selbst craften** statt auf der Einkaufsliste, und der Merker dazu trägt den Zusatz „craften“. Gerechnet wird dabei mit derselben Qualität auf jedem Materialplatz.

**Deine gecrafteten Teile:** Klick unter **Fracht → Inventar** beim Teil auf **🛠 Gecraftet** und tipp die grünen Zahlen ab, die das Spiel unten am Teil zeigt. Das Cockpit rechnet daraus die Qualität je Materialplatz. Danach steht das Stück in der Komponenten-Auswahl ganz oben. Ein Klick weist es dem Platz zu; steckt es schon in einem anderen Schiff, fragt der Planer vor dem Umzug. Das Inventar zeigt unter **eingesetzt in**, wo es ist.

Merker gibt es nur für Schiffe deiner Flotte. Ein Schiff in der Vorschau fügst du zuerst mit **+ zu meinen Schiffen** hinzu.

## Eigene Bilder

1. Klick auf ein Schiffsbild: in der **Übersicht** im Feld des Schiffs oder unter **Mehr → Flotte**, in der **Flotte** beim gezeigten Schiff oder in der Liste unter **⚙ Schiffe …** (dort auch für Schiffe ohne Komponenten-Planer). Bei den **Externen Tools** öffnet der Knopf **🖼** auf der Kachel den Dialog.
2. **Bild wählen …**, ein Bild hineinziehen oder einen Screenshot mit **Strg+V** einfügen. Ein neues Bild ersetzt das alte.
3. Beim ersten Mal: **📁 Bilderordner wählen …** und einen Ordner auf deinem Rechner nehmen, zum Beispiel unter Bilder. Das Cockpit legt dort je Bild eine Datei an (`Schiff_Argo MOLE__mole.jpg`). Ohne Ordner liegen die Bilder nur in diesem Browser. **Anderer Ordner …** wechselt ihn jederzeit, die Bilder werden auch dort abgelegt.

- Die Bilder erscheinen bei jedem Öffnen von selbst. Fragt der Browser nach einem Neustart neu nach dem Ordner, klick im Dialog auf **🔓 Ordner erlauben**; nötig ist das nur zum Ablegen und Abgleichen.
- In der Offline-Kopie, einem anderen Browser oder auf einem zweiten Rechner wählst du denselben Ordner (oder eine Kopie davon), dann sind die Bilder da.
- Ein Bild gilt für das eine Schiff. Weitere Schiffe desselben Modells ohne eigenes Bild übernehmen es.
- Für einige Schiffe bringt das Cockpit ein **Vorgabebild** mit (Vanguard Warden, Arrow, Asgard, MOLE Teach's Special, Clipper, Cutlass Red, Hull B). Es erscheint, solange du kein eigenes Bild für dieses Modell hast; ein eigenes Bild ersetzt es. Vorgabebilder liegen nicht im Bilderordner und kommen nicht in die ZIP-Datei.
- **Eigenes Bild entfernen** löscht nur die Kopie des Cockpits, auch im Bilderordner. Deine Originaldatei bleibt. Das Cockpit verkleinert Bilder auf höchstens 1280 Pixel.
- Den Ordner gibt es in Chrome und Edge. In anderen Browsern bleiben die Bilder nur im Browser. Versendet wird nichts.
- **Weitergeben:** **⬇ Alle eigenen Bilder herunterladen** im Dialog legt alle Bilder in eine ZIP-Datei (`SC_Cockpit_Bilder_<Datum>.zip`), mit einer kurzen Anleitung. Das geht auch ohne Bilderordner und in jedem Browser.
- **Übernehmen:** Der Empfänger klickt im Dialog auf **⬆ Bilder aus ZIP übernehmen …** und wählt die Datei oder zieht sie in den Dialog, in jedem Browser. Mit Bilderordner (Chrome, Edge) kann er sie stattdessen dort hinein entpacken. Seine Schiffe desselben Modells ohne eigenes Bild zeigen die Bilder dann. Ein eigenes Bild, das neuer ist, bleibt.

## Fracht und Merker am Ort

1. Öffne **Fracht**. Links stehen deine Schiffe mit Laderaum, rechts die Orte, in der Mitte der gewählte Ort oder das gewählte Schiff.
2. Wähl einen Ort. Unter **Hier zu erledigen** stehen die offenen Merker für diesen Ort, zum Beispiel ein Kaufmerker aus der Flotte mit Schiff, Händler und Preis. Setz den Haken, wenn es erledigt ist.
3. Unter **Neuer Merker für diesen Ort** legst du einen eigenen Merker an, der an diesem Ort hängt. Bei einem Schiff heißt das Feld **Neuer Merker für dieses Schiff**.
4. Orte und Schiffe mit offenen Merkern tragen in den Listen **☑ n Merker**. Der Filter **nur mit Fracht oder Notiz** zeigt sie mit an.
5. Darunter steht wie gewohnt das Feld **Notizen** für freien Text.

Fracht buchst du wie im Handels-Planer: **+ Fracht einbuchen**, Posten anklicken oder ziehen zum Verschieben. Die Unterreiter **Routen & Waren** und **Auswerter** daneben arbeiten wie die bisherigen Seiten; ihre eigene Anleitung öffnet dort der Knopf mit ihrem Namen, etwa „📖 Anleitung „Routen & Waren““. **Aufs Handy …** packt Schiffe, Fracht und Notizen als QR-Code und Link: mit der Handy-Kamera scannen, das Cockpit öffnet sich dort unter „Fracht“ und übernimmt den Stand (es fragt vorher, wenn dort schon etwas liegt). Denselben Knopf hat der Ruf unter „Pilot“.

## Inventar und Abgleich mit dem Game.log

1. Öffne **Fracht** und dort den Reiter **Inventar**. Gegenstände trägst du von Hand ein oder übernimmst sie aus dem Spiel.
2. Für die Übernahme muss unter **📡 Datenquellen** der Ordner `StarCitizen` verbunden sein (Schritt ②, siehe „Übersicht“). Klick dann im Inventar auf **Abgleich einschalten**. Unter **📒 Aus dem Log erkannt** erscheinen Käufe, Ein- und Auslagerungen. Du übernimmst sie einzeln oder alle auf einmal, mit **automatisch übernehmen** auch ohne Klick.
3. **Auswahl ändern** legt fest, was überwacht wird: **Alles**, **Nur Wichtiges** (ohne Essen & Trinken, Medizin, Magazine, Granaten und Hacking-Chips) oder eine eigene Auswahl nach Arten. Mit **Wikelo-Gegenstände immer überwachen** kommen Zutaten von Wikelo-Rezepten auch dann, wenn ihre Art aus ist.
4. Willst du ältere Zeilen nicht einzeln abhaken, setzt **⏱ Nullpunkt setzen …** einen Zeitpunkt (Vorgabe: jetzt). Was davor liegt, bietet das Inventar nicht mehr an, ohne es zu übernehmen. **Nullpunkt zurücknehmen** holt es zurück. Ist der Abgleich noch aus, schaltet **Ab jetzt einschalten (Älteres überspringen)** ihn gleich mit Nullpunkt „jetzt“ ein.
5. **🗑 Inventar: alles löschen …** leert das ganze Inventar, im Logbuch leert **🗑 Fracht: alles löschen …** die ganze Fracht. Ein Dialog fragt vorher nach. **↶ Rückgängig** holt alles zurück, solange die Seite offen bleibt. Sichere vorher mit **Export JSON** oder der **Sicherung**.

## Pilot: Ruf, Sitzungen und Game.log

1. Öffne **Pilot**. Oben wechselst du zwischen **Ruf**, **Sitzungen** und **Game.log**.
2. **Log-Ordner laden …** liest `Game.log` und `logbackups` aus deinem Star-Citizen-Ordner (LIVE oder PTU). Die Dateien bleiben auf deinem Rechner.
3. **Ruf:** Gleich je Organisation einmal Rang und Balken aus dem mobiGlas ab, von Hand oder mit **Screenshots abgleichen …**. Danach zählt der Reiter die abgeschlossenen Missionen aus den Logs mit und schätzt den Stand.
4. **Sitzungen:** zeigt je Sitzung Shard, letzten Ort, Schiff und ob das Spiel abgestürzt ist. Ein Klick auf den Ort öffnet ihn im Fracht-Logbuch.
5. **Game.log:** zeigt den Inhalt der Spiel-Logs. Du suchst darin, filterst nach Fehlern und Kategorie und liest auf Wunsch live mit (mit gemerktem Ordner). **🎥 Streamer-Modus** verbirgt hier und in den Sitzungen Server und Namen.
6. Die **Übersicht** zeigt danach den Ruf (Favoriten zuerst, dann wer dem Aufstieg am nächsten ist) und die letzte gelesene Sitzung.

Die ausführliche Anleitung zu Ruf, Sitzungen und Game.log steht im Handels-Planer unter „Anleitung + How-To“; die Reiter sind dieselben.

## Werkstatt: Baupläne und Wikelo

1. Öffne **Werkstatt**. Oben wechselst du zwischen **Baupläne**, **Blueprint Tracker** und **Wikelo**.
2. **Baupläne:** Such im Katalog, füg Baupläne mit **+** hinzu und trag unter „Verfügbare Ressourcen“ ein, was du schon hast. Die Beschaffungsliste zeigt, was fehlt.
3. **Blueprint Tracker:** zeigt, welche Mission welchen Bauplan geben kann. Mit **„☆ Will ich“** merkst du einen Bauplan und alle Missionen, die ihn geben; im Reiter **„Merkliste“** hakst du sie ab, von Hand oder mit **„📜 Aus Game.log lesen“**. Der Log-Ordner ist derselbe wie im Pilot-Bereich. Sind Missionen gemerkt, zeigt die **Übersicht** im Feld Werkstatt die Zeile **🎯 Blueprint Tracker** mit Sprung hierher.
4. **Wikelo:** Trag deinen Bestand ein; die Angebote sortieren sich danach, wie viel dir noch fehlt.
5. Jedes Werkzeug hat seine eigene Zeile mit **Anleitung + How-To** und **Was ist neu?**. Dort steht seine ausführliche Anleitung.
6. Sprache und Hell/Dunkel stellst du im Cockpit ein; alle drei folgen.

## Guides

1. Öffne **Guides**. Die Karten sind nach Themen geordnet.
2. Ein Klick auf einen Guide öffnet ihn hier. **← Alle Guides** führt zurück zur Übersicht, **In neuem Tab ↗** öffnet den Guide einzeln, zum Beispiel zum Ausdrucken.
3. Flyer und PDFs öffnen in einem neuen Tab.

Die Guides brauchen eine Internetverbindung, auch wenn du das Cockpit aus dem Offline-Paket startest.

## Daten, Sicherung und offline

### Gemeinsame Daten

- Online liegen das Cockpit und die bisherigen Tools unter derselben Adresse. Deshalb sieht das Cockpit deine Flotte und das Fracht-Logbuch aus dem Handels-Planer, ohne dass du etwas übertragen musst.
- Das Fracht-Logbuch ist dasselbe wie im Handels-Planer. Was du hier buchst, steht dort, und umgekehrt. Ist es in zwei Tabs offen, übernimmt jeder den Stand des anderen, sobald der speichert.
- Flotte und Bestückungen teilt das Cockpit online mit dem Schiffskauf-Planer: Was du dort gebaut hast, steht hier, und umgekehrt.
- Merker, Sprache und Hell/Dunkel speichert das Cockpit selbst.
- Löschst du die Website-Daten deines Browsers, sind auch diese Daten weg. Eine **Sicherung** bewahrt sie als Datei.

### Sicherung

1. Klick unten in der Seitenleiste auf **Sicherung …** (auf Handy und Tablet unter **Einstellungen**). Der Dialog zeigt, was jetzt in diesem Browser liegt.
2. **Sicherung speichern** legt eine Datei `SC_Cockpit_Sicherung_….json` in deinen Download-Ordner.
3. Zum Mitnehmen öffnest du das Cockpit an der anderen Stelle (Offline-Paket, zweiter Rechner, anderer Browser), klickst auf **Sicherung …** und **Sicherung einlesen …** und wählst die Datei.
4. Der Dialog stellt gegenüber, was jetzt im Browser steht und was in der Datei. Unterschiede sind hervorgehoben.
5. **Diesen Stand übernehmen** ersetzt den Stand in allen Bereichen durch die Datei. Was die Datei nicht enthält, ist danach leer. Schließ vorher andere Tabs mit dem Cockpit oder den Planern.
6. Nach dem Einlesen findest du im selben Dialog **Stand vor dem Einlesen wiederherstellen**. Das ist ein Rückweg für das letzte Einlesen.

### Sicherungsordner und Automatik je Server (Chrome, Edge)

1. Im Dialog **Sicherung …** wählst du mit **📁 Sicherungsordner wählen …** einen festen Ordner, zum Beispiel in OneDrive. Den Ordner kannst du jederzeit mit **Anderen Ordner wählen …** wechseln.
2. **💾 In den Ordner sichern** schreibt dann `SC_Cockpit_Sicherung.json` (immer die neueste) und eine Kopie mit Zeitstempel unter `Verlauf` (die letzten 20 bleiben). **⬇ Als Datei herunterladen** geht weiterhin.
3. Zwei Schalter, beide aus, bis du sie einschaltest. Sie brauchen den Star-Citizen-Ordner unter **📡 Datenquellen**, denn das Cockpit erkennt Beitritt und Trennung im `Game.log`:
   - **Beim Beitritt zu einem Server die letzte Sicherung laden:** Ist die Sicherung im Ordner neuer und hast du hier seit dem letzten Laden oder Sichern nichts geändert, lädt das Cockpit sie ohne Rückfrage. Hast du hier auch etwas geändert, fragt es: **Diesen Stand übernehmen** (dein Stand hier landet vorher unter `Verlauf` als `SC_Cockpit_Stand_vor_Laden_….json`) oder **Meinen Stand behalten**.
   - **Am Ende einer Sitzung sichern:** 5 Minuten nach dem Verlassen eines Servers, wenn du nicht wieder beitrittst (ein Serverwechsel sichert also nicht), sofort, wenn das Spiel beendet wird oder abstürzt. Ohne Änderung seit der letzten Sicherung entsteht keine neue Datei. Liegt im Ordner eine neuere Sicherung von anderswo (zweiter Rechner), schreibt das Cockpit nicht darüber: Dein Stand landet unter `Verlauf` als `SC_Cockpit_Stand_hier_….json`, und der Dialog fragt, welchen Stand du willst. Dasselbe gilt für **💾 In den Ordner sichern**. Geht das Sichern nicht (Ordner gesperrt, Datei unlesbar), versucht es das Cockpit weiter und sagt es dir.
4. Die Automatik läuft, solange das Cockpit offen ist, und erkennt ein Ereignis mit bis zu einer Minute Verzögerung (bei verstecktem Tab später). Was sie verpasst hat, holt sie beim nächsten Öffnen nach.
5. Nach einem Neustart des Browsers fragt er einmal nach dem Ordner: **🔓 Ordner erlauben** im Dialog oder **🔓 Alles erlauben** unter **📡 Datenquellen**.

Nicht in der Sicherung: eigene Bilder (die liegen in deinem Bilderordner, siehe „Eigene Bilder“), Preisdaten und gelesene Sitzungen (die lädst du neu) sowie Sprache und Hell/Dunkel.

### Offline nutzen

1. Klick unten in der Seitenleiste auf **Offline-Paket** und entpack die ZIP-Datei.
2. Öffne im Ordner `SC_Cockpit` die Datei `SC_Cockpit.html` per Doppelklick. Der Ordner `bereiche` muss daneben liegen bleiben.
3. Die Offline-Kopie hat ihren eigenen Datenstand. Sie sieht die Daten der Online-Version nicht. Mit der **Sicherung** nimmst du deinen Stand von dort mit (siehe „Sicherung“).

## Quellen

Das Cockpit nimmt Daten von [star-head.de](https://star-head.de) (Waren, Preise, Baupläne), [UEX](https://uexcorp.space) (Schiffe, Laderaum, Preise), der [Star Citizen Wiki API](https://api.star-citizen.wiki) (Komponenten, Gegenstandspreise, Orte), [seeknd](https://seeknd.github.io/Wikelo/) (Wikelo) und aus den Spieldaten von Star Citizen (Ruf, Bauplan-Herkunft, Gegenstände). Bilder kommen aus dem [Star Citizen Wiki](https://starcitizen.tools); Bilder und Spielinhalte © CIG. Die vollständige Liste mit Bibliotheken und Schriften steht in [QUELLEN.md](https://github.com/Jaegerfeld/sc-cockpit/blob/main/QUELLEN.md).

This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.
