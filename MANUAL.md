# Manual: SC Cockpit

## Quick guide

The cockpit brings the Star Citizen tools together in one app.

- **Sidebar on the left:** switches between **Overview**, **Fleet**, **Cargo**, **Workshop**, **Guides** and **Pilot**. On narrow screens it is a row at the top.
- **Overview:** your board. At the top are balance and profit, below them to do, balance changes, the ship last used, session and cargo.
- **Fleet:** your ships and the component planner. Here you swap parts and take the shopping list over as reminders.
- **Cargo:** the cargo ledger with notes and the reminders at their place, and next to it the **Inventory**: where your items are (weapons, armour, food, tools, ship components, paints, resources with a quality band, medals), with suggestions from the game's catalogue and the same place selection. A place can be set as your **home base**; it then leads all place lists.
- **Pilot:** your reputation per organisation and your play sessions.
- **Workshop:** the blueprint planner, the Blueprint Tracker and the Wikelo planner.
- **Guides:** all field handbooks and flyers; a guide opens right inside the cockpit.
- **As sub-tabs:** routes and commodity lists and the screenshot reader under "Cargo", ship purchase under "Fleet". They load when first opened.
- **Reminders on the right:** your list to tick off. It stays visible in every area. **Collapse »** turns it into a narrow strip; a click on it opens it again.
- **Bottom of the sidebar:** language, light/dark, this manual, "What's new?" and the offline package. On phones and tablets they sit under **Settings**.

All data stays in your browser. There is no account and no server.

## Frequently asked questions

### Why is my ship missing in the component planner?

The planner knows only some of the ships so far. Each one needs its own drawing and the mount positions from the game data, so they are added bit by bit. **Fleet → ⚙ Ships …** shows which ones are there.

If your ship has a cargo hold, you can still add it to your fleet: under **Cargo**, click **+ Add ship** on the left. Cargo, inventory, reminders and a picture of your own then work without the planner. Ships without a cargo hold that the planner does not know cannot be added yet.

### Why does the overview show only an outline or a rocket instead of my ship?

By default the overview shows no photo but the top view from the component planner. If it finds no matching one, there is a rocket 🚀 in its place.

A picture of your own replaces both: click the outline or the rocket. The next question shows how to go on.

### How do I assign my own pictures to my ships?

1. Click the picture of the ship in the **Overview** or the **Fleet**. You also find all ships of your fleet under **Fleet → ⚙ Ships …**; click the small picture in the row there.
2. Click **Choose picture …**, drop a picture or paste a screenshot with **Ctrl+V**.
3. The first time, click **📁 Choose picture folder …** and take a folder on your computer. The cockpit keeps the pictures there and loads them again later.

Without a folder the pictures are in this browser only. The folder works in Chrome and Edge. “Your own pictures” tells you more.

### Why are items not recognised that I stored with the freight elevator?

When you store items with the freight elevator, the game writes only a count to the log, not what you stored. So the cockpit cannot recognise the items. This is how they still get into the inventory:

- **Small items:** move them from your backpack into the station storage at a storage terminal.
- **Larger parts:** put them into an SCU container and drag them from there into the station storage one by one.
- **Parts that fit into no container** (for example VariPuck S3): enter them by hand under **Cargo → Inventory**.

If you take items out with the freight elevator, the cockpit notices. It knows their names once you pick them up from the elevator.

### Why are items not recognised that I stored by container?

It depends on how they get from the container into the storage:

- **Dragged one by one:** the cockpit recognises them.
- **All at once with the game's “take all”:** as far as we have seen, the cockpit does not recognise them.
- **Container only stored:** the game does not report that either. Open the container once at the storage terminal. The cockpit then offers you what you put in before for this storage.

Are items missing that you dragged one by one? Then check under **Cargo → Inventory**:

1. Is the matching turned on, and is the `StarCitizen` folder connected under **📡 Data sources**?
2. Is the kind of item selected? **Important only**, for example, leaves out food, medicine and magazines. Change that with **Change selection**.
3. Is the move older than your **zero point**? Then the cockpit no longer offers it.

### Why does “Sessions” show only the server's address and ID, but no shard name?

The game does not write the name you see when joining (for example “brave_intergalactic”) to the log. The log holds only the server's address and an ID such as `pub_euw1b_13165946_090`.

The names therefore come from a table that we put together from screenshots. If your shard is missing there, you see only the ID. It contains the game's build number: after a patch the old entries no longer match, and the table starts over.

### Why is my reputation with a faction not exact?

The reputation is an estimate. The log says which contract you completed, but not how much reputation it gave. The cockpit takes the amount from the game data. Differences come, for example, from:

- **Shared contracts:** how much reputation you get is not always the same. The cockpit works with a range.
- **Missing logs:** only what is in the logs read counts. Contracts you flew on another PC are missing.
- **Two ladders:** some organisations have two bars below each other in the mobiGlas. You align each one on its own.

To put it right: under **Pilot → Reputation**, take rank and bar from the mobiGlas again, by hand or with **Align from screenshots …**. From the second alignment on, the cockpit can learn how much reputation a contract really gives there.

### I play with the same account on several PCs. What do I need to know?

The cockpit has no account and does not sync between PCs by itself. Every PC has its own cockpit data and its own game logs.

- **Take everything along:** on the first PC click **Backup …** and **Save backup**, on the second **Load backup …**. That replaces the state on the second PC; nothing is merged. So always continue with the newest state.
- **Cargo and inventory only:** under **Cargo**, use **Storage …** to put a file into a folder both PCs can see, for example in OneDrive. On the second PC choose **Open existing file …**. This works in Chrome and Edge. Do not have the cockpit open on both PCs at the same time.
- **Matching with the log:** each PC recognises only what you played on it. Take over purchases and moves there before you switch.
- **Reputation:** align it with the mobiGlas again after switching. Contracts from the other PC are not in the logs.
- **Set up on each PC:** the `StarCitizen` folder under **📡 Data sources** and the balance recorder.
- **Your own pictures:** they are not in the backup. Keep the picture folder where both PCs can see it, or copy it.

### What does streamer mode hide?

Click **🎥 Streamer mode** in the sidebar. It applies to the whole cockpit. It replaces server address, shard, player names, PC and Windows name and ids with “hidden” or placeholders such as ‹name›. This also applies when you copy a line from the Game.log.

- **Still visible:** region, last place, ship and balance.
- **Names of other players** are recognised only where the log marks them as player names. Take a quick look before you show the Game.log on air.
- **The files stay unchanged.** Anyone who gets your `Game.log` sees everything.
- The choice applies per browser. In the offline package you switch it on once separately.

### Do I need an internet connection, and what for?

With the **offline package** (at the bottom of the sidebar) the cockpit starts without internet. Fleet, cargo, inventory, reminders, reputation and logs then work without a connection.

You need internet for:

- the **online version** and new versions,
- **current prices:** the online version is rebuilt every day, the offline package stays as it was when you downloaded it,
- the **guides**, the **external tools** and some pictures in the **Workshop**,
- the **text recognition** for screenshots and the **QR code** for the phone; the cockpit loads both on first use,
- the **fonts**. Without a connection the cockpit uses a font of your system.

Your logs, fleet, cargo and pictures stay on your computer. The cockpit does not send them.

## Overview

The overview is a board like the mobiGlas start page. At the top right, **Project on GitHub** leads to the cockpit's source code and versions.

- **At the top** are balance, profit today, profit this session and shard. They need the balance recording (Pilot → Sessions → balance recorder).
- **Balance changes** show the latest entries with their reason, such as “Buy 40 SCU Taranite · Samson”. Switched to **Trips** they show buy → sale per commodity with the profit. Trips work without the balance too, because they come from the log.
  - To the right, **▶ Measure from now** starts a measurement and **■ Stop measuring** ends it (in a narrow tile just “Start” and “Stop”). It is the same measurement as under Pilot → Sessions: below it you see since when it runs and how the balance has changed since, after stopping the result and **Discard**, which deletes the finished measurement (like “Discard measurement” under Pilot). The list of all entries of the measurement is under Pilot.
- **Ship** is the ship last used according to the game log, with its top view (if the component planner knows it), place and cargo per the ledger.
- **Session & trip** gives place, shard, duration, end, ships lost and the profit of the last trip.
- Everything about the session appears once you read your logs under **Pilot → Sessions**, or in the trade planner in the same browser.
- **Frequently asked questions** opens the answer with one click; the button at the top right opens them all.
- **External tools** leads to helpful sites by others: Aaron Halo calculator (scminer.rocks), Erkul and VerseGuide. They open in a new tab and are not part of the cockpit.
- **More** opens fleet, items, map and workshop.
- **📡 Data sources** (in the strip at the top) walks you through everything the overview needs from the game in three steps:
  - **① Balance recorder (Windows):** download button and the four steps: unzip, `Set_up_telemetry.bat`, restart the RSI Launcher from its notification area icon, start `Record_balance.bat` (answer **y** at the first start to turn on the autostart). The recorder needs Python 3.10 or newer, the cockpit itself does not. **New version:** if your recorder is outdated, the top of the overview shows a note with the download. Unzip the file, start `Update.bat` in it, done. **Later** hides it until the next version. The cockpit only recognises the version when the folder or the live state is connected and allowed. While no data arrive from the recorder, the strip shows **⬇ Set up the recorder …**. After that the step shrinks to “✓ The recorder delivers data”.
  - **② Connect the Star Citizen folder** (see below) and **③ Install as an app** (optional).
- For ②: click **📁 Choose folder …** and pick the `StarCitizen` folder (it holds `LIVE` and `SC-Cockpit`). The cockpit then reads the logs (every 30 s), the recorder's balance (every 15 s) and the live state (every 2.5 s) by itself, also when Pilot is not open. The overview then shows the ship you sit in with fuel, weapons and decoys, your **vitals** and the balance live.
  - After a browser start the box asks once with **🔓 Allow all**. If you choose **Allow on every visit** in the prompt, that goes away too.
  - **📲 Install as an app** (in the strip next to the data sources): according to Chrome an installed app keeps the permission for the folder and reads at once after every start. It opens in a window of its own with its own icon. If the browser offers it, **📲 Install now** is enough. Otherwise:
    1. **Chrome:** click the **Install** icon at the right end of the address bar (a screen with an arrow pointing down). If it is missing: menu **⋮** → **Cast, save, and share** → **Install page as app …**
       **Edge:** menu **…** (Settings and more) → **Apps** → **Install this site as an app**.
    2. Confirm **Install** in the prompt.
    3. In the app, once **📡 Data sources** → **🔓 Allow all**.
    Depending on the browser version the menu items are named slightly differently. Remove it via `chrome://apps` or `edge://apps`, right-click SC Cockpit. The offline copy cannot be installed, only the online version.
  - If the recorder writes elsewhere, connect balance or live state with **Pick file on its own …**. **Use the folder** switches back. After the game moved, choose **Other folder …**.
  - If Star Citizen is under `C:\Program Files`, Chrome blocks the folder. Then only the single files work, and the logs via Pilot → Sessions → **Load log folder …**.

1. **To do** groups the open reminders by place and gives the purchase total per place. That shows what you can get done at one station.
2. Tick it directly in the overview when something is done.
   The fields also show the cargo value and the best bulk route (Cargo), parts still to buy per ship (Fleet), the state of your blueprints and ready Wikelo trades (Workshop), and guides to your places.
3. Names are jump points (underlined): a **place name** opens the place in the cargo ledger, with cargo, reminders and note; a **ship name** opens the ship in the fleet (also place and ship of the last session, where they can be matched); the name of a **mission giver** shows it in the reputation tab.
4. **Fleet** shows swapped parts, cargo aboard and open reminders per ship. **Cargo** shows the total and the places holding the most.
5. **Last session** shows the last finished session that was read. For that you must have read your log folder once under "Sessions" in the trade planner.

## Map

1. **Map** in the sidebar shows per system where your cargo, items, ships and reminders are. The map is schematic, not to scale. Planets and moons come from the game data, their position on the starmap from screenshots.
2. A click on a planet opens the **planet view** with its moons and its places on the right; a place leads into the cargo ledger. A click on a moon shows its places. **← system** or Esc goes back to the overview.
3. **⛏ Resources:** in the planet view and in the list entry, ⛏ opens the planet's or moon's resources in a new tab: the resource map for Nyx I, the resource table for 25 places in Stanton and Pyro. For Aaron Halo, Glaciem Ring and Keeger Belt, ⛏ is in the belt's list entry. “no data” means there is none yet. The pages are online; without internet they do not open.
4. At the top you switch between Stanton, Pyro and Nyx.
5. **Bases on Nyx I:** since 0.50.1 the 36 bases with a freight elevator are on the map under Nyx I and under Cargo, from the game data. If a patch brings new bases, open a freight elevator there and read the log under **Pilot → Sessions** afterwards. The place is then added, marked “from the Game.log”.
6. **Belts, transit points, Lagrange points, gateways:** dotted rings are asteroid belts; a click on the name shows the description, transit points and places in it. Diamonds in the accent colour are transit points, small grey diamonds Lagrange points (L3 opposite, L4 60° ahead, L5 60° behind the planet). Their stations are listed under “Lagrange points of …”. Hexagons at the edge are gateways: their entry shows the station and **Open map of … →**.

## Reminders

1. Under **New reminder** on the right, write what you want to get done in the game, for example "fetch the Hull B at Area18", and click **Add** (or press Enter). If your fleet has ships, you can pick a **ship** for it below.
2. When something is done, tick it. The reminder moves to **Done**; there you can untick it again.
3. **✕** removes one of your own reminders. Right after that the message at the bottom offers **Undo**.
4. **Remove done ones** deletes all ticked reminders at once. It asks first and cannot be undone.

Reminders marked "automatic" come from the shopping list of a ship (see "Fleet and components"). They have no ✕: they disappear when the part drops out of the shopping list, or you tick them.

## Fleet and components

1. Open **Fleet** and click **Ships …** (the first time **Choose ships**). **View** opens a ship for a try, **+ Fleet** adds it to your fleet.
2. Click a card, for example a cooler, and pick another part on the right. With **Sort by** you order the choice by a value (default: the main value), by grade, class, price or name; the button next to it reverses the order. The choice applies per component type. The **shopping list** at the bottom fills with shop and price.
3. Below the shopping list, click **Take the shopping list over as reminders**. On the right one reminder per part appears, with count, ship, cheapest shop and price.
4. If you change the loadout afterwards, the open reminders follow by themselves. Ticked reminders stay, even if you remove the part again.
5. **Stop keeping reminders** ends this for the ship and takes its open reminders off the list.

**Crafted parts:** in the selection, set **Calculate with quality** to the quality of your material; 500 is normal, as bought. A click fits the part with that quality. **Quality levels** below a part shows all levels, the material per slot and what it does. Such parts appear under **To craft yourself** instead of on the shopping list, and their reminder is marked “craft”. This calculation uses the same quality in every material slot.

**Your crafted parts:** under **Cargo → Inventory** click **🛠 Crafted** at the part and type the green numbers the game shows at the bottom of the part. The cockpit works out the quality per material slot. The piece then appears at the very top of the component selection. A click assigns it to the slot; if it already sits in another ship, the planner asks before moving it. The inventory shows under **fitted in** where it is.

Reminders are kept for ships of your fleet only. Add a ship in preview with **+ add to my ships** first.

## Your own pictures

1. Click a ship's picture: in the **Overview** in the ship's panel or under **More → Fleet**, in **Fleet** on the ship shown or in the list under **⚙ Ships …** (there also for ships without a component planner). For the **External tools** the **🖼** button on the tile opens the dialog.
2. **Choose picture …**, drop a picture or paste a screenshot with **Ctrl+V**. A new picture replaces the old one.
3. The first time: **📁 Choose picture folder …** and take a folder on your computer, for example under Pictures. The cockpit keeps one file per picture there (`Schiff_Argo MOLE__mole.jpg`). Without a folder the pictures are in this browser only. **Other folder …** changes it at any time; the pictures are written there too.

- The pictures appear by themselves every time you open the cockpit. If the browser asks for the folder again after a restart, click **🔓 Allow folder** in the dialog; that is only needed to write and compare.
- In the offline copy, another browser or on a second computer choose the same folder (or a copy of it) and the pictures are there.
- A picture belongs to that one ship. Other ships of the same model without their own picture use it too.
- For some ships the cockpit brings a **default picture** (Vanguard Warden, Arrow, Asgard, MOLE Teach's Special, Clipper, Cutlass Red, Hull B). It shows as long as you have no picture of your own for that model; a picture of your own replaces it. Default pictures are not in the picture folder and do not go into the ZIP file.
- **Remove own picture** deletes only the cockpit's copy, also in the picture folder. Your original file stays. The cockpit scales pictures down to 1280 pixels at most.
- The folder works in Chrome and Edge. In other browsers the pictures stay in the browser. Nothing is sent anywhere.
- **Passing them on:** **⬇ Download all own pictures** in the dialog puts all pictures in one ZIP file (`SC_Cockpit_Bilder_<date>.zip`), with short instructions. This works without a picture folder and in any browser too.
- **Taking them over:** the recipient clicks **⬆ Take over pictures from ZIP …** in the dialog and chooses the file or drops it into the dialog, in any browser. With a picture folder (Chrome, Edge) they can unpack it there instead. Their ships of the same model without a picture of their own then show the pictures. A picture of their own that is newer stays.

## Cargo and reminders at their place

1. Open **Cargo**. On the left are your ships with cargo space, on the right the places, in the middle the selected place or ship.
2. Pick a place. **To do here** lists the open reminders for this place, for example a purchase reminder from the fleet with ship, shop and price. Tick it when it is done.
3. Under **New reminder for this place** you add your own reminder tied to this place. For a ship the field is called **New reminder for this ship**.
4. Places and ships with open reminders carry **☑ n reminders** in the lists. The filter **with cargo or a note only** includes them.
5. Below that is the **Notes** field for free text, as before.

You book cargo as in the trade planner: **+ Book cargo in**, click or drag a post to move it. The sub-tabs **Routes & commodities** and **Screenshot reader** next to it work like the existing pages; their own manual is there under "Manual + How-To". **To the phone …** packs ships, cargo and notes as a QR code and link: scan it with the phone camera, the cockpit opens there under "Cargo" and takes the state over (it asks first if something is already there). The reputation under "Pilot" has the same button.

## Inventory and matching with the Game.log

1. Open **Cargo** and there the **Inventory** tab. You enter items by hand or take them over from the game.
2. To take them over, the `StarCitizen` folder must be connected under **📡 Data sources** (step ②, see "Overview"). Then click **Turn on** in the inventory. Under **📒 Recognised in the log** purchases, store-ins and store-outs appear. You take them over one by one or all at once, with **take over automatically** even without a click.
3. **Change selection** sets what is watched: **Everything**, **Important only** (without food & drink, medicine, magazines, grenades and hacking chips) or your own selection by kind. With **Always watch Wikelo items**, ingredients of Wikelo recipes come even when their kind is off.
4. If you do not want to tick older rows one by one, **⏱ Set zero point …** sets a point in time (default: now). The inventory no longer offers what lies before it, without taking it over. **Take back zero point** brings it back. If the matching is still off, **Turn on from now (skip older)** turns it on with the zero point "now" right away.
5. **🗑 Inventory: delete all …** empties the whole inventory; in the ledger **🗑 Cargo: delete all …** empties all cargo. A dialog asks first. **↶ Undo** brings everything back while the page stays open. Back up first with **Export JSON** or the **Backup**.

## Pilot: reputation, sessions and Game.log

1. Open **Pilot**. At the top you switch between **Reputation**, **Sessions** and **Game.log**.
2. **Load log folder …** reads `Game.log` and `logbackups` from your Star Citizen folder (LIVE or PTU). The files stay on your computer.
3. **Reputation:** align rank and bar from the mobiGlas once per organisation, by hand or with **Align screenshots …**. After that the tab adds the completed missions from the logs and estimates the state.
4. **Sessions:** shows shard, last place, ship and whether the game crashed, per session. A click on the place opens it in the cargo ledger.
5. **Game.log:** shows the content of the game logs. Search in it, filter by errors and category, and follow it live if you like (with a remembered folder). **🎥 Streamer mode** hides server and names here and in the sessions.
6. The **Overview** then shows the reputation (favourites first, then whoever is closest to the next rank) and the last session read.

The detailed manual for reputation, sessions and Game.log is in the trade planner under "Manual + How-To"; the tabs are the same.

## Workshop: blueprints and Wikelo

1. Open **Workshop**. At the top you switch between **Blueprints**, **Blueprint Tracker** and **Wikelo**.
2. **Blueprints:** search the catalogue, add blueprints with **+** and enter under "Available resources" what you already have. The procurement list shows what is missing.
3. **Blueprint Tracker:** shows which mission can give which blueprint. With **"☆ I want this"** you keep a blueprint and every mission that gives it; in the **"My list"** tab you tick them off, by hand or with **"📜 Read Game.log"**. The log folder is the same as in the Pilot area. Once missions are kept, the **Overview** shows the line **🎯 Blueprint Tracker** in the Workshop panel, with a jump here.
4. **Wikelo:** enter your stock; the offers sort by how much you still lack.
5. Each tool has its own row with **Manual + How-To** and **What's new?**. That is where its detailed manual is.
6. Language and light/dark are set in the cockpit; all three follow.

## Guides

1. Open **Guides**. The cards are grouped by topic.
2. A click on a guide opens it here. **← All guides** leads back to the index, **In a new tab ↗** opens the guide on its own, for example to print it.
3. Flyers and PDFs open in a new tab.

The guides need an internet connection, even when you start the cockpit from the offline package.

## Data, backup and offline use

### Shared data

- Online the cockpit and the existing tools share one address. That is why the cockpit sees your fleet and the cargo ledger of the trade planner without any transfer.
- The cargo ledger is the same as in the trade planner. What you book here is there, and the other way round. If it is open in two tabs, each takes over the other's state as soon as that one saves.
- Online the cockpit shares fleet and loadouts with the ship purchase planner: what you built there is here, and the other way round.
- Reminders, language and light/dark are stored by the cockpit itself.
- If you clear your browser's site data, this data is gone as well. A **backup** keeps it as a file.

### Backup

1. Click **Backup …** at the bottom of the sidebar (on phones and tablets under **Settings**). The dialog shows what is in this browser now.
2. **Save backup** puts a file `SC_Cockpit_Sicherung_….json` into your download folder.
3. To carry your data along, open the cockpit at the other place (offline package, second computer, another browser), click **Backup …** and **Load backup …** and pick the file.
4. The dialog compares what is in the browser now with what is in the file. Differences are highlighted.
5. **Take over this state** replaces the state in all areas with the file. What the file does not contain is empty afterwards. Close other tabs with the cockpit or the planners first.
6. After loading, the same dialog offers **Restore the state before the import**. That is one way back for the last import.

### Backup folder and automatic backup per server (Chrome, Edge)

1. In the **Backup …** dialog, **📁 Choose backup folder …** sets a fixed folder, for example in OneDrive. You can change it at any time with **Choose another folder …**.
2. **💾 Back up to the folder** then writes `SC_Cockpit_Sicherung.json` (always the newest) and a copy with a time stamp under `Verlauf` (the last 20 are kept). **⬇ Download as a file** still works.
3. Two switches, both off until you turn them on. They need the Star Citizen folder under **📡 Data sources**, because the cockpit finds joining and leaving in the `Game.log`:
   - **When joining a server, load the latest backup:** if the backup in the folder is newer and you changed nothing here since the last load or save, the cockpit loads it without asking. If you changed something here as well, it asks: **Take over this state** (your state here is saved first under `Verlauf` as `SC_Cockpit_Stand_vor_Laden_….json`) or **Keep my state**.
   - **Back up when a session ends:** 5 minutes after leaving a server unless you join again (so a server switch does not back up), at once when the game is closed or crashes. Without a change since the last backup no new file is written. If the folder holds a newer backup from elsewhere (second computer), the cockpit does not write over it: your state goes under `Verlauf` as `SC_Cockpit_Stand_hier_….json`, and the dialog asks which state you want. The same holds for **💾 Back up to the folder**. If saving fails (folder locked, file unreadable), the cockpit keeps trying and tells you.
4. The automatic runs while the cockpit is open and notices an event within about a minute (later in a hidden tab). What it missed it does the next time you open the cockpit.
5. After a browser restart the browser asks once for the folder: **🔓 Allow folder** in the dialog or **🔓 Allow all** under **📡 Data sources**.

Not in the backup: your own pictures (they are in your picture folder, see "Your own pictures"), price data and sessions read (you load those again) and language and light/dark.

### Offline use

1. Click **Offline package** at the bottom of the sidebar and unpack the ZIP file.
2. In the `SC_Cockpit` folder, open `SC_Cockpit.html` with a double click. The `bereiche` folder must stay next to it.
3. The offline copy has its own data. It does not see the data of the online version. With the **backup** you carry your state across (see "Backup").

## Sources

The cockpit uses data from [star-head.de](https://star-head.de) (commodities, prices, blueprints), [UEX](https://uexcorp.space) (ships, cargo, prices), the [Star Citizen Wiki API](https://api.star-citizen.wiki) (components, item prices, locations), [seeknd](https://seeknd.github.io/Wikelo/) (Wikelo) and Star Citizen's game data (reputation, blueprint origin, items). Images come from the [Star Citizen Wiki](https://starcitizen.tools); images and game content © CIG. The full list including libraries and fonts is in [QUELLEN.md](https://github.com/Jaegerfeld/sc-cockpit/blob/main/QUELLEN.md).

This site is not endorsed by or affiliated with the Cloud Imperium or Roberts Space Industries group of companies. All game content and materials are copyright Cloud Imperium Rights LLC and Cloud Imperium Rights Ltd. Star Citizen®, Squadron 42®, Roberts Space Industries®, and Cloud Imperium® are registered trademarks of Cloud Imperium Rights LLC. All rights reserved.
