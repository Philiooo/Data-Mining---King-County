# M3 – Data Preparation: Spec (King County Housing)

**Abnahme:** 16.06.26, 10:30–12:30 Uhr, Raum 0.504 ("Gruppenabnahme Data Preparation Meilenstein")
**CRISP-DM-Phase:** Data Preparation (3. Phase)

**Quellen:**
- `3_DataPreparation_Dissim.pdf` (Foliensatz 02.06.)
- `WhatsApp Audio 2026-06-04 ... .pdf` (Vorlesungstranskript)
- `kingcounty/kc_house_data.csv`

## Ziel

Den King-County-Datensatz so aufbereiten (bereinigen, transformieren, um abgeleitete Merkmale ergänzen), dass er im kommenden Modeling-Meilenstein (07.07.26) zur Überprüfung der drei Hypothesen genutzt werden kann. Die Hypothesen werden in M3 **nicht final getestet** — sie dienen als Leitplanken dafür, welche Spalten/Eigenschaften wir mit welchem Aufwand vorbereiten müssen.

## Die drei Hypothesen

- **H1 – Preissegmentierung:** Es existieren klar trennbare Preissegmente im Markt.
- **H2 – Wohnfläche als Indikator:** Größere Wohnfläche korreliert mit höherem Preis und höherer Bauqualität.
- **H3 – Bauqualität (Grade):** Grade gehört neben Wohnfläche zu den stärksten Prädiktoren des Luxussegments.

## Datensatz-Befunde (Ausgangslage)

Vorab geprüft, damit die Aufbereitungsschritte begründet sind:

- 21.613 Zeilen, 21 Spalten, keine fehlenden Werte, keine vollständigen Duplikate
- 177 von 21.613 `id`s kommen mehrfach vor → Häuser, die mehrfach verkauft wurden (laut Vorlesung explizit **keine** Duplikate)
- `bedrooms`: ein Ausreißer mit Wert 33 (vermutlich Tippfehler, sonst max. 11)
- `yr_renovated`: bei 96 % der Objekte = 0 → Platzhalterwert ("nicht renoviert"), kein echtes Baujahr 0
- `price`: stark rechtsschief (Skew ≈ 4.0), Spanne 75.000–7.700.000 $
- `sqft_living`: moderat rechtsschief (Skew ≈ 1.5)
- `grade`: ordinal skaliert, Werte 1–13, Großteil zwischen 6 und 10

## Notebook-/Präsentationsstruktur

Hybrid-Ansatz: Hypothesen-Mapping als roter Faden, dann
