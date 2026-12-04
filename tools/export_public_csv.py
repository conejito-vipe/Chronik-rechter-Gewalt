"""Erzeugt daten/chronik_public.csv aus docs/faelle.json.

Nur Gemeindeebene, keine Koordinaten. Die Beschreibungen sind in faelle.json
bereits maskiert (Straßennamen entfernt). Aufruf aus dem Repo-Hauptverzeichnis:
    python3 tools/export_public_csv.py
"""
import csv, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "docs", "faelle.json")
dst = os.path.join(ROOT, "daten", "chronik_public.csv")

cases = json.load(open(src, encoding="utf-8"))
cols = [("id", "id"), ("date", "date"), ("state", "state"), ("ags", "ags"),
        ("municipality", "gemeinde"), ("place", "ort"), ("category", "kategorie"),
        ("description", "beschreibung"), ("source", "quelle"), ("source_type", "quellentyp"),
        ("drucksache", "drucksache")]
with open(dst, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow([c for c, _ in cols] + ["source_urls"])
    for c in sorted(cases, key=lambda x: (x.get("date") or "", x.get("id") or "")):
        urls = c.get("urls") or []
        if isinstance(urls, str):
            urls = [urls]
        w.writerow([c.get(k) or "" for _, k in cols] + [" ".join(urls)])
print("Fälle exportiert:", len(cases), "->", os.path.relpath(dst, ROOT))
