# Finale Abgabe — Abschlusspräsentation: Marktsegmente im King County Immobilienmarkt

**Präsentation am 21.07.2026** · Team: Norman, Akash, Elias, Philipp

Dieser Ordner enthält genau das, was in der Präsentation steckt: den Foliensatz, die Projekt-Dokumentation und die Diagramme der Folien.

## Dateien

| Datei | Inhalt |
|---|---|
| `Abschlusspraesentation_DDM.pptx` | Der finale Foliensatz (15 Folien) |
| `Template_Project_Documentation_SoSe26_….xlsx` | Projekt-Dokumentation (CRISP-DM) inkl. Aufgabenverteilung |
| `build_charts.py` | Erzeugt exakt die 5 Folien-Diagramme in `images/` (`folieNN_*.png`) |
| `build_3d_html.py` / `segmente_3d.html` | Interaktive 3D-Ansicht (verlinkt auf Folie 12) |

## Die Präsentation im Schnelldurchlauf

**Folien 1–4 · Business Case & Hypothese**
King County (Seattle), alle Hausverkäufe 2014/15. Ziel: Käufergruppen anhand des Wohnstandards per Clustering identifizieren. Hypothese: „Größere Wohnfläche korreliert mit höherem Preis und höherer Bauqualität."

**Folien 5–7 · Daten & Features**
21.613 vollständige Datensätze, konsistent, versteckte Nullwerte aufgelöst. Neue Merkmale `house_age` und `price_per_sqft`. Finales Feature Set A+ (Folie 7): `log_sqft_living`, `grade`, `price_per_sqft`, `house_age`, `bathrooms`, `condition`, `view` — alle z-standardisiert.

**Folie 8 · Wie viele Cluster stecken in den Daten?**
*k-Diagnostik*
Silhouette (Maximum) und Davies-Bouldin (Minimum) zeigen beide auf die rote Linie: Das rechnerische Optimum liegt bei 3 Segmenten — gewählt haben wir trotzdem 5: deutlich mehr Ansatzpunkte fürs Marketing.

**Folie 9 · Welches Konzept liefert die besten Ergebnisse**
*Evaluation aller Verfahren*
K-Means gewinnt bei k=3 und k=5 auf beiden Qualitätsmaßen.

**Folie 10 · Verschiedene Methoden im Überblick**
*Methodenvergleich*
Gleiche Daten, drei Verfahren als Ähnlichkeitskarte — K-Means (rot umrandet) liefert die sauberste Trennung; HDBSCAN lässt fast ein Drittel der Häuser ohne Zuordnung.

**Folie 11 · Unterschied k=3 & k=5**
*k=3 vs k=5*
k=3 teilt den Markt nur grob; bei k=5 entstehen unterscheidbare Zielgruppen: Groß · mittleres Preisniveau, Kompakt · hochpreisig · älterer Bestand, Kompakt · günstig, Mittelgroß · mittleres Preisniveau · mit Aussicht, Mittelgroß · günstig · Top-Zustand.

**Folie 12 · 3D-Visualisierung K-Means**
Interaktiv: `segmente_3d.html` herunterladen und im Browser öffnen (oder direkt ansehen) — frei drehen und zoomen.

**Folie 13 · Hypothese im Check: Fläche, Preis, Qualität**
*H2-Scatter*
Korrelation Fläche–Preis 0,644: Der Trend ist klar, aber die Segmente liegen nicht auf einer Linie — Fläche ist ein zentraler Preistreiber, nicht der einzige.

**Folien 14–15 · Fazit & Empfehlung**
Hypothese teilweise bestätigt; 5 Segmente sind eine pragmatische Marketing-Entscheidung (Optimum lag bei 3). Daten aus 2014/15 — keine Aussagen über heutige Preise. Empfehlung: Segmente als Zielgruppen nutzen, Ansprache differenzieren, Daten anreichern und regelmäßig re-clustern.

## Reproduzieren

```bash
pip install pandas numpy scipy scikit-learn matplotlib seaborn umap-learn plotly

python3 build_charts.py     # -> images/*.png
python3 build_3d_html.py    # -> segmente_3d.html
```

Die Skripte lesen `../M3/kingcounty/kc_house_data_prepared.csv` sowie `../M5/m5_results.json` und `../M5/labels.npy` über relative Pfade — Repo-Struktur beibehalten. Seed 42, alle Ergebnisse reproduzierbar.
