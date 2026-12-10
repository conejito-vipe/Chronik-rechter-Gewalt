"""Ordnet Zensus-2022-Werte von Gemeinden, die bis 2025 aufgelöst wurden, der aufnehmenden Gemeinde zu (Stand 31.12.2025).

Quellen der Zuordnung: Destatis, Gebietsänderungen 2023, 2024 und 01-02/2025 (Änderungsart 1, Auflösung),
BBSR, Umsteigeschlüssel Gemeinden 2022 auf 2023. Absolute Werte werden addiert, Anteile neu berechnet
(Nenner = absoluter Wert / Anteil). Gemeinden, die auf mehrere Gemeinden aufgeteilt wurden (Dünwald, Anrode,
Rodeberg) und 07232096 (ohne Eintrag in den Änderungslisten) werden nicht zugeordnet.
Aufruf: python3 tools/zensus_fusionen.py"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "docs", "statistik.json")
MAP = {"01059101": "01059126", "01059141": "01059126", "06635005": "06635001", "07232089": "07232503",
       "13071114": "13071043", "14522450": "14522275", "14522620": "14522275", "16061049": "16061045",
       "16061007": "16061119", "16061065": "16061119", "16061067": "16061119", "16061068": "16061119",
       "16061084": "16061119", "16061091": "16061119", "16061096": "16061119", "16061097": "16061119",
       "16064072": "16064071", "16064058": "16064076", "16066073": "16066042", "16067036": "16067092",
       "16068043": "16068064", "16076004": "16076094", "16076084": "16076094", "16076026": "16076003"}
GROUPS = [("maenner", "frauen"), ("deutsche", "auslaender")]

def denom(v):
    return v["abs"] / v["pct"] * 100 if v.get("pct") else None

s = json.load(open(P, encoding="utf-8"))
n = 0
for alt, neu in MAP.items():
    a = s.get(alt)
    if not a:
        continue
    b = s.setdefault(neu, {})
    for grp in GROUPS:
        if not all(k in a for k in grp):
            continue
        if all(k in b for k in grp):
            tot = (denom(b[grp[0]]) or 0) + (denom(a[grp[0]]) or 0)
            for k in grp:
                b[k]["abs"] += a[k]["abs"]
                b[k]["pct"] = round(b[k]["abs"] / tot * 100, 1) if tot else None
        else:
            for k in grp:
                b[k] = dict(a[k])
    for k in ("bildung", "erwerb"):
        if k in a and k not in b:
            b[k] = a[k]
    del s[alt]
    n += 1
json.dump(s, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("zugeordnet:", n)
