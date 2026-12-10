"""Arbeitslose (Bundesagentur für Arbeit) je Kreis, Jahresdurchschnitt, in docs/statistik.json.

Quelle: Regionalstatistik, Tabelle 13211-02-05-4 (Arbeitslose nach ausgewählten Personengruppen sowie
Arbeitslosenquoten, Jahresdurchschnitt, Kreise und kreisfreie Städte), Stand 10.12.2026,
Datenlizenz Deutschland – Namensnennung 2.0. Datei: daten/quellen/13211-02-05-4_2025.csv (UTF-8).
Berlin und Hamburg aus der Landeszeile. Jede Gemeinde erhält den Wert ihres Kreises (AGS-Stellen 1–5), wie bei den Straftaten.
Quote: bezogen auf alle zivilen Erwerbspersonen. Aufruf: python3 tools/arbeitslose_import.py"""
import csv, json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "daten", "quellen", "13211-02-05-4_2025.csv")
STAT = os.path.join(ROOT, "docs", "statistik.json")
GEO = os.path.join(ROOT, "docs", "gemeinden.geojson")
num = lambda v: float(v.replace(",", ".")) if v and v.strip() not in ("-", ".", "x", "...") else None
kreise = {}
for r in csv.reader(open(SRC, encoding="utf-8"), delimiter=";"):
    if len(r) > 12 and r[0] == "2025" and r[1] in ("02", "11"):
        r = r[:1] + [r[1] + "000"] + r[2:]
    if len(r) > 12 and r[0] == "2025" and len(r[1]) == 5 and r[1].isdigit():
        a_ = num(r[3])
        if a_ is None: continue
        kreise[r[1]] = {"abs": int(a_), "quote": num(r[11]), "kreis": r[2].strip().split(",")[0], "jahr": 2025, "ebene": "Kreis"}
s = json.load(open(STAT, encoding="utf-8"))
ok = fehlt = 0
miss = set()
for f in json.load(open(GEO, encoding="utf-8"))["features"]:
    a = f["properties"]["ags"]
    k = kreise.get(a[:5])
    if k and k["abs"] is not None:
        s.setdefault(a, {})["arbeitslose"] = k
        ok += 1
    else:
        fehlt += 1; miss.add(a[:5])
json.dump(s, open(STAT, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("Kreise:", len(kreise), "| Gemeinden mit Wert:", ok, "| ohne:", fehlt, sorted(miss)[:20])
