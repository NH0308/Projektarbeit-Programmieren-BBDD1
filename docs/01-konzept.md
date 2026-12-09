# 1 Konzept

## Problem

Studierende im ersten Semester rechnen Aufgaben zur Statik meist von Hand. Fehler bei
Vorzeichen, Hebelarmen oder Aussparungen bemerken sie oft erst, wenn sie ihr Ergebnis mit
einer Musterlösung vergleichen. Viele Musterlösungen nennen nur das Endergebnis. Wer davon
abweicht, sieht nicht, in welchem Schritt der Fehler liegt.

Unser Tool setzt hier an: Auf jeder Themenseite wählt man, ob man eine eigene Aufgabe
eingibt, z. B. aus einem Übungsblatt, oder sich eine Übungsaufgabe mit zufälligen Werten
stellen lässt. Eigene Aufgaben berechnet das Tool und zeigt den Rechenweg mit Formel,
eingesetzten Zahlen und Zwischenergebnis. Übungsaufgaben prüft es mit einer Toleranz und
zeigt auf Wunsch den Lösungsweg.

## Nutzer

| | |
|---|---|
| Hauptnutzer | Studierende im 1. und 2. Semester Bauingenieurwesen, Modul Technische Mechanik 1 |
| Vorwissen | Grundformeln aus der Vorlesung bekannt, Tool unbekannt |
| Situation | Nacharbeiten der Übungen und Klausurvorbereitung, allein am Laptop im Browser |
| Ziel des Nutzers | eigenes Ergebnis prüfen, Fehler im Rechenweg finden, sicherer werden durch Üben |

## Themen

| Nr. | Thema | Umfang |
|---|---|---|
| 1 | Zentrales ebenes Kräftesystem | Eingabe mit Prüfung, Ergebnis, Rechenweg, Erklärung, Grafik, Übungsmodus |
| 2 | Auflagerreaktionen am Einfeldträger | Eingabe mit Prüfung, Ergebnis, Rechenweg, Erklärung, Grafik, Übungsmodus |
| 6 | Schwerpunkt zusammengesetzter Flächen | **Hauptthema**: Eingabe mit Prüfung, Ergebnis, Rechenweg, Erklärung, Grafik, Übungsmodus |

Pflicht wären Erklärung, Grafik und Übungsmodus nur beim Hauptthema. Wir bauen sie für
alle drei Themen (Erweiterung C „Voller Umfang“). So sind alle Themenseiten gleich
aufgebaut und gleich zu bedienen.

## Ziele

Die Ziele beziehen sich auf das Hauptthema, weil der Usability-Test dort stattfindet. Gemessen werden sie dort
(Schritt 7) mit drei Personen, die nicht am Projekt beteiligt sind. Das Ergebnis steht in
Schritt 8.

| Nr. | Ziel | Kennwert | Zielwert | Messung |
|---|---|---|---|---|
| Z1 | Schnell zur ersten Übung | Zeit vom Öffnen der Startseite bis zur ersten richtig gelösten Übungsaufgabe, ohne Hilfe | unter 5 Minuten bei 3 von 3 Personen | Stoppuhr |
| Z2 | Zusammengesetzte Fläche richtig eingeben | Personen, die eine vorgegebene Fläche aus zwei Teilflächen (eine davon Aussparung) ohne Hilfe so eingeben, dass das Ergebnis stimmt | 3 von 3 Personen, je höchstens eine Fehlermeldung, die die Person selbst behebt | Beobachtung, Ergebnis mit Sollwert vergleichen |
| Z3 | Rechenweg verstehen | richtig beantwortete Fragen zum angezeigten Rechenweg (z. B. „Warum ist die Fläche der Aussparung negativ?“, „Welcher Wert ist das statische Moment?“) | mindestens 2 von 2 Fragen bei 3 von 3 Personen | Nachfragen nach der Aufgabe |

Unabhängig von diesen Zielen gilt für die fachliche Richtigkeit: Bei allen Testfällen aus
Schritt 6 weicht das Ergebnis des Tools höchstens 0,1 % vom Sollwert ab.
