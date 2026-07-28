# Data Preparation

**King County Housing Dataset** | Team: Norman & Akash | CRISP-DM Phase 3

Dieses Notebook bereitet den King-County-Housing-Datensatz so auf, dass er im Modeling-Meilenstein (07.07.26) zur Überprüfung von drei Hypothesen genutzt werden kann.

## Hypothesen-Mapping

| Hypothese | Braucht | Vorbereitungsschritt |
|---|---|---|
| **H1** Preissegmentierung | `price` | Ausreißer behandeln, Rechtsschiefe per Log-Transformation auflösen |
| **H2** Wohnfläche als Indikator | `sqft_living`, `price`, `grade` | Vergleichbar skalieren, Korrelationen nach Transformation neu prüfen |
| **H3** Bauqualität (Grade) | `grade`, `sqft_living`, `price` | `grade` als Ordinalskala behandeln, Luxussegment operationalisierbar machen |

## Ablauf

### 1. Datenqualität

- Prüfung auf fehlende Werte und Duplikate
- Korrektur des Ausreißers `bedrooms == 33` → `3` (Tippfehler, bestätigt durch `bathrooms`/`sqft_living`)
- Umgang mit 177 Mehrfachverkäufen: nur letzter Verkauf je Haus wird behalten (keine echten Duplikate, sondern Zeitreihen-Information)
- Erkennung von `yr_renovated = 0` als Platzhalterwert (~96 % der Fälle), nicht als echtes Jahr

### 2. Abgeleitete Merkmale

| Merkmal | Beschreibung |
|---|---|
| `sale_year`, `sale_month`, `sale_season` | Aus `date` geparst |
| `house_age` | `sale_year - yr_built` |
| `was_renovated` | Binäres Flag aus `yr_renovated`-Platzhalter |
| `price_per_sqft` | `price / sqft_living` |
| `price_segment` | Quartilsbasierte Kategorien: `budget`, `mid`, `premium`, `luxury` |

### 3. Transformation

- Log-Transformation von `price` und `sqft_living` zur Reduktion der Schiefe (Skew ≈4.0 → ~0 bzw. ≈1.5 → ~0)
- Standardisierung (`StandardScaler`) von `log_sqft_living`, `grade`, `log_price` für vergleichbare Wertebereiche
- `grade` wird bewusst als numerisches Merkmal behandelt, obwohl es eigentlich ordinal skaliert ist (Standardvorgehen bei vielen Stufen)

### 4. Re-EDA nach Transformation

- Korrelationsvergleich vor/nach Log-Transformation (`images/korrelation_vorher_nachher.png`)
- Boxplot der Preissegmente (`images/boxplot_preissegmente.png`)

### 5. Readiness-Check

Zusammenfassung, wofür der Datensatz je Hypothese bereit ist, plus Export als CSV.

## Tech-Stack

Python, pandas, numpy, matplotlib, seaborn, scipy.stats, scikit-learn (`StandardScaler`), Jupyter Notebook.

## Dateistruktur
