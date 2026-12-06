# Release Notes

🇩🇪 [Deutsch](#-deutsch) · 🇺🇸 [English](#-english)

---

## 🇩🇪 Deutsch

### v0.5.0 (06.12.2026)
**Neu**
- Export (CSV, XLSX, PDF) an allen Diagrammen und Tabellen; exportiert wird der gerade sichtbare Teil.
- Zusatzquellen je Fall: im Fall höchstens drei, im Export alle.
- Recherche vom 06.12.2026: 10 neue verifizierte Ereignisse, 29 Fälle mit zusätzlichen Quellen (38 Zusatzquellen).

**Geändert**
- 31.569 Fälle (vorher 31.559); Datenstand 06.12.2026.
- `daten/chronik_public.csv` mit 31.569 Fällen neu erzeugt.

### v0.4.0 (04.12.2026)
**Neu**
- 31.569 Fälle (1990 bis November 2026) in 2.714 Gemeinden und allen 16 Ländern: Chroniken der Beratungsstellen (Opferperspektive, Tatort Rechts bis April 2021, Chroniken ab Mai 2021), ARVIG/Mut gegen rechte Gewalt (2014 bis 2017), Todesopfer der Amadeu Antonio Stiftung.
- Quelle je Fall verlinkt; der Quellenname ist der Link.
- Wahlkarte je Gemeinde 1949–1969, 1980–1987, 1990–2025 (GERDA).
- Straftaten im Kreis (PKS 2025, Entwicklung seit 2014).
- Auswertung mit Zeitverlauf, Rangliste und Rangkorrelationen.
- Feste Stufen der Einfärbung mit Filter und Option „Alle“; Scroll-Hinweis für breite Tabellen; Projektwechsler oben.
- Öffentliche Seite: https://conejito-chronik.pages.dev/
- `daten/chronik_public.csv` mit allen 31.569 Fällen (Gemeindeebene, ohne Koordinaten), Skript `tools/export_public_csv.py`.
- Abdeckungsvergleich und Beschreibungstexte auf neuem Datenstand (`doku/`).

**Geändert**
- Karte ohne Punkte, nur Gemeindeebene.
- Todesopfer-Texte ohne Namen gekürzt.

**Entfernt**
- Ursprüngliche Rohdatei mit genauen Koordinaten und Adressen (Schutz der Unterkünfte).
- Alte Dublettenprotokolle und Skripte des Stands 2015 bis 2017 (`public_prep.py`, `final_dedup.py`, `classify_dups.py`).
- Projektwechsler oben vereinheitlicht (gleiche Darstellung auf allen Projektseiten, eigenes Projekt nicht mehr in der Liste).

**Bekannt**
- Keine Chronik für Niedersachsen, Schleswig-Holstein, Hamburg und das Saarland. Siehe `TODO.md`.

### v0.3.0 (26.11.2026)
**Neu**
- Interaktive Karte `docs/index.html` mit Gemeinde-Einfärbung, Länder- und Gemeindegrenzen, Filtern, Vergleichstabelle und Einzelfällen.
- Statistik je Gemeinde: Einwohner, Männer/Frauen, Deutsche/Ausländer, Erwerbsstatus, beruflicher Abschluss (Zensus 2022), Bundestagswahl 2025.
- Liste der Todesopfer rechter Gewalt (247 Einträge, Amadeu Antonio Stiftung) mit eigener Einfärbung und Filter.
- Geschützte CSV `daten/chronik_public.csv` (Straßen maskiert, Koordinaten je Gemeinde).
- Datenquellen, Beschreibungstexte und Todo-Liste.

**Geändert**
- 3.307 Fälle (zuvor 3.321). Weitere Dubletten über Textähnlichkeit entfernt, Protokoll `daten/dubletten_entfernt_log.csv`.

**Bekannt**
- Lizenz offen. Arbeitslose, Straftaten, ältere Wahlen und Entwicklung seit 2006 fehlen. Siehe `TODO.md`.

### Footer
vipecoded with Claude (Anthropic) by conejito-vipe with love ❤️

---

## 🇺🇸 English

### v0.5.0 (6 Dec 2026)
**New**
- Export (CSV, XLSX, PDF) on all charts and tables; the currently visible part is exported.
- Additional sources per case: up to three shown, all in the export.
- Research of 6 Dec 2026: 10 new verified events, 29 cases with additional sources (38 additional sources).

**Changed**
- 31,569 cases (previously 31,559); data as of 6 Dec 2026.
- `daten/chronik_public.csv` regenerated with 31,569 cases.

### v0.4.0 (4 Dec 2026)
**New**
- 31,559 cases (1990 to November 2026) in 2,714 municipalities and all 16 states: victim-support chronicles (Opferperspektive, Tatort Rechts until April 2021, chronicles from May 2021), ARVIG/Mut gegen rechte Gewalt (2014 to 2017), fatalities from the Amadeu Antonio Stiftung.
- Source linked per case; the source name is the link.
- Election map per municipality 1949–1969, 1980–1987, 1990–2025 (GERDA).
- Crime in the district (police crime statistics 2025, trend since 2014).
- Analysis with time series, ranking and rank correlations.
- Fixed colour classes with filter and "All" option; scroll hint for wide tables; project switcher at the top.
- Public page: https://conejito-chronik.pages.dev/
- `daten/chronik_public.csv` with all 31,559 cases (municipality level, no coordinates), script `tools/export_public_csv.py`.
- Coverage comparison and description texts on the new data state (`doku/`).

**Changed**
- Map without points, municipality level only.
- Fatality texts shortened, without names.

**Removed**
- Original raw file with exact coordinates and addresses (protection of accommodation).
- Old duplicate logs and scripts from the 2015 to 2017 state (`public_prep.py`, `final_dedup.py`, `classify_dups.py`).
- Project switcher at the top unified (same look on all project pages, own project no longer listed).

**Known**
- No chronicle for Lower Saxony, Schleswig-Holstein, Hamburg and Saarland. See `TODO.md`.

### v0.3.0 (26 Nov 2026)
**New**
- Interactive map `docs/index.html` with municipality colouring, state and municipality borders, filters, comparison table and individual cases.
- Statistics per municipality: population, men/women, Germans/foreigners, employment status, vocational qualification (census 2022), 2025 federal election.
- List of fatalities of right-wing violence (247 entries, Amadeu Antonio Stiftung) with own colouring and filter.
- Protected CSV `daten/chronik_public.csv` (streets masked, coordinates per municipality).
- Data sources, description texts and to-do list.

**Changed**
- 3,307 cases (previously 3,321). Further duplicates removed via text similarity, log `daten/dubletten_entfernt_log.csv`.

**Known**
- Licence open. Unemployed, crime, older elections and development since 2006 are missing. See `TODO.md`.

### Footer
vipecoded with Claude (Anthropic) by conejito-vipe with love ❤️
