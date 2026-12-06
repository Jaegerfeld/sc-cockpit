# =============================================================================
# Autor:          Robert Seebauer
# Repository:     https://github.com/Jaegerfeld/sc-cockpit
# KI-Unterstützung: Erstellt mit Unterstützung von Claude (Anthropic)
# Erstellt:       07.12.2026
# Lizenz:         BSD-3-Clause (siehe LICENSE)
#
# Fachliche Funktion:
#   Baut karte_spiel.json für die Karte des Cockpits aus den Spieldaten von
#   Star Citizen: je System die Planeten in der Reihenfolge vom Stern aus, je
#   Planet seine Monde, dazu Körper direkt am Stern (Nyx: Delamar). Quelle sind
#   die StarMapObject-Datensätze in Game2.dcb (libs/foundry/records/starmap/pu/
#   system/…): Der Datensatzname trägt die Reihenfolge (Stanton1 … Stanton4,
#   Monde Stanton1a …), navIcon die Art, parent das Elternobjekt; die Namen
#   kommen aus global.ini (englisch, wie UEX). Ein Planet, dessen Elternobjekt
#   ein Planet ist (Pyro IV unter Pyro V), zählt wie auf der Sternenkarte als
#   Mond. Positionen und Winkel stehen nicht in diesen Datensätzen; sie bleiben
#   in KARTE_LAGE (cockpit_bauen.py) nach Screenshots.
#   dcb.py und p4k.py sind Kopien aus StarCitizen-Handels-Planer/werkzeuge/
#   spieldaten (byte-gleich halten).
#
#   Aufruf (bei jedem neuen Patch einmal, dann karte_spiel.json committen):
#     py werkzeuge/spieldaten/karte_bauen.py --patch 4.10.3 --p4k "F:\...\StarCitizen\LIVE\Data.p4k"
#     py werkzeuge/spieldaten/karte_bauen.py --patch 4.10.3 --ordner "E:\ssc data\_claude_extrakt"
#       (Ordner mit Game2.dcb und global_en.ini)
#
#   Benötigt: Python 3.14+ (für die p4k).
# =============================================================================
"""Build karte_spiel.json (planet order and moons per system) from Star Citizen's game data."""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / "karte_spiel.json"
sys.path.insert(0, str(HERE))
import dcb as dcbmod  # noqa: E402

#: Star map records of the playable universe.
SYSTEM_DIR = "libs/foundry/records/starmap/pu/system/"


def ini(text: str) -> dict[str, str]:
    """Key (lower case, without @) -> value of a global.ini."""
    out = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip().lower()] = v.strip()
    return out


def star_objects(db) -> dict[str, dict]:
    """Star map objects of the playable systems: record name -> fields name, icon, parent."""
    out = {}
    for r in db.records():
        if r["sname"] != "StarMapObject" or SYSTEM_DIR not in r["file"]:
            continue
        o = db.read(r["struct"], r["inst"], depth=1)
        parent = o.get("parent")
        out[r["name"].split(".", 1)[1]] = {"key": o.get("name") or "", "icon": o.get("navIcon"),
                                          "parent": parent[1] if isinstance(parent, tuple) else None}
    return out


def build(objs: dict[str, dict], names: dict[str, str], guid_name: dict[str, str]) -> dict:
    """Systems with planets in order, their moons and bodies at the star.

    Args:
        objs: Result of :func:`star_objects`.
        names: English global.ini.
        guid_name: Record GUID -> record name (short), to resolve ``parent``.

    Returns:
        ``{system: {"planeten": [{"n", "monde"}], "stern": [names]}}``.
    """
    def label(rec: str) -> str:
        return names.get(objs[rec]["key"].lstrip("@").lower()) or rec

    def parent(rec: str) -> str | None:
        p = objs[rec]["parent"]
        return guid_name.get(p, p.split(".", 1)[1] if p and "." in p else p)

    def order(rec: str) -> tuple:
        m = re.search(r"(\d+)([a-z]?)$", rec)
        return (int(m.group(1)), m.group(2)) if m else (99, rec)

    out = {}
    for star in sorted(r for r, o in objs.items() if o["icon"] == "Star"):
        system = label(star)
        kids = [r for r in objs if parent(r) == star]
        planets = sorted((r for r in kids if objs[r]["icon"] == "Planet"), key=order)
        entry = {"planeten": [], "stern": sorted(label(r) for r in kids if objs[r]["icon"] == "Moon")}
        for p in planets:
            moons = sorted((r for r in objs if parent(r) == p and objs[r]["icon"] in ("Moon", "Planet")), key=order)
            entry["planeten"].append({"n": label(p), "monde": [label(m) for m in moons]})
        out[system] = entry
    return out


def main(argv: list[str]) -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(errors="replace")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--patch", required=True, help="Spielstand, z. B. 4.10.3")
    ap.add_argument("--p4k", type=Path, help="Data.p4k von Star Citizen (LIVE)")
    ap.add_argument("--ordner", type=Path, help="Ordner mit Game2.dcb und global_en.ini")
    ap.add_argument("--aus", type=Path, default=OUT, help="Zieldatei (Standard: karte_spiel.json)")
    a = ap.parse_args(argv)
    if a.ordner:
        dcb_bytes = (a.ordner / "Game2.dcb").read_bytes()
        en_t = (a.ordner / "global_en.ini").read_text(encoding="utf-8-sig", errors="replace")
    elif a.p4k:
        import p4k
        got = p4k.get(a.p4k, ["Data\\Game2.dcb", "Data\\Localization\\english\\global.ini"])
        dcb_bytes = got["Data\\Game2.dcb"]
        en_t = got["Data\\Localization\\english\\global.ini"].decode("utf-8-sig", "replace")
    else:
        ap.error("--p4k oder --ordner angeben")
    db = dcbmod.DCB(dcb_bytes)
    objs = star_objects(db)
    guid_name = {r["guid"]: r["name"].split(".", 1)[1] for r in db.records() if r["sname"] == "StarMapObject"}
    systems = build(objs, ini(en_t), guid_name)
    out = {"patch": a.patch, "stand": date.today().isoformat(),
           "quelle": "Spieldaten von Star Citizen (StarMapObject in Game2.dcb, Namen aus global.ini)",
           "systeme": systems}
    a.aus.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s, e in systems.items():
        print(f"{s}: " + " · ".join(f"{p['n']} ({len(p['monde'])})" for p in e["planeten"])
              + (f" · am Stern: {', '.join(e['stern'])}" if e["stern"] else ""))
    print(f"Geschrieben: {a.aus}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
