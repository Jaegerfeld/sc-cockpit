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
#   Mond. Dazu je System die Asteroidengürtel (Ringe am Stern bzw. eigene
#   Datensätze wie GlaciemRing, Namen und Beschreibung aus global.ini, deutsch
#   und englisch), die Transitpunkte (TransitPoint_*), die Lagrange-Punkte
#   (StantonN_L1 … L5, PyroN_L1 … L5) mit ihrem Planeten und die Zahl der
#   QV Breaker Stations; Ringe um Monde (Yela). Positionen und Winkel stehen
#   nicht in diesen Datensätzen; sie bleiben in KARTE_LAGE (cockpit_bauen.py)
#   nach Screenshots.
#   dcb.py und p4k.py sind Kopien aus StarCitizen-Handels-Planer/werkzeuge/
#   spieldaten (byte-gleich halten).
#
#   Aufruf (bei jedem neuen Patch einmal, dann karte_spiel.json committen):
#     py werkzeuge/spieldaten/karte_bauen.py --patch 4.10.3 --p4k "F:\...\StarCitizen\LIVE\Data.p4k"
#     py werkzeuge/spieldaten/karte_bauen.py --patch 4.10.3 --ordner "E:\ssc data\_claude_extrakt"
#       (Ordner mit Game2.dcb, global_en.ini und global_de.ini)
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
#: All star map records of the playable universe; belts, transit points and the QV Breaker Stations of
#: Nyx lie directly in this folder, not under system/.
PU_DIR = "libs/foundry/records/starmap/pu/"


def ini(text: str) -> dict[str, str]:
    """Key (lower case, without @) -> value of a global.ini."""
    out = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip().lower()] = v.strip()
    return out


def star_objects(db, folder: str = SYSTEM_DIR) -> dict[str, dict]:
    """Star map objects below ``folder``: record name -> fields name, icon, parent, number of asteroid rings."""
    out = {}
    for r in db.records():
        if r["sname"] != "StarMapObject" or folder not in r["file"]:
            continue
        o = db.read(r["struct"], r["inst"], depth=1)
        parent = o.get("parent")
        rings = o.get("asteroidRings")
        out[r["name"].split(".", 1)[1]] = {"key": o.get("name") or "", "icon": o.get("navIcon"),
                                          "parent": parent[1] if isinstance(parent, tuple) else None,
                                          "rings": rings[2] if isinstance(rings, tuple) and len(rings) > 2 else 0}
    return out


#: Asteroid belts: (system, record that proves the belt, global.ini key of name and description).
#: The Aaron Halo is the asteroid ring of the star Stanton (no own record); the Nyx belts have own
#: records without a name of their own, so the names come from these keys.
BELTS = [("Stanton", "StantonStar", "aaronhalo"), ("Nyx", "GlaciemRing", "nyx_asteroidbelt1"),
         ("Nyx", "KeegerBelt", "nyx_asteroidbelt2")]
#: Rings around moons: record -> name. The game data has no name key for them; "Yela Ring" is the name
#: the game uses in its mining compendium (global.ini, Journal_General_Mining_Compendium_Content).
MOON_RINGS = {"Stanton2c": "Yela Ring"}


def extras(objs: dict[str, dict], en: dict[str, str], de: dict[str, str], label, parent) -> dict:
    """Belts, transit points, Lagrange points, QV Breaker Stations and moon rings per system.

    Returns:
        ``{system: {"guertel": [{"n", "d": {"de", "en"}}], "transit": [{"n", "d"}],
        "lagrange": [{"n", "pl", "l"}], "qv_breaker": int, "ringe": {moon: name}}}``.
    """
    def desc(key: str) -> dict:
        clean = lambda t: (t or "").replace("\\n", " ").strip()
        return {"de": clean(de.get(key + "_desc")), "en": clean(en.get(key + "_desc"))}

    star_of = {r: label(r) for r, o in objs.items() if o["icon"] == "Star"}
    out: dict = {}
    sys_of = lambda rec: star_of.get(parent(rec))
    for system, rec, key in BELTS:
        if rec in objs and (rec not in star_of or objs[rec]["rings"]) and en.get(key):
            out.setdefault(system, {}).setdefault("guertel", []).append({"n": en[key], "d": desc(key)})
    for rec in sorted(r for r in objs if r.startswith("TransitPoint_")):
        s = sys_of(rec)
        if s:
            k = objs[rec]["key"].lstrip("@").lower()
            dk = k.rsplit("_", 1)[0] + "_gen"
            out.setdefault(s, {}).setdefault("transit", []).append({"n": en.get(k, rec), "d": desc(dk)})
    for rec in sorted(objs):
        m = re.fullmatch(r"([A-Za-z]+\d+)_L(\d)", rec)
        s = sys_of(rec)
        if m and s and m.group(1) in objs:
            out.setdefault(s, {}).setdefault("lagrange", []).append(
                {"n": label(rec), "pl": label(m.group(1)), "l": int(m.group(2))})
    for rec in objs:
        if re.fullmatch(r"AsteroidClusterBase_Nyx_Rockcracker_\d+", rec) and sys_of(rec):
            e = out.setdefault(sys_of(rec), {})
            e["qv_breaker"] = e.get("qv_breaker", 0) + 1
    for rec, name in MOON_RINGS.items():
        if rec in objs and objs[rec]["rings"]:
            pl = parent(rec)
            s = sys_of(pl) if pl else None
            if s:
                out.setdefault(s, {}).setdefault("ringe", {})[label(rec)] = name
    return out


def build(objs: dict[str, dict], names: dict[str, str], guid_name: dict[str, str], de: dict[str, str] | None = None,
          objs_pu: dict[str, dict] | None = None) -> dict:
    """Systems with planets in order, their moons and bodies at the star.

    Args:
        objs: Result of :func:`star_objects`.
        names: English global.ini.
        guid_name: Record GUID -> record name (short), to resolve ``parent``.
        de: German global.ini, for descriptions.
        objs_pu: :func:`star_objects` of the whole universe folder, for belts, transit points and more.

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
    all_objs = {**(objs_pu or {}), **objs}
    lbl = lambda rec: names.get(all_objs[rec]["key"].lstrip("@").lower()) or rec
    par = lambda rec: (lambda p: guid_name.get(p, p.split(".", 1)[1] if p and "." in p else p))(all_objs[rec]["parent"])
    for system, e in extras(all_objs, names, de or {}, lbl, par).items():
        if system in out:
            out[system].update(e)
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
        de_p = a.ordner / "global_de.ini"
        de_t = de_p.read_text(encoding="utf-8-sig", errors="replace") if de_p.exists() else ""
    elif a.p4k:
        import p4k
        got = p4k.get(a.p4k, ["Data\\Game2.dcb", "Data\\Localization\\english\\global.ini",
                              "Data\\Localization\\german_(germany)\\global.ini"])
        dcb_bytes = got["Data\\Game2.dcb"]
        en_t = got["Data\\Localization\\english\\global.ini"].decode("utf-8-sig", "replace")
        de_t = (got.get("Data\\Localization\\german_(germany)\\global.ini") or b"").decode("utf-8-sig", "replace")
    else:
        ap.error("--p4k oder --ordner angeben")
    db = dcbmod.DCB(dcb_bytes)
    objs = star_objects(db)
    guid_name = {r["guid"]: r["name"].split(".", 1)[1] for r in db.records() if r["sname"] == "StarMapObject"}
    systems = build(objs, ini(en_t), guid_name, ini(de_t), star_objects(db, PU_DIR))
    out = {"patch": a.patch, "stand": date.today().isoformat(),
           "quelle": "Spieldaten von Star Citizen (StarMapObject in Game2.dcb, Namen aus global.ini)",
           "systeme": systems}
    a.aus.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for s, e in systems.items():
        print(f"{s}: " + " · ".join(f"{p['n']} ({len(p['monde'])})" for p in e["planeten"])
              + (f" · am Stern: {', '.join(e['stern'])}" if e["stern"] else ""))
        print(f"   Gürtel: {', '.join(g['n'] for g in e.get('guertel', [])) or '–'} · Transitpunkte: {len(e.get('transit', []))}"
              f" · Lagrange-Punkte: {len(e.get('lagrange', []))} · QV Breaker: {e.get('qv_breaker', 0)} · Ringe: {e.get('ringe', {})}")
    print(f"Geschrieben: {a.aus}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
