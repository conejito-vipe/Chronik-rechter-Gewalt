# Arbeitsregeln für dieses Repository

## Nach jeder Änderung mitprüfen (Pflicht)
Bei jeder inhaltlichen Änderung an Seite oder Daten prüfen und bei Bedarf im selben Commit aktualisieren:
- `README.md` (Fallzahl, Zeiträume, Quellen, Funktionen; DE und EN)
- `TODO.md` (Erledigtes entfernen, Neues ergänzen, Datum „Stand“)
- `RELEASE_NOTES.md` (Änderungen in die aktuelle Version)
- `doku/DATENQUELLEN.md` (neue oder geänderte Quellen)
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
