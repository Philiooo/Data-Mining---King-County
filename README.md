# King County Housing — Kundensegmentierung mit Clusteranalyse  

Ein Data-Science-Projekt zur Marktsegmentierung von 21.436 Hausverkäufen im King County (USA) mittels unüberwachtem maschinellem Lernen, umgesetzt entlang des CRISP-DM-Prozessmodells.  

![Cluster-Ergebnis: k=3 vs. k=5](M5_v2/images/folie11_k3_vs_k5.png)  

## Projektziel  

Der King-County-Housing-Datensatz enthält Verkaufsdaten von über 21.000 Häusern samt Ausstattungsmerkmalen, Preis und Lage. Ziel war es, daraus trennscharfe Marktsegmente abzuleiten, die sich für gezieltes Immobilien-Marketing nutzen lassen — und zu prüfen, ob Wohnfläche tatsächlich der zentrale Preistreiber ist.  

## Ergebnisse im Überblick  

Drei Clustering-Verfahren (K-Means, GMM, HDBSCAN, ergänzend Ward) wurden auf einem finalen Feature-Set aus 7 z-standardisierten Wohnstandard-Merkmalen verglichen: `log_sqft_living`, `grade`, `price_per_sqft`, `house_age`, `bathrooms`, `condition`, `view`.  

- **Rechnerisches Optimum:** k = 3 Cluster   
- **Fachliche Entscheidung:** k = 5, da fünf Segmente dem Marketing deutlich mehr Ansatzpunkte bieten  
- **Die 5 Segmente:** Groß mit mittlerem Preisniveau · Kompakt, hochpreisig, älterer Bestand · Kompakt und günstig · Mittelgroß mit Aussicht · Mittelgroß, günstig, Top-Zustand  
- **Hypothesentest:** „Mehr Fläche = höherer Preis" ist teilweise bestätigt (Korrelation ρ = 0,644) — Fläche ist ein zentraler, aber nicht der einzige Preistreiber  

Alle Ergebnisse sind mit festem Seed (42) reproduzierbar. Der vollständige Ergebnis-Walkthrough mit allen Diagrammen steht in [`Meilenstein 5 (Evaluation)/Finale_Abgabe.md`](Meilenstein 5 (Evaluation)/Finale_Abgabe.md).  

## Methodik  

Das Projekt folgt den CRISP-DM-Phasen:  

| Phase | Ordner | Inhalt |  
|---|---|---|  
| Business Understanding | `Meilenstein 1 (Business Understanding)/` | Projektdefinition und Zielsetzung |  
| Data Understanding | `Meilenstein 2 (Data Understanding)/` | Explorative Datenanalyse, erste Clusteranalyse |  
| Data Preparation | `Meilenstein 3 (Data Preperation)/` | Datenaufbereitung |  
| Modeling & Evaluation | `Meilenstein 4 (Modelling)/` | Datengetriebene k-Bestimmung (6 Vote-Methoden), Cluster-Validierung (Hopkins-Statistik, PCA-3D vs. UMAP, Silhouette-Analyse), interaktive 3D-Visualisierung |  
| Evaluation | `Meilenstein 5 (Evaluation)/` | Finale Präsentation, alle Diagramme, interaktive 3D-Ansicht |  

## Tech-Stack  

Python 3.9+, pandas, numpy, scipy, scikit-learn, matplotlib, seaborn, UMAP, Plotly.  

## Ausführen  

\`\`\`bash  
pip install pandas numpy scipy scikit-learn matplotlib seaborn umap-learn plotly  

cd M5_v2   
python3 build_charts.py      # erzeugt alle Diagramme in M5_v2/images/  
python3 build_3d_html.py     # erzeugt die interaktive 3D-Ansicht  
\`\`\`  

Die Skripte lesen `M3/kingcounty/kc_house_data_prepared.csv` sowie `M5/m5_results.json` und `M5/labels.npy` über relative Pfade — die Repo-Struktur muss dafür erhalten bleiben.  

## Team  

Norman  · Akashdeep Kaur · Elias Neunzig · Philipp Eichner

Entstanden im Rahmen des Kurses *Data & Decision Making*, Sommersemester 2026.   

