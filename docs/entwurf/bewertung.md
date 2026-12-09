# 3 Entwurf

## Varianten

Beide Varianten liegen als klickbare Wireframes im Ordner `docs/entwurf/`, mit einer
Übersicht in `index.html`. Sie zeigen die Seite des Hauptthemas mit Navigation, Eingabe,
Grafik und Ergebnis.

### Variante A: Arbeitsflächenansicht (`variante-a.html`)

Alles steht auf einer Seite in drei Spalten:

- links die Themennavigation,
- in der Mitte zuerst die Auswahl „Aufgabe selbst eingeben“ oder „Übungsaufgabe stellen
  lassen“, danach die Eingabe mit Teilflächentabelle bzw. der Aufgabentext mit
  Ergebnisfeldern,
- rechts Grafik, Ergebnis und Rechenweg bzw. Rückmeldung und Lösungsweg.

Die Erklärung mit Quelle lässt sich oben in der Mitte aufklappen.

### Variante B: Geführter Ablauf (`variante-b.html`)

Die Bearbeitung ist in vier Schritte gegliedert: auswählen, Aufgabe, prüfen, Ergebnis und
Lösungsweg. Eine Schrittleiste zeigt, wo die Person steht. Im ersten Schritt wählt sie über
zwei große Karten zwischen eigener Aufgabe und Übungsaufgabe. Neben der Eingabe bleibt eine
Vorschau sichtbar, darunter steht eine Eingabehilfe. Die Erklärung mit Quelle lässt sich
über der Schrittansicht aufklappen.

## Bewertung gegen die Ziele

Bewertet wird, wie gut jede Variante die Ziele aus dem Konzept (`docs/01-konzept.md`)
voraussichtlich erreicht. Skala: `++` sehr gut, `+` gut, `o` neutral.

| Ziel | Kennwert (Kurzform) | A: Arbeitsfläche | B: Geführt | Begründung |
|---|---|---|---|---|
| Z1 Schnell zur ersten Übung | erste Übung unter 5 min | ++ | + | A: Übungsaufgabe mit einem Klick erreichbar. B: Der Weg führt erst durch die Schritte. |
| Z2 Fläche richtig eingeben | 3 von 3 ohne Hilfe richtig | + | ++ | B: Eingabehilfe und Prüfschritt vor der Berechnung. A: alle Felder auf einmal, dadurch dichter. |
| Z3 Rechenweg verstehen | 2 von 2 Fragen richtig | ++ | + | A: Eingabe, Tabelle und Rechenweg sind gleichzeitig sichtbar, der Zusammenhang ist direkt erkennbar. B: Der Rechenweg kommt erst im letzten Schritt. |
| Gleiche Bedienung aller Themen | Aufbau auf Themen 1 und 2 übertragbar | ++ | o | A passt auch für Themen mit wenigen Eingaben. Bei B wären die vier Schritte für Thema 1 und 2 künstlich. |
| Themenwechsel | Übersicht und Zurück mit 1 Klick | ++ | ++ | Beide haben eine feste Navigation oben. |

## Entscheidung

Gewählt wird **Variante A: Arbeitsflächenansicht**.

Begründung: A schneidet bei zwei von drei Zielen besser ab (Z1, Z3) und lässt sich
unverändert auf alle drei Themen übertragen. Das verlangt die Aufgabenstellung: Die Seiten
aller Themen sind gleich aufgebaut.

Die Schwäche von A liegt bei Z2, weil die Eingabe dicht ist. Deshalb übernehmen wir aus B:

- jedes Feld klar beschriftet, mit Einheit,
- eine kurze Eingabehilfe zum Koordinatenursprung,
- Fehlermeldungen, die das betroffene Feld nennen,
- Aussparungen in der Grafik gestrichelt dargestellt.

Ob Z2 damit erreicht wird, prüft der Usability-Test (Schritt 7).
