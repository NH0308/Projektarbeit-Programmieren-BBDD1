# Entwurfsentscheidung - Wireframes

## Varianten

### Variante A: Arbeitsflächenansicht

Alle relevanten Bereiche werden auf einer Seite gezeigt: Themennavigation, Eingabe,
Teilflächentabelle, Systemgrafik und Ergebnis.

### Variante B: Geführter Ablauf

Die Aufgabe wird in vier Schritte gegliedert: System wählen, Teilflächen eingeben,
Eingaben prüfen und Ergebnis verstehen. Die Vorschau bleibt sichtbar.

## Ziele und Bewertungskriterien

Die Bewertung orientiert sich an den Konzeptzielen des Hauptthemas.

| Ziel | Kennwert | A: Arbeitsflächenansicht | B: Geführter Ablauf |
|---|---|---|---|
| Schnelle erste Lösung | Unter 5 Minuten ohne fremde Hilfe | ++ | + |
| Verständliche Eingabe | Alle Eingabegruppen ohne Erklärung auffindbar | + | ++ |
| Fehler vermeiden | Eingabeprüfung vor Berechnung sichtbar | + | ++ |
| Überblick über Berechnung | Tabelle und Rechenweg unmittelbar sichtbar | ++ | + |
| Auffindbarkeit | Themenwechsel und Zurück-Funktion in maximal 1 Klick | ++ | ++ |
| Geeignet für Übungsmodus | Ergebnis, Rückmeldung und Lösung getrennt | ++ | + |

Bewertungsskala: `++` sehr gut, `+` gut.

## Bewertung

Variante A bietet den schnellsten Überblick und unterstützt das Lernen besonders gut,
weil Eingabe, Tabelle, Grafik und Rechenweg nebeneinander sichtbar sind. Der Nachteil
ist eine dichtere Oberfläche; bei kleinen Bildschirmen oder neuen Nutzern kann die
Anzahl der Elemente überwältigend wirken.

Variante B erklärt den Ablauf klarer und reduziert Fehler, da jede Teilfläche in einem
geführtem Schritt eingegeben wird. Dafür benötigt der Nutzer zusätzliche Schritte und
die Tabelle sowie der vollständige Rechenweg sind nicht sofort vollständig sichtbar.

## Entscheidung

Gewählt wird **Variante A - Arbeitsflächenansicht**.

Begründung: Variante A erreicht das wichtigste Ziel, eine erste Übungsaufgabe unter
Zeitlimit verständlich lösen zu können, am besten. Sie erfüllt außerdem den geforderten
Direktvergleich von Eingabe, Teilflächentabelle, Grafik und Ergebnis. Variante B liefert
für spätere Umsetzungselemente gute Ideen für Eingabehilfen und wird teilweise übernommen:

- klare Beschriftung der Eingabefelder,
- sichtbarer Bearbeitungsschritt,
- verständliche Fehlermeldungsbereiche,
- Konsistenz bei Themennavigation und Zurück-Funktion.
