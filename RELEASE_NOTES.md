# Release Notes

🇩🇪 [Deutsch](#-deutsch) · 🇺🇸 [English](#-english)

---

## 🇩🇪 Deutsch

### v0.6.4 (11.12.2026)
**Neu**
- 9 Fälle aus Harry Waibel, „Der gescheiterte Antifaschismus der SED“ (Kritiknetz 2015, nach MfS-Akten), Staßfurt, Egeln und Güsten 1981 bis 1989: Körperverletzung 3, Propaganda 3, Angriffe auf Unterkünfte 2, Tätlicher Übergriff 1. Einträge nur mit Monat oder Jahr sind nicht übernommen.
- 32.057 Fälle in 2.774 Gemeinden, davon 95 vor 1990.

### v0.6.3 (10.12.2026)
**Neu**
- 17 Fälle aus der Chronik von Harry Waibel zu Hoyerswerda und Umgebung 1960 bis 2013 (gekürzte Fassung, nach MfS-Akten), 1976 bis 1993: Propaganda 5, Tätlicher Übergriff 4, Körperverletzung 3, Angriffe auf Unterkünfte 3, Bedrohung 2. Einträge ohne Tagesdatum oder ohne erkennbares rechtes Motiv sind nicht übernommen.
- 32.048 Fälle in 2.772 Gemeinden, davon 86 vor 1990.

### v0.6.2 (10.12.2026)
**Neu**
- Gemeldete Arbeitslose der Bundesagentur für Arbeit je Kreis (Jahresdurchschnitt 2025, Quote) im Gemeinde-Panel und in der Vergleichstabelle; Quelle Regionalstatistik 13211-02-05-4. Skript `tools/arbeitslose_import.py`.

### v0.6.1 (10.12.2026)
**Neu**
- 45 weitere belegte Fälle: 33 aus dem Themenportal Rechte Gewalt des Bundesarchivs (ab 1946, darunter Pogrom von Rostock-Lichtenhagen 1992 und Tötungen 1970 bis 2021), 11 aus der Chronik der Opferberatung Rheinland (fehlende Einträge 2014 bis 2020), 1 Fall von 1959 (Kölner Synagoge). Kategorien: Todesopfer 28, Körperverletzung 3, Sachbeschädigung 3, Sonstige 3, Angriffe auf Unterkünfte 2, Brandanschlag 2, Propaganda 2, Bedrohung 1, Verdachtsfall 1.
- `daten/ohne_beleg.csv`: 15 Fälle ohne öffentlich auffindbaren Beleg (LKA-Liste Thüringen 2016 u. a.), nicht mehr auf der Karte.
- `tools/dubletten_2026_12.py`, `tools/zensus_fusionen.py`.

**Geändert**
- Dublettenprüfung: 48 Einträge mit gleichem Datum, gleicher Gemeinde und gleichem Text entfernt (vor allem Opferperspektive), Links als Zusatzquelle erhalten.
- 4 Fälle ohne Link mit Bundestagsdrucksachen belegt (18/5686, 18/7465).
- Zensus 2022: Werte von 24 bis 2025 aufgelösten Gemeinden der aufnehmenden Gemeinde zugeordnet; 4 aufgeteilte Gemeinden bleiben ohne Zuordnung.
- Orte korrigiert: Buchholz in der Nordheide (vorher Buchholz/Aller), Heringsdorf (vorher Ahlbeck bei Ueckermünde); 3 Daten der Mobilen Opferberatung auf das Tatdatum gesetzt; Waldbröl 2016 und Dortmund 2020 als Todesopfer eingeordnet.
- Todesopfer-Liste gegen die Stiftung geprüft: 223 Todesopfer und 21 Verdachtsfälle stimmen überein; München 2016 mit 9 Opfern ist vollständig.
- 32.031 Fälle in 2.771 Gemeinden, Zeitraum 1946 bis 2026.

### v0.6.0 (10.12.2026)
**Neu**
- Nachrecherche 1945–2026: 488 neue belegte Fälle, davon 56 vor 1990 (DDR und alte Bundesrepublik, ab 1960) und 432 aus den 1990er Jahren.
  - Kleine Anfrage 12/2086 (PDS/Linke Liste, Fallliste August 1991 bis Januar 1992, Presseauswertung der Fragesteller): 342 Fälle, Quellentyp „Kleine Anfrage (Presseauswertung)“.
  - Antworten der Bundesregierung (Drucksachen 9/1538, 12/4442, 12/5679, 12/8572, 12/8586, 13/3767, 13/6941, 13/6942, 13/9989, 13/9993, 19/22142): 79 Fälle.
  - Studien und Archivauswertungen (Harry Waibel nach MfS-Akten, IDZ Jena „Vor dem NSU“, Amadeu Antonio Stiftung „Antisemitismus in der DDR“, bpb) sowie Presse und Nachschlagewerke: 67 Fälle.
  - Kategorien der neuen Fälle: Brandanschlag 175, Angriffe auf Unterkünfte 111, Körperverletzung 78, Tätlicher Übergriff 41, Angriffe auf Geflüchtete 22, Propaganda 21, Todesopfer 12, Sachbeschädigung 9, Bedrohung 7, Sonstige 7, Verdachtsfall 5.
- Fälle vor 1990 sind der heutigen Gemeinde zugeordnet; Jahresfilter und Auswertung reichen damit ab 1960.
- Skripte `tools/nachrecherche_import.py` und `tools/bereinigung_2026_12.py`, kuratierte Quelldatei `daten/nachrecherche_1945_2026.csv`.

**Geändert**
- 30 Einträge der Nachrecherche waren schon im Bestand und sind ausgelassen.
- Bereinigung: 10 Einträge aus der Recherche vom 06.12.2026 ohne Gemeindeschlüssel (Straßennamen im Ort, Beschreibung im Feld Quelle). 8 waren Dubletten von Todesopfern der Amadeu Antonio Stiftung und sind zusammengeführt, 2 korrigiert (Erfurt 20.04.2000, Köln 19.01.2001). Doppelte Zusatzquellen zusammengefasst. Ein Fall in Schwarzenberg war der Gemeinde Elstra zugeordnet; korrigiert.
- 32.049 Fälle in 2.768 Gemeinden (vorher 31.569); Datenstand 10.12.2026. `daten/chronik_public.csv` neu erzeugt.
- Befunde: Korrelation Körperverletzung und Tätlicher Übergriff jetzt r = 0,92; veraltete englische Befund-Texte entfernt.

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

### v0.6.4 (11 Dec 2026)
**New**
- 9 cases from Harry Waibel, "Der gescheiterte Antifaschismus der SED" (Kritiknetz 2015, from Stasi files), Staßfurt, Egeln and Güsten 1981 to 1989: bodily harm 3, propaganda 3, attacks on accommodation 2, physical assault 1. Entries with only a month or year are not included.
- 32,057 cases in 2,774 municipalities, 95 of them before 1990.

### v0.6.3 (10 Dec 2026)
**New**
- 17 cases from Harry Waibel's chronicle of Hoyerswerda and surroundings 1960 to 2013 (shortened version, from Stasi files), 1976 to 1993: propaganda 5, physical assault 4, bodily harm 3, attacks on accommodation 3, threats 2. Entries without an exact day or without a recognisable right-wing motive are not included.
- 32,048 cases in 2,772 municipalities, 86 of them before 1990.

### v0.6.2 (10 Dec 2026)
**New**
- Registered unemployed of the Federal Employment Agency per district (annual average 2025, rate) in the municipality panel and the comparison table; source Regionalstatistik 13211-02-05-4. Script `tools/arbeitslose_import.py`.

### v0.6.1 (10 Dec 2026)
**New**
- 45 further documented cases: 33 from the Federal Archives' Themenportal Rechte Gewalt (from 1946, including the 1992 Rostock-Lichtenhagen pogrom and killings 1970 to 2021), 11 from the Opferberatung Rheinland chronicle (missing entries 2014 to 2020), 1 case from 1959 (Cologne synagogue). Categories: fatalities 28, bodily harm 3, property damage 3, other 3, attacks on accommodation 2, arson 2, propaganda 2, threats 1, suspected case 1.
- `daten/ohne_beleg.csv`: 15 cases without a publicly findable source (Thuringia police list 2016 and others), no longer on the map.
- `tools/dubletten_2026_12.py`, `tools/zensus_fusionen.py`.

**Changed**
- Duplicate check: 48 entries with the same date, municipality and text removed (mainly Opferperspektive); links kept as additional sources.
- 4 cases without a link now backed by Bundestag papers (18/5686, 18/7465).
- Census 2022: values of 24 municipalities dissolved by 2025 assigned to the absorbing municipality; 4 split municipalities remain unassigned.
- Places corrected: Buchholz in der Nordheide (previously Buchholz/Aller), Heringsdorf (previously Ahlbeck near Ueckermünde); 3 Mobile Opferberatung dates set to the incident date; Waldbröl 2016 and Dortmund 2020 classified as fatalities.
- Fatalities list checked against the foundation: 223 fatalities and 21 suspected cases match; Munich 2016 with 9 victims is complete.
- 32,031 cases in 2,771 municipalities, period 1946 to 2026.

### v0.6.0 (10 Dec 2026)
**New**
- Follow-up research 1945–2026: 488 new documented cases, 56 of them before 1990 (GDR and West Germany, from 1960) and 432 from the 1990s.
  - Minor interpellation 12/2086 (PDS/Linke Liste, case list August 1991 to January 1992, press review by the questioners): 342 cases, source type "Kleine Anfrage (Presseauswertung)".
  - Federal government answers (Bundestag papers 9/1538, 12/4442, 12/5679, 12/8572, 12/8586, 13/3767, 13/6941, 13/6942, 13/9989, 13/9993, 19/22142): 79 cases.
  - Studies and archive research (Harry Waibel from Stasi files, IDZ Jena "Vor dem NSU", Amadeu Antonio Stiftung "Antisemitismus in der DDR", bpb) plus press and reference works: 67 cases.
  - Categories of the new cases: arson 175, attacks on accommodation 111, bodily harm 78, physical assault 41, attacks on refugees 22, propaganda 21, fatalities 12, property damage 9, threats 7, other 7, suspected cases 5.
- Cases before 1990 are assigned to today's municipality; year filter and analysis now start in 1960.
- Scripts `tools/nachrecherche_import.py` and `tools/bereinigung_2026_12.py`, curated source file `daten/nachrecherche_1945_2026.csv`.

**Changed**
- 30 entries of the follow-up research were already in the data and are left out.
- Clean-up: 10 entries from the research of 6 Dec 2026 had no municipality key (street names in the place field, description in the source field). 8 were duplicates of Amadeu Antonio Stiftung fatalities and were merged, 2 corrected (Erfurt 20 Apr 2000, Cologne 19 Jan 2001). Duplicate additional sources merged. A case in Schwarzenberg was assigned to Elstra; corrected.
- 32,049 cases in 2,768 municipalities (previously 31,569); data as of 10 Dec 2026. `daten/chronik_public.csv` regenerated.
- Findings: correlation of bodily harm and physical assault now r = 0.92; outdated English finding texts removed.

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
