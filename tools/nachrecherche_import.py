"""Übernimmt die Nachrecherche 1945–2026 (daten/nachrecherche_1945_2026.csv) in docs/faelle.json.

Aufruf:
    python3 tools/nachrecherche_import.py [--write]

Quellen der CSV (Stand 10.12.2026):
- Bundestag, Kleine Anfrage PDS/Linke Liste Drs. 12/2086 (Fallliste Aug. 1991 bis Jan. 1992 nach
  Presseauswertung der Fragesteller, gekennzeichnet als „Kleine Anfrage (Presseauswertung)“)
- Antworten der Bundesregierung (Drs. 9/1538, 12/4442, 12/5679, 12/8572, 12/8586, 13/3767,
  13/6941, 13/6942, 13/9989, 13/9993, 14/7003, 19/22142)
- Studien und Archivauswertungen zu DDR und alter Bundesrepublik (Waibel, IDZ Jena,
  Amadeu Antonio Stiftung, bpb) sowie einzelne Presse- und Nachschlagequellen

Regeln:
- Nur Einträge mit vollem Datum und einer Gemeinde des Gemeindeverzeichnisses (Gebietsstand 2025);
  Fälle vor 1990 werden der heutigen Gemeinde zugeordnet.
- Ortsteile stehen im Feld „ort“, Straßennamen werden entfernt.
- Abgleich mit dem Bestand: gleiche Gemeinde und gleiches Datum mit ähnlicher Beschreibung oder
  gleicher Kategorie gilt als vorhanden; Todesopfer und Verdachtsfälle zusätzlich ±14 Tage (Tat- und Sterbedatum weichen ab) in derselben Gemeinde.
"""
import csv, json, os, re, sys, datetime, difflib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAELLE = os.path.join(ROOT, "docs", "faelle.json")
GEM = os.path.join(ROOT, "docs", "gemeinden.geojson")
CSV = os.path.join(ROOT, "daten", "nachrecherche_1945_2026.csv")
STREET = re.compile(r"[\w\-äöüß\.]*(straße|strasse|str\.|allee|gasse|chaussee)\b", re.I)


def gazetteer():
    by = {}
    for f in json.load(open(GEM, encoding="utf-8"))["features"]:
        p = f["properties"]
        by.setdefault(p["name"], []).append(p)
    return by


def resolve(by, name):
    want = None
    if "@" in name:
        name, want = name.split("@", 1)
    cands = by.get(name, [])
    if want:
        cands = [p for p in cands if p["land"] == want or p["ags"] == want]
    if not cands:
        return None
    return max(cands, key=lambda p: p.get("ewz") or 0)


def main(write):
    by = gazetteer()
    faelle = json.load(open(FAELLE, encoding="utf-8"))
    idx = {}
    for r in faelle:
        idx.setdefault(r["ags"], []).append(r)
    nmax = max(int(r["id"].split("-")[1]) for r in faelle)
    neu, dup, fehlt = [], [], []
    for z in csv.DictReader(open(CSV, encoding="utf-8"), delimiter=";"):
        p = resolve(by, z["gemeinde"])
        if not p:
            fehlt.append(z["gemeinde"])
            continue
        d = datetime.date.fromisoformat(z["datum"])
        text = STREET.sub("[Straßenname entfernt]", z["beschreibung"])
        treffer = None
        for r in [n for n in neu if n["ags"] == p["ags"] and n["date"] == z["datum"]]:
            if difflib.SequenceMatcher(None, r["beschreibung"], text).ratio() > 0.9:
                treffer = r
                break
        for r in ([] if treffer else idx.get(p["ags"], [])):
            rd = datetime.date.fromisoformat(r["date"])
            if rd == d and (r["kategorie"] == z["kategorie"] or
                            difflib.SequenceMatcher(None, r["beschreibung"], text).ratio() > 0.5):
                treffer = r
            elif z["kategorie"] in ("Todesopfer", "Verdachtsfall") and r["kategorie"] == "Todesopfer" and abs((rd - d).days) <= 14:
                treffer = r
            if treffer:
                break
        if treffer:
            dup.append((z["datum"], p["name"], treffer["id"]))
            continue
        nmax += 1
        ort = (z["ortsteil"] + ", " + p["name"]) if z["ortsteil"] else p["name"]
        neu.append({"id": "CRG-%05d" % nmax, "date": z["datum"], "state": p["land"], "ags": p["ags"],
                    "gemeinde": p["name"], "ort": ort, "kategorie": z["kategorie"], "beschreibung": text,
                    "quelle": z["quelle"], "quellentyp": z["quellentyp"], "drucksache": z["drucksache"],
                    "urls": z["urls"]})
    print("neu:", len(neu), "| bereits vorhanden:", len(dup), "| ohne Gemeinde:", len(fehlt), fehlt)
    for x in dup:
        print("  vorhanden", *x)
    if write:
        faelle.extend(neu)
        faelle.sort(key=lambda r: (r["date"], r["id"]))
        json.dump(faelle, open(FAELLE, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
        print("geschrieben:", len(faelle))
    return neu


if __name__ == "__main__":
    main("--write" in sys.argv)
