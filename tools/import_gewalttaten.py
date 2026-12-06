"""Übernimmt verifizierte Ereignisse und Zusatzquellen aus der Recherche vom 06.12.2026.

Aufruf (Rohdateien liegen außerhalb des Repos, werden nicht committet):
    python3 tools/import_gewalttaten.py HAUPT.csv QUELLEN.csv [--write]

Ohne --write nur Probelauf (Zahlen und Stichprobe). Mit --write:
    docs/faelle.json wird aktualisiert, docs/statistik_pmk.json wird geschrieben.

Regeln:
- Nur Zeilen mit datensatz_typ "Ereignis", vollem Datum (JJJJ-MM-TT), Bundesland und
  mindestens einer Quellen-URL.
- Statusausschluss: Duplikat, Kandidat, nicht verifiziert, Prüffall, offen, Verdacht,
  teilweise belegt, Motiv strittig, Bestand (nicht einzeln nachgeprüft).
- Attributionsausschluss: Prüffall, nicht verifiziert, offen, nicht festgestellt.
- Vor 1990 ausgeschlossen (Zeitraum der Chronik).
- Abgleich mit docs/faelle.json über Datum + Bundesland: Treffer bekommen nur
  zusätzliche Quellen (quellen_extra), keine neue Zeile.
- Keine Adressen: Straßennamen werden aus der Beschreibung entfernt.
- Zusatzquellen (QUELLEN.csv) werden je Ereignis angehängt, auch bei Treffern.
"""
import csv, json, os, re, sys, collections, difflib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAELLE = os.path.join(ROOT, "docs", "faelle.json")
PMK_OUT = os.path.join(ROOT, "docs", "statistik_pmk.json")
VOR90_OUT = os.path.join(ROOT, "docs", "vor1990.json")

EXCL_STATUS = re.compile(r"KANDIDAT|NICHT VERIFIZIERT|PRÜFFALL|offen|VERDACHT|TEILWEISE|MOTIV STRITTIG|NICHT FESTGESTELLT|DUPLIKAT|^BESTAND|Ereigniskandidat|Prüf", re.I)
EXCL_ATTR = re.compile(r"Prüffall|NICHT VERIFIZIERT|offen|nicht bestätigt|nicht festgestellt", re.I)
STREET = re.compile(r"[\w\-äöüß\.]*(straße|strasse|str\.|weg|platz|allee|gasse|ring|damm|chaussee|ufer|hof|parkplatz)\b", re.I)

def read(p):
    with open(p, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))

def category(r):
    t = (r.get("tattyp") or "").lower()
    try:
        tod = int(r.get("todesopfer_anzahl") or 0)
    except ValueError:
        tod = 0
    if tod > 0 or "tötung" in t or "todesfolge" in t or "mord" in t:
        return "Todesopfer"
    if "brand" in t:
        return "Brandanschlag"
    if "unterkunft" in t:
        return "Angriffe auf Unterkünfte"
    if "propaganda" in t or "schmier" in t:
        return "Propaganda"
    if "drohung" in t or "bedroh" in t:
        return "Bedrohung"
    if "sach" in t:
        return "Sachbeschädigung"
    if "gruppen" in t or "körperverletzung" in t or "messer" in t:
        return "Körperverletzung"
    if "angriff" in t or "übergriff" in t:
        return "Tätlicher Übergriff"
    return "Sonstige"

def mask(text):
    return STREET.sub("[Straßenname entfernt]", text or "")

def sources(r):
    out = []
    for key in ("quelle_1", "quelle_2"):
        u = (r.get(key) or "").strip()
        if u.startswith("http"):
            out.append({"url": u, "titel": "", "herausgeber": "", "typ": "", "datum": "",
                        "beleg": "Quelle laut Recherche 06.12.2026"})
    return out

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    write = "--write" in sys.argv
    main_csv, extra_csv = args[0], args[1]
    A = read(main_csv)
    B = read(extra_csv)

    faelle = json.load(open(FAELLE, encoding="utf-8"))
    by_key = collections.defaultdict(list)
    for c in faelle:
        by_key[(c["date"], c["state"])].append(c)

    stats = collections.Counter()
    new_cases, matched, pre90 = [], [], []
    ev_target = {}  # EV-ID -> ("match", case) | ("new", case)

    for r in A:
        if r.get("datensatz_typ") != "Ereignis":
            continue
        stats["ereignis"] += 1
        status = (r.get("recherche_status") or "")
        attr = (r.get("attributionsstatus") or "")
        d = (r.get("datum_von") or "").strip()
        state = (r.get("bundesland_heute") or "").strip()
        if EXCL_STATUS.search(status):
            stats["ausgeschlossen_status"] += 1; continue
        if EXCL_ATTR.search(attr):
            stats["ausgeschlossen_attribution"] += 1; continue
        if not re.fullmatch(r"\d{4}-\d\d-\d\d", d):
            stats["ausgeschlossen_datum"] += 1; continue
        if not state:
            stats["ausgeschlossen_land"] += 1; continue
        src = sources(r)
        if not src:
            stats["ausgeschlossen_ohne_quelle"] += 1; continue
        if d < "1990-01-01":
            vdesc = mask(r.get("kurzbeschreibung"))
            if category(r) == "Todesopfer":
                vdesc = f"{r.get('tattyp') or 'Tötungsdelikt'}. Details in den verlinkten Quellen."
            pre90.append({"id": r["id"], "date": d, "state": state, "ort": r.get("tatort") or "",
                          "kategorie": category(r), "beschreibung": vdesc,
                          "quellen": [s_["url"] for s_ in src],
                          "status": status.split(" – ")[0].strip()})
            stats["vor1990_verifiziert"] += 1
            continue
        desc = mask(r.get("kurzbeschreibung"))
        if category(r) == "Todesopfer":
            # Regel: Todesopfer-Text ohne Namen. Details stehen in den verlinkten Quellen.
            try:
                n = int(r.get("todesopfer_anzahl") or 0)
            except ValueError:
                n = 0
            desc = f"{r.get('tattyp') or 'Tötungsdelikt'}. Todesopfer laut Recherche: {n or 'ja'}. Details in den verlinkten Quellen."
        # Abgleich mit Bestand
        cands = by_key.get((d, state), [])
        raw = mask(r.get("kurzbeschreibung"))
        ort = (r.get("tatort") or "").strip().lower()
        def score(c):
            sim = difflib.SequenceMatcher(None, raw.lower(), c["beschreibung"].lower()).ratio()
            same_ort = bool(ort) and ort in (c.get("ort") or "").lower() or bool(ort) and ort in (c.get("gemeinde") or "").lower()
            return sim + (0.5 if same_ort else 0) + (0.3 if category(r) == "Todesopfer" and c["kategorie"] == "Todesopfer" else 0)
        best = max(((score(c), c) for c in cands), default=(0, None), key=lambda x: x[0])
        if best[1] is not None and best[0] >= 0.25:
            stats["treffer_bestand"] += 1
            ev_target[r["id"]] = ("match", best[1]["id"])
            matched.append((r["id"], best[1]["id"]))
        else:
            cid = r["id"]
            case = {
                "id": cid, "date": d, "state": state, "ags": "", "gemeinde": r.get("tatort") or "",
                "ort": r.get("tatort") or "", "kategorie": category(r), "beschreibung": desc,
                "quelle": r.get("quellenhinweis") or "Recherche 06.12.2026", "quellentyp": r.get("tattyp") or "",
                "drucksache": "", "urls": " ".join(s["url"] for s in src),
                "quelle_quellen_extra": [], "herkunft_recherche": r.get("id"),
                "status_recherche": status.split(" – ")[0].strip(),
            }
            new_cases.append(case)
            ev_target[r["id"]] = ("new", cid)
            stats["neu"] += 1

    # Zusatzquellen je Ereignis
    extra = collections.defaultdict(list)
    for r in B:
        ev = (r.get("fall_id") or "").strip()
        u = (r.get("neue_quelle_url") or "").strip()
        if not u.startswith("http"):
            stats["zusatz_ohne_url"] += 1; continue
        extra[ev].append({"url": u, "titel": r.get("quellentitel") or "",
                          "herausgeber": r.get("herausgeber") or "", "typ": r.get("quellentyp") or "",
                          "datum": r.get("veroeffentlichungsdatum") or "",
                          "beleg": r.get("konkreter_beleginhalt") or "",
                          "wert": r.get("quellenwert") or ""})
        stats["zusatz"] += 1

    by_id = {c["id"]: c for c in faelle}
    for ev, items in extra.items():
        t = ev_target.get(ev)
        if t is None:
            stats["zusatz_ohne_ereignis"] += 1; continue
        target = by_id.get(t[1]) if t[0] == "match" else None
        if target is not None:
            target.setdefault("quellen_extra", []).extend(items)
        else:
            for c in new_cases:
                if c["id"] == t[1]:
                    c["quellen_extra"] = c.get("quellen_extra", []) + items
    for c in new_cases:
        c.pop("quelle_quellen_extra", None)

    # Probelauf-Ausgabe
    print("Zeilen Ereignis:", stats["ereignis"])
    for k in sorted(stats):
        print(f"  {k}: {stats[k]}")
    print("Neue Fälle:", len(new_cases), collections.Counter(c["kategorie"] for c in new_cases).most_common())
    print("Neue Fälle je Jahr:", sorted(collections.Counter(c["date"][:4] for c in new_cases).items()))
    print("Zusätzliche Quellen an Treffern:", sum(len(by_id[t[1]].get("quellen_extra", [])) for t in ev_target.values() if t[0] == "match"))
    if new_cases:
        ex = new_cases[0]
        print("Stichprobe:", ex["date"], ex["state"], ex["kategorie"], ex["beschreibung"][:160])

    # PMK-Jahreszahlen (Statistik, keine Fälle)
    pmk = []
    for r in A:
        if r.get("datensatz_typ") == "Jahresstatistik" and r.get("jahr"):
            pmk.append({"jahr": r["jahr"], "indikator": r.get("indikator") or "", "wert": r.get("wert") or "",
                        "quelle": r.get("quelle_1") or "", "status": r.get("statistik_status") or ""})
    print("Jahreszahlen (Statistik):", len(pmk))

    if write:
        merged = faelle + new_cases
        for c in merged:
            if "quellen_extra" in c and not c["quellen_extra"]:
                del c["quellen_extra"]
        merged.sort(key=lambda x: (x["date"], x["id"]))
        with open(FAELLE, "w", encoding="utf-8") as f:
            json.dump(merged, f, ensure_ascii=False, separators=(",", ":"))
        with open(PMK_OUT, "w", encoding="utf-8") as f:
            json.dump(pmk, f, ensure_ascii=False, indent=1)
        with open(VOR90_OUT, "w", encoding="utf-8") as f:
            json.dump(sorted(pre90, key=lambda x: x["date"]), f, ensure_ascii=False, indent=1)
        print("vor 1990 verifiziert:", len(pre90))
        print("geschrieben:", len(merged), "Fälle;", len(pmk), "Statistikwerte")

if __name__ == "__main__":
    main()
