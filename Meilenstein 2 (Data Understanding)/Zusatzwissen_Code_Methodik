# Zusatzwissen — Code, Bibliotheken & Methodik

**KC House Data · K-Means Clustering · TH Köln DDM**

Alles, was nicht auf den Folien steht, aber trotzdem gefragt werden könnte.

## Inhaltsverzeichnis

- [1. Verwendete Bibliotheken](#1-verwendete-bibliotheken-python)
- [2. Code-Pipeline](#2-code-pipeline-schritt-für-schritt)
- [3. Wichtige Parameter im Code](#3-wichtige-parameter-im-code--warum-so)
- [4. Der K-Means Algorithmus](#4-der-k-means-algorithmus--wie-er-wirklich-funktioniert)
- [5. StandardScaler](#5-standardscaler--konkret-was-passiert)
- [6. Elbow-Methode](#6-elbow-methode--was-inertia-bedeutet)
- [7. Silhouette Score](#7-silhouette-score--wie-er-berechnet-wird)
- [8. PCA](#8-pca--was-die-achsen-bedeuten)
- [9. Datensatz](#9-datensatz--hintergrundinformation)
- [10. Limitationen](#10-limitationen--was-k-means-nicht-kann)
- [11. Typische Nachfragen](#11-typische-nachfragen--kurze-antworten)

## 1. Verwendete Bibliotheken (Python)

### pandas
Hauptbibliothek für Datentabellen in Python.

Benutzt für: CSV laden, Spalten auswählen, fehlende Werte prüfen, Mittelwerte berechnen.

\`\`\`python
pd.read_csv(...)                    # Datei laden
df[features].describe()             # deskriptive Statistik
df.groupby('zielgruppe').mean()     # Mittelwerte pro Gruppe
\`\`\`

### numpy
Mathematik- und Array-Bibliothek. Benutzt für numerische Berechnungen im Hintergrund (sklearn nutzt numpy intern).

### matplotlib
Grundlegende Plot-Bibliothek in Python.

Benutzt für: Boxplots (IDA), Histogramme, Elbow/Silhouette-Plot, PCA-Scatter.

\`\`\`python
plt.savefig(...)   # speichert Grafiken als PNG-Datei
\`\`\`

### seaborn
Aufbauend auf matplotlib, macht statistische Plots einfacher/schöner.

Benutzt für: Korrelations-Heatmap, Pairplot, Cluster-Boxplots.

\`\`\`python
sns.heatmap(corr, annot=True)   # farbige Korrelationsmatrix mit Zahlen
\`\`\`

### scikit-learn (sklearn)
Die wichtigste Bibliothek für Machine Learning in Python. Drei Module genutzt:

| Modul | Was es macht |
|---|---|
| `StandardScaler` | Skaliert alle Features auf Mittelwert 0, Std 1 |
| `KMeans` | Führt den K-Means-Algorithmus durch |
| `silhouette_score` | Berechnet den Silhouette Score |
| `PCA` | Reduziert Dimensionen für Visualisierung |

## 2. Code-Pipeline (Schritt für Schritt)

\`\`\`
1. Daten laden (CSV)
        ↓
2. IDA – Deskriptive Statistik (describe)
        ↓
3. IDA – Ausreißeranalyse (Boxplots)
        ↓
4. IDA/EDA – Histogramme (Verteilungen)
        ↓
5. EDA – Korrelationsmatrix (Heatmap)
        ↓
6. Feature-Auswahl + StandardScaler
        ↓
7. Elbow + Silhouette → k=4 wählen
        ↓
8. KMeans(k=4) → Cluster-Label für jeden Datenpunkt
        ↓
9. Cluster benennen (Logik: Preis + Zimmer)
        ↓
10. Visualisierungen: Pairplot, Boxplots, PCA
        ↓
11. Business Insights ausgeben
\`\`\`

## 3. Wichtige Parameter im Code — warum so?

**`random_state=42`**
K-Means startet mit zufälligen Anfangspunkten — ohne fixen Seed würde jeder Durchlauf leicht andere Cluster ergeben. `random_state=42` macht das Ergebnis reproduzierbar (gleicher Output bei jedem Ausführen). Die 42 hat keine besondere Bedeutung — ist Konvention in Data Science (Hitchhiker's Guide).

**`n_init=10`**
K-Means läuft 10 Mal mit verschiedenen Startpunkten und nimmt das beste Ergebnis. Schützt vor schlechten Zufalls-Startpunkten (lokale Minima). Ohne das könnte ein einzelner schlechter Start das Gesamtergebnis ruinieren.

**`k_range = range(2, 8)`**
Wir testen k von 2 bis 7, um die optimale Clusteranzahl zu finden. Unter 2 macht kein Sinn (1 Cluster = keine Segmentierung). Über 7 wären die Gruppen zu klein und schwer interpretierbar.

**Feature-Auswahl:** `['price', 'sqft_living', 'bedrooms', 'bathrooms', 'grade', 'condition']`
Nur 6 von ~20 verfügbaren Spalten. Warum diese? Statistisch relevant (hohe Korrelation mit Preis) + fachlich sinnvoll. Warum nicht z. B. Zipcode? Zipcode ist eine Kategorie, keine Zahl — hätte K-Means verzerrt. Warum nicht Baujahr? Schwächerer Zusammenhang mit Preis.

## 4. Der K-Means Algorithmus — wie er wirklich funktioniert

1. **Initialisierung:** Platziere k zufällige Mittelpunkte (Centroids)
2. **Zuweisung:** Weise jeden Datenpunkt dem nächsten Centroid zu (euklidische Distanz)
3. **Update:** Berechne neuen Centroid = Mittelwert aller Punkte im Cluster
4. **Wiederholung:** Schritt 2+3 wiederholen, bis sich die Centroids nicht mehr verändern

→ Konvergiert immer, aber nicht unbedingt zum globalen Optimum (deshalb `n_init=10`).

**Warum euklidische Distanz?**
K-Means
