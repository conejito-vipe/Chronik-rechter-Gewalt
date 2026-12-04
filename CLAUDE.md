# Arbeitsregeln für dieses Repository

## Nach jeder Änderung alles mitprüfen (Pflicht)
Immer **alles** aktualisieren, nicht nur Teile. Bei jeder Änderung an Seite oder Daten alle folgenden Stellen prüfen und im selben Commit auf denselben Stand bringen; Fallzahlen, Zeiträume und Quellen müssen überall übereinstimmen:
- `README.md` (Fallzahl, Zeiträume, Quellen, Funktionen; DE und EN)
- `TODO.md` (Erledigtes entfernen, Neues ergänzen, Datum „Stand“)
- `RELEASE_NOTES.md` (Änderungen in die aktuelle Version)
- `doku/DATENQUELLEN.md` (neue oder geänderte Quellen)
- `doku/VERGLEICH.md` (Abdeckungsvergleich neu berechnen)
- `doku/BESCHREIBUNGEN.md` (Kurz-, Lang-, SEO- und Social-Media-Texte)
- `daten/chronik_public.csv` neu erzeugen: `python3 tools/export_public_csv.py`
- Texte auf der Seite selbst (Meta-Description, Kopfzeile, noscript, Befunde, Quellen im Footer, `EN_TEXT`)
- GitHub-Beschreibung, Homepage und Topics: Schreibzugriff über den Proxy gesperrt. Abweichungen dem Nutzer melden und den neuen Text zum Eintragen liefern.
- Artifact (Vorschau) mit `docs/index.html` neu veröffentlichen.

## Bauen und Prüfen
- Änderungen an der Seite immer in `tools/index.src.html` und `docs/index.html` gleich vornehmen.
- Nach Änderungen an `docs/faelle.json` neu teilen: `tools/split_faelle.py` (Artifact-Grenze 16 MB je Datei).
- Syntaxcheck: letztes `<script>` aus `docs/index.html` extrahieren, `node --check`.
- Headless-Test: `cd docs && python3 -m http.server 8787`, Playwright, Fehler über `pageerror`.
- Arbeitsbranch ist `main`. Nach jeder Änderung committen und pushen.

## Inhaltliche Regeln
- Keine Fälle ohne Beleg; jeder Fall mit Quellenlink. Der Quellenname ist der Link, keine extra Linkzeile.
- Schutz der Unterkünfte: nur Gemeindeebene, Straßennamen aus Beschreibungen entfernen.
- Todesopfer-Text ohne Namen.
- Zweisprachig DE/EN: bei jedem neuen deutschen Text `EN_TEXT` ergänzen.
- Statistiken mit Quelle; „Erwerbslose“ (Zensus) statt „Arbeitslose“.
- Footer: „vipecoded with Claude (Anthropic) by conejito-vipe with love ❤️“
