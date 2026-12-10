"""Dublettenprüfung auf dem Datenstand 10.12.2026.

Als Dublette gilt: gleiche Gemeinde, gleiches Datum, gleicher Beschreibungstext (ohne Satzzeichen und
Groß-/Kleinschreibung). Todesopfer sind ausgenommen (je Person ein Eintrag). Der Eintrag mit der kleinsten
Nummer bleibt; Links der übrigen werden als Zusatzquelle angehängt, falls abweichend.
Fälle mit nur ähnlichem Text (z. B. gleiche Vorlage bei mehreren Taten) bleiben bewusst getrennt.
Aufruf: python3 tools/dubletten_2026_12.py [--write]"""
import json, os, re, sys, collections
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "docs", "faelle.json")
norm = lambda t: re.sub(r"\W+", " ", (t or "").lower()).strip()
f = json.load(open(P, encoding="utf-8"))
grp = collections.defaultdict(list)
for r in f:
    if r["kategorie"] != "Todesopfer":
        grp[(r["ags"], r["date"], norm(r["beschreibung"]))].append(r)
raus = set()
for v in grp.values():
    if len(v) < 2:
        continue
    v.sort(key=lambda r: r["id"])
    keep = v[0]
    for d in v[1:]:
        for u in d["urls"].split():
            if u not in keep["urls"] and u not in [q.get("url") for q in keep.get("quellen_extra", [])]:
                keep.setdefault("quellen_extra", []).append({"url": u, "titel": d["quelle"] or u.split("/")[2]})
        raus.add(d["id"])
        print("Dublette", d["id"], "->", keep["id"], d["date"], d["gemeinde"])
print("entfernt:", len(raus))
if "--write" in sys.argv:
    f = [r for r in f if r["id"] not in raus]
    json.dump(f, open(P, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("Fälle:", len(f))
