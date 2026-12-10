# Chronicle of Right-Wing Violence

🇺🇸 English · [🇩🇪 Deutsche Fassung (eingeklappt, unten)](#-deutsche-fassung)

**Live:** https://conejito-chronik.pages.dev/

Interactive map and statistics on right-wing violence in Germany by municipality: 32,048 documented cases (1946 to November 2026) from the chronicles of victim-support services, nationwide data 2014 to 2017, fatalities of right-wing violence, comparison statistics and federal election results per municipality 1949 to 2025.

### What is included
- **Map** (`docs/index.html`): Germany coloured by municipality, by case count (fixed classes 1 | 2–4 | 5–19 | 20–99 | 100+) or per 100,000 inhabitants. Colour classes, municipalities, cities and states are clickable and work as filters. No points, municipality level only.
- **Search and individual cases**: 32,048 cases in 2,772 municipalities and all 16 states, each with date, municipality, category, description and a linked source. The source name is the link.
- **Election map**: federal election results (second vote) per municipality for 1949–1969, 1980–1987 and 1990–2025.
- **Statistics per municipality**, absolute and in percent: population, men and women, Germans and foreigners, persons without employment, vocational qualification (census 2022), registered unemployed in the district (Federal Employment Agency, 2025), crime in the district (police crime statistics 2025 and trend since 2014).
- **Analysis tab**: development over time by category, ranking per 100,000 inhabitants, election results and rank correlations (Spearman).
- **Export**: CSV, XLSX and PDF on every chart and table; the currently visible part is exported.
- **Fatalities of right-wing violence** (1990 to 2026, 247 entries): facts from the Amadeu Antonio Stiftung list, each linked to the detail page.
- **Bilingual** German and English.

### Sources of the cases
| Source | Cases | Period |
|---|---:|---|
| Victim-support chronicles (RAA Sachsen, ReachOut, Opferperspektive, Mobile Opferberatung, München-Chronik, Keine Randnotiz, LOBBI, ezra, LEUCHTLINIE, Opferberatung Rheinland, response., Hessenschauthin, m*power) | approx. 25,600 | 2000 to 11/2026 |
| Mut gegen rechte Gewalt / ARVIG | 2,934 | 2014 to 2017 |
| Bundestag papers, federal and state governments | approx. 1,700 | 2015 to 02/2017 |
| Press, police and other sources | approx. 1,050 | 2015 to 2017 |
| Amadeu Antonio Stiftung, fatalities | 242 | 1990 to 2026 |
| Follow-up research 1945–2026: Bundestag minor interpellation 12/2086 (press review by the questioners) | 342 | 08/1991 to 01/1992 |
| Follow-up research: federal government answers (Bundestag papers 9/1538 to 19/22142) | 79 | 1980 to 1997 |
| Follow-up research: studies and archives (Waibel, IDZ Jena, Amadeu Antonio Stiftung, bpb, Federal Archives Themenportal Rechte Gewalt) and press | 118 | 1946 to 2021 |

Details per source: [doku/DATENQUELLEN.md](doku/DATENQUELLEN.md).

### Protection of accommodation
The map shows cases at municipality level only. Street names and similar address details are removed from the descriptions, so accommodation cannot be derived from the map.

### Layout
- `docs/` page and its data: `faelle.json` (all cases; split into `faelle-1.json`/`faelle-2.json` for the preview), boundaries, statistics, elections, fatalities
- `tools/` import and preparation scripts, page source `index.src.html`
- `daten/` all cases as CSV (`chronik_public.csv`, municipality level, no coordinates; created with `tools/export_public_csv.py`)
- `doku/` data sources, comparison with official figures, description texts
- `TODO.md` open items · `RELEASE_NOTES.md` changes

### Licence
Code is licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE). Data is licensed under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode). Both licences prohibit commercial use. Third-party sources keep their own terms. Rights in the case texts stay with the victim-support services, the Opferperspektive and the Amadeu Antonio Stiftung; every case links to its source.

### Limits
- The chronicle does not claim to be complete. Coverage depends on the chronicles of each state: Lower Saxony, Schleswig-Holstein, Hamburg and Saarland have no chronicle of their own in the data; Baden-Württemberg and Rhineland-Palatinate have none after April 2021, Bavaria only Munich.
- 2014 to 2017 has an additional nationwide chronicle (ARVIG), so these years are not directly comparable with others.
- Categories without a stated offence were assigned by keywords; misassignments are possible.
- Crime figures are district values (the police crime statistics publish no municipality values).
- Census values refer to 15 May 2022 and are rounded. Persons without employment (census) are not the unemployed registered with the employment agency; registered unemployed are shown at district level (2025).

### Footer
vipecoded with Claude (Anthropic) by conejito-vipe with love ❤️

---

<a id="-deutsche-fassung"></a>
<details>
<summary>🇩🇪 Deutsche Fassung (klicken zum Aufklappen)</summary>

## Chronik rechter Gewalt

**Live:** https://conejito-chronik.pages.dev/

Interaktive Karte und Statistik zu rechter Gewalt in Deutschland nach Gemeinden: 32.048 belegte Fälle (1946 bis November 2026) aus den Chroniken der Beratungsstellen, bundesweite Daten 2014 bis 2017, Todesopfer rechter Gewalt, Vergleichsstatistik und Bundestagswahlen je Gemeinde 1949 bis 2025.

### Was es gibt
- **Karte** (`docs/index.html`): Deutschland nach Gemeinden eingefärbt, nach Fallzahl (feste Stufen 1 | 2–4 | 5–19 | 20–99 | ab 100) oder pro 100.000 Einwohner. Einfärbungen, Gemeinden, Städte und Länder sind anklickbar und wirken als Filter. Keine Punkte, nur Gemeindeebene.
- **Suche und Einzelfälle**: 32.048 Fälle in 2.772 Gemeinden und allen 16 Ländern, jeweils mit Datum, Gemeinde, Kategorie, Beschreibung und verlinkter Quelle. Der Quellenname ist der Link.
- **Wahlkarte**: Bundestagswahlen (Zweitstimmen) je Gemeinde 1949–1969, 1980–1987 und 1990–2025.
- **Statistik je Gemeinde**, absolut und in Prozent: Einwohner, Männer und Frauen, Deutsche und Ausländer, Erwerbslose, beruflicher Abschluss (Zensus 2022), gemeldete Arbeitslose im Kreis (Bundesagentur, 2025), Straftaten im Kreis (PKS 2025 und Entwicklung seit 2014).
- **Auswertung**: Zeitverlauf nach Straftat, Rangliste je 100.000 Einwohner, Wahlergebnisse und Rangkorrelationen (Spearman).
- **Exportieren**: CSV, XLSX und PDF an jedem Diagramm und jeder Tabelle; exportiert wird der gerade sichtbare Teil.
- **Todesopfer rechter Gewalt** (1990 bis 2026, 247 Einträge): Faktenangaben aus der Liste der Amadeu Antonio Stiftung, jeweils mit Link zur Einzelseite.
- **Zweisprachig** Deutsch und Englisch.

### Quellen der Fälle
| Quelle | Fälle | Zeitraum |
|---|---:|---|
| Chroniken der Beratungsstellen (RAA Sachsen, ReachOut, Opferperspektive, Mobile Opferberatung, München-Chronik, Keine Randnotiz, LOBBI, ezra, LEUCHTLINIE, Opferberatung Rheinland, response., Hessenschauthin, m*power) | ca. 25.600 | 2000 bis 11/2026 |
| Mut gegen rechte Gewalt / ARVIG | 2.934 | 2014 bis 2017 |
| Bundestagsdrucksachen, Bundes- und Landesregierungen | ca. 1.700 | 2015 bis 02/2017 |
| Presse, Polizei und sonstige Quellen | ca. 1.050 | 2015 bis 2017 |
| Amadeu Antonio Stiftung, Todesopfer | 242 | 1990 bis 2026 |
| Nachrecherche 1945–2026: Kleine Anfrage 12/2086 im Bundestag (Presseauswertung der Fragesteller) | 342 | 08/1991 bis 01/1992 |
| Nachrecherche: Antworten der Bundesregierung (Drucksachen 9/1538 bis 19/22142) | 79 | 1980 bis 1997 |
| Nachrecherche: Studien und Archive (Waibel, IDZ Jena, Amadeu Antonio Stiftung, bpb, Themenportal Rechte Gewalt des Bundesarchivs) und Presse | 118 | 1946 bis 2021 |

Einzelheiten je Quelle: [doku/DATENQUELLEN.md](doku/DATENQUELLEN.md).

### Schutz der Unterkünfte
Die Karte zeigt Fälle nur auf Gemeindeebene. Straßennamen und ähnliche Adressangaben sind aus den Beschreibungen entfernt. So lassen sich Unterkünfte nicht aus der Karte ableiten.

### Verzeichnis
- `docs/` Seite und Daten: `faelle.json` (alle Fälle; für die Vorschau geteilt in `faelle-1.json`/`faelle-2.json`), Grenzen, Statistik, Wahlen, Todesopfer
- `tools/` Import- und Aufbereitungsskripte, Seitenquelle `index.src.html`
- `daten/` alle Fälle als CSV (`chronik_public.csv`, Gemeindeebene, ohne Koordinaten; erzeugt mit `tools/export_public_csv.py`)
- `doku/` Datenquellen, Vergleich mit amtlichen Zahlen, Beschreibungstexte
- `TODO.md` offene Punkte · `RELEASE_NOTES.md` Änderungen

### Lizenz
Der Code steht unter der [PolyForm Noncommercial License 1.0.0](LICENSE), die Daten unter [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode). Beide Lizenzen verbieten die kommerzielle Nutzung. Drittquellen behalten ihre eigenen Bedingungen. Rechte an den Falltexten bleiben bei den Beratungsstellen, der Opferperspektive und der Amadeu Antonio Stiftung; jeder Fall verlinkt auf seine Quelle.

### Grenzen
- Die Chronik erhebt keinen Anspruch auf Vollständigkeit. Die Abdeckung hängt von den Chroniken der Länder ab: Für Niedersachsen, Schleswig-Holstein, Hamburg und das Saarland gibt es keine eigene Chronik in den Daten, für Baden-Württemberg und Rheinland-Pfalz keine nach April 2021, für Bayern nur München.
- Für 2014 bis 2017 gibt es zusätzlich eine bundesweite Chronik (ARVIG). Diese Jahre sind deshalb nicht direkt mit anderen vergleichbar.
- Kategorien ohne Tatangabe wurden nach Stichworten zugeordnet; Fehlzuordnungen sind möglich.
- Straftaten sind Kreiswerte (die PKS veröffentlicht keine Gemeindewerte).
- Zensus-Werte beziehen sich auf den 15.05.2022 und sind gerundet. Erwerbslose (Zensus) sind nicht die bei der Arbeitsagentur gemeldeten Arbeitslosen; diese stehen als Kreiswert (2025) daneben.

### Footer
vipecoded with Claude (Anthropic) by conejito-vipe with love ❤️

</details>
