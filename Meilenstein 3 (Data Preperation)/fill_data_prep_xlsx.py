import openpyxl

PATH = "Template_Project_Documentation_SoSe26_Norman&Akash.xlsx"

answers = {
    2: (
        "Ja. Nach der Aufbereitung ist der Datensatz (kc_house_data_prepared.csv, "
        "21.436 Zeilen, 33 Spalten) modellierungsreif: keine fehlenden Werte, keine "
        "echten Duplikate (177 Mehrfachverkäufe wurden auf den jeweils letzten Verkauf "
        "reduziert), der bedrooms=33-Tippfehler wurde korrigiert, stark schiefe "
        "Verteilungen (price, sqft_living) wurden log-transformiert und die für "
        "H1-H3 zentralen Vergleichsmerkmale (log_sqft_living, grade, log_price) wurden "
        "z-standardisiert. Eine Readiness-Check-Tabelle ordnet jeder Hypothese (H1-H3) "
        "konkrete, modellierungsfertige Spalten zu."
    ),
    3: (
        "Die Daten kombinieren mehrere Skalenniveaus: Nominal (zipcode als reiner "
        "Identifikator, sale_season), Ordinal (grade 1-13, King-County-Bewertungsschema "
        "für Bauqualität - Reihenfolge bedeutsam, Abstände nicht zwingend gleich groß; "
        "price_segment budget/mid/premium/luxury aus Preis-Quartilen) sowie "
        "Intervall-/Verhältnisskala (price in USD, sqft_living/sqft_lot in sqft, "
        "bedrooms/bathrooms als Zähldaten, house_age in Jahren, price_per_sqft in "
        "USD/sqft). Physisch/wirtschaftlich: price ist der Verkaufspreis "
        "(75.000-7.700.000 $), sqft_living die Wohnfläche, grade die Bauqualität "
        "(Großteil zwischen 6 und 10), house_age das Gebäudealter zum Verkaufszeitpunkt "
        "(0-115 Jahre). grade wird trotz Ordinalskala wie numerisch behandelt "
        "(Standardvorgehen bei vielen Stufen), was explizit dokumentiert ist, da es "
        "H3 direkt betrifft."
    ),
    4: (
        "price ist stark rechtsschief (Skew ≈ 4,0 - viele günstige Häuser, langer "
        "Schwanz zu Luxusvillen). sqft_living ist moderat rechtsschief (Skew ≈ 1,5). "
        "price_per_sqft ist ebenfalls rechtsschief (Skew ≈ 1,25). house_age ist "
        "annähernd symmetrisch (Skew ≈ 0,47, kein Transformationsbedarf). grade "
        "konzentriert sich glockenförmig zwischen 6 und 10. was_renovated ist stark "
        "unausgeglichen (96 % / 4 %, nur 910 von 21.436 Häusern renoviert). sale_season "
        "zeigt saisonale Schwankungen (Frühling am stärksten mit 6.499 Verkäufen, "
        "Winter am schwächsten mit 3.679). price_segment ist per Konstruktion "
        "(Quartile) gleichverteilt (~5.360 Häuser pro Segment)."
    ),
    5: (
        "Ein klarer Dateneingabefehler wurde gefunden: ein Haus mit bedrooms=33 bei nur "
        "1.620 sqft Wohnfläche und 1,75 Bädern - physisch unplausibel, korrigiert auf "
        "bedrooms=3 (vermutlich Tippfehler 3->33). Extreme Preiswerte (Luxusvillen bis "
        "7,7 Mio $) wurden bewusst NICHT als Ausreißer entfernt, da sie für H1 "
        "(Preissegmentierung) und H3 (Luxussegment) inhaltlich relevant sind - "
        "stattdessen wurde die Rechtsschiefe per Log10-Transformation aufgelöst (Skew "
        "price 4,04 -> 0,45; sqft_living 1,47 -> -0,04). 177 mehrfach verkaufte Häuser "
        "(gleiche id) wurden nicht als Duplikate behandelt, sondern als reale "
        "Mehrfachbeobachtungen erkannt; für die Querschnittsanalyse wurde je Haus nur "
        "der letzte Verkauf behalten (21.613 -> 21.436 Zeilen)."
    ),
    6: (
        "Die 177 Mehrfachverkäufe (jeweils ältere Verkäufe von Häusern mit "
        "Mehrfach-id) wurden entfernt, um eine echte Querschnittsanalyse (1 Zeile = "
        "1 Haus) zu ermöglichen - eine bewusste Datenselektionsentscheidung, kein "
        "Datenqualitätsproblem. Sampling der Gesamtmenge war nicht nötig (21.613 "
        "Zeilen sind handhabbar; t-SNE wurde nur aus Performancegründen auf einer "
        "Stichprobe von 6.000 Punkten berechnet). Inhaltlich wurde bislang keine "
        "Spalte komplett verworfen - id und das Rohdatum date wurden aber durch "
        "aussagekräftigere abgeleitete Merkmale (sale_year/month/season, house_age) "
        "ergänzt. zipcode wurde als Referential Attribute identifiziert, aber (noch) "
        "nicht zur Anreicherung mit externen Daten genutzt - als Option für den "
        "Modeling-Meilenstein dokumentiert."
    ),
    7: (
        "Durch Log10-Transformation von price und sqft_living wurde die Rechtsschiefe "
        "deutlich reduziert (price: Skew 4,04 -> 0,45; sqft_living: 1,47 -> -0,04), "
        "wodurch Korrelationen und Boxplots aussagekräftiger werden. Durch "
        "Z-Standardisierung von log_sqft_living, grade und log_price (Mittelwert 0, "
        "Std 1) wurden die sehr unterschiedlichen Wertebereiche angeglichen, sodass "
        "kein Merkmal ein distanzbasiertes Modell allein wegen seiner Zahlengröße "
        "dominiert. Zusätzlich wurden 7 neue, fachlich begründete Merkmale gebildet "
        "(siehe Frage 11), die Informationen explizit machen, die ein Algorithmus aus "
        "den Rohdaten nicht selbst ableiten würde (z. B. Quotient price_per_sqft, "
        "Alter statt Baujahr)."
    ),
    8: (
        "Für distanzbasierte/lineare Verfahren (Clustering, Regression, "
        "PCA/UMAP/t-SNE) wurden die zentralen numerischen Merkmale log-transformiert "
        "und z-standardisiert (log_sqft_living_z, grade_z, log_price_z), damit alle "
        "auf vergleichbarer Skala liegen. grade wird trotz Ordinalskala als "
        "numerisch behandelt (Standard bei 13 Stufen), was explizit dokumentiert "
        "wurde. Kategoriale Merkmale (price_segment mit 4 Stufen "
        "budget/mid/premium/luxury, sale_season mit 4 Stufen) liegen aktuell als "
        "String-Kategorien vor und müssten für die meisten ML-Modelle noch "
        "one-hot- bzw. ordinal-kodiert werden - das ist im Modeling-Meilenstein "
        "vorgesehen, je nachdem ob price_segment als Zielgröße (Klassifikation) oder "
        "als Vergleichsmerkmal genutzt wird. was_renovated liegt bereits binär (0/1) "
        "vor und ist direkt nutzbar."
    ),
    9: (
        "Ja - genau das leistet die Z-Standardisierung (StandardScaler) der drei "
        "zentralen Vergleichsmerkmale log_sqft_living, grade und log_price: alle drei "
        "haben danach Mittelwert 0 und Standardabweichung 1 und sind dadurch direkt "
        "miteinander vergleichbar, unabhängig von ihrer ursprünglichen Einheit (sqft, "
        "Bewertungsstufe, USD). Korrelationskoeffizienten selbst sind skaleninvariant "
        "und ändern sich durch die Standardisierung nicht - sie dient ausschließlich "
        "der Vergleichbarkeit für distanzbasierte Modelle (z. B. UMAP/t-SNE, die "
        "direkt auf den _z-Spalten arbeiten)."
    ),
    10: (
        "Im Datensatz gibt es keine fehlenden Werte (df.isna().sum().sum() == 0) und "
        "keine vollständigen Duplikate - das wurde explizit geprüft und dokumentiert. "
        "Allerdings wurde ein 'verstecktes' Missing-Value-Muster identifiziert: "
        "yr_renovated = 0 bei ~96 % der Objekte ist kein echtes Renovierungsjahr 0, "
        "sondern ein Platzhalterwert für 'nie renoviert' (analog zu 9999-Codes). "
        "Dieser wurde nicht imputiert, sondern bewusst in ein eigenes binäres Merkmal "
        "was_renovated (0/1) überführt, da eine Imputation eines 'Renovierungsalters' "
        "für 96 % der Fälle nicht sinnvoll möglich wäre (massive Imputation nötig, "
        "keine belastbare Grundlage)."
    ),
    11: (
        "Sieben neue Merkmale wurden gebildet: house_age (Verkaufsjahr - yr_built, "
        "[H2/H3]) ersetzt das Kalenderjahr durch eine modellierbare Altersgröße; "
        "was_renovated (binäres Flag aus yr_renovated, [Datenqualität]) macht den "
        "Platzhalterwert explizit nutzbar; price_per_sqft (price/sqft_living, "
        "[H1/H2]) ist ein Quotient, den ein Algorithmus nicht selbst bildet, und "
        "macht Häuser unterschiedlicher Größe vergleichbar; sale_year/sale_month/"
        "sale_season (aus date, [explorativ]) machen Saisonalität nutzbar; "
        "price_segment (Quartile von price -> budget/mid/premium/luxury, [H1/H2]) "
        "operationalisiert H1 als Zielgröße. Zusätzlich sind log_price, "
        "log_sqft_living sowie deren standardisierte Varianten (log_price_z, "
        "log_sqft_living_z, grade_z [H2/H3]) direkt modellierungsfertige Versionen "
        "der zentralen Hypothesen-Merkmale. Nicht umgesetzt, aber als Option "
        "dokumentiert: eine Anreicherung über zipcode (Referential Attribute) mit "
        "externen Lage-/Einkommensdaten."
    ),
}

wb = openpyxl.load_workbook(PATH)
ws = wb["Data Preparation"]

for row, text in answers.items():
    ws[f"B{row}"] = text

wb.save(PATH)
print("Data Preparation tab filled:", sorted(answers.keys()))
