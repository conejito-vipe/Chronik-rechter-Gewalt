"""Bereinigung vom 10.12.2026 (einmalig, vor der Nachrecherche 1945–2026).

- Zehn Einträge aus dem Import vom 06.12.2026 (IDs EV-…) hatten keinen Gemeindeschlüssel,
  Straßennamen im Ortsfeld und Beschreibungstexte in „quelle“/„quellentyp“.
  Acht davon sind Todesopfer, die schon über die Amadeu Antonio Stiftung erfasst sind:
  ihre Links und Zusatzquellen werden dem vorhandenen Eintrag angehängt, der EV-Eintrag entfällt.
  Die zwei übrigen (Erfurt 20.04.2000, Köln 19.01.2001) bekommen Gemeinde, Ort ohne Straße,
  Quellentyp, kurzen Quellennamen und eine CRG-Nummer.
- Doppelte Zusatzquellen (quellen_extra) werden zusammengefasst.
- CRG-00630: Ort Schwarzenberg war der Gemeinde Elstra zugeordnet; korrigiert.
"""
import json, os, re, sys, datetime

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nachrecherche_import as m

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAELLE = os.path.join(ROOT, "docs", "faelle.json")
KURZ = {"EV-00375": "ezra – Opferberatung Thüringen | taz", "EV-00376": "Stadt Köln | Opferberatung Rheinland"}
ORTFIX = {"Magdeburg-Reform": "Magdeburg", "Suhl-Nord": "Suhl", "Belzig": "Bad Belzig", "Weißwasser": "Weißwasser/O.L.",
          "Dessau": "Dessau-Roßlau", "Sulzbach": "Sulzbach/Saar"}


def uniq_extra(lst):
    seen, out = set(), []
    for q in lst or []:
        if q.get("url") not in seen:
            seen.add(q.get("url")); out.append(q)
    return out


def main():
    by = m.gazetteer()
    f = json.load(open(FAELLE, encoding="utf-8"))
    nmax = max(int(r["id"].split("-")[1]) for r in f if r["id"].startswith("CRG-"))
    raus = set()
    for r in f:
        if not r["id"].startswith("EV-"):
            continue
        g = re.split(r"[,(]", r["gemeinde"])[0].strip()
        p = m.resolve(by, ORTFIX.get(g, g))
        d = datetime.date.fromisoformat(r["date"])
        urls = r["urls"].split()
        ziel = None
        for x in f:
            if x is r or x["id"].startswith("EV-") or x["kategorie"] != "Todesopfer":
                continue
            if any(u in x["urls"] for u in urls if "amadeu-antonio" in u) or (
                    p and x["ags"] == p["ags"] and r["kategorie"] == "Todesopfer"
                    and abs((datetime.date.fromisoformat(x["date"]) - d).days) <= 14):
                ziel = x
                break
        if ziel:
            for u in urls:
                if u not in ziel["urls"]:
                    ziel.setdefault("quellen_extra", []).append({"url": u, "titel": u.split("/")[2]})
            ziel["quellen_extra"] = uniq_extra(ziel.get("quellen_extra", []) + r.get("quellen_extra", []))
            if not ziel["quellen_extra"]:
                ziel.pop("quellen_extra")
            raus.add(r["id"])
            print("zusammengeführt", r["id"], "->", ziel["id"])
            continue
        nmax += 1
        print("korrigiert", r["id"], "->", "CRG-%05d" % nmax, p["name"])
        r.update({"id": "CRG-%05d" % nmax, "ags": p["ags"], "state": p["land"], "gemeinde": p["name"],
                  "ort": p["name"], "quelle": KURZ.get(r["id"], r["quelle"]), "quellentyp": "Presse/Sonstige"})
        for k in ("herkunft_recherche", "status_recherche"):
            r.pop(k, None)
    f = [r for r in f if r["id"] not in raus]
    for r in f:
        if "quellen_extra" in r:
            r["quellen_extra"] = uniq_extra(r["quellen_extra"])
        if r["id"] == "CRG-00630":
            p = m.resolve(by, "Schwarzenberg/Erzgeb.")
            r.update({"ags": p["ags"], "gemeinde": p["name"], "state": p["land"]})
    f.sort(key=lambda r: (r["date"], r["id"]))
    json.dump(f, open(FAELLE, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print("Fälle:", len(f))


if __name__ == "__main__":
    main()
