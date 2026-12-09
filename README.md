# TM Rechen- und Lerntool

Webanwendung zum Rechnen und Üben in der Technischen Mechanik 1, für Studierende im ersten
und zweiten Semester. Das Tool berechnet eigene Aufgaben mit Rechenweg Schritt für Schritt
und stellt Übungsaufgaben mit zufälligen Werten, deren Ergebnis es prüft.

Projektarbeit im Modul M05 Programmieren, BD1, Wintersemester 2026/27, THWS.

## Team

- Nils Hofmann (GitHub: NH0308)
- Nicolas Will (GitHub: niclaswl06)

## Themen

| Nr. | Thema | Status |
|---|---|---|
| 1 | Zentrales ebenes Kräftesystem | in Arbeit |
| 2 | Auflagerreaktionen am Einfeldträger | in Arbeit |
| 6 | Schwerpunkt zusammengesetzter Flächen (Hauptthema) | Berechnung, Grafik, Rechenweg und Übungsaufgabe vorhanden |

## Installation und Start

Voraussetzung: Python 3.11 oder neuer. Alle Befehle werden im Projektordner ausgeführt.

### Windows (PowerShell)

1. Virtuelle Umgebung anlegen:
   ```powershell
   py -m venv .venv
   ```
   `py` ist der Python-Starter, der mit Python von python.org installiert wird. Ohne ihn
   `python -m venv .venv` verwenden.
2. Virtuelle Umgebung aktivieren:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   Am Anfang der Eingabezeile steht danach `(.venv)`.
   Falls PowerShell das Skript blockiert, einmalig
   `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` ausführen und Schritt 2 wiederholen.
3. Bibliotheken installieren:
   ```powershell
   pip install -r requirements.txt
   ```
4. Anwendung starten:
   ```powershell
   python app.py
   ```

### macOS und Linux (Terminal)

1. `python3 -m venv .venv`
2. `source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `python app.py`

Die Anwendung ist danach im Browser unter http://127.0.0.1:5000 erreichbar. Beenden mit
`Strg + C` im Terminal.

### Tests

Bei aktivierter virtueller Umgebung:

```
python -m pytest
```

Die Tests in `test_themen.py` prüfen die Rechenergebnisse ohne Oberfläche.

## Verwendete Bibliotheken

| Bibliothek | Zweck |
|---|---|
| Flask | Webanwendung und Seiten im Browser |
| pytest | automatische Tests der Rechenergebnisse |
| matplotlib | in `requirements.txt` eingetragen, wird derzeit nicht verwendet |

Die Grafiken werden direkt als SVG im HTML erzeugt.

## Bedienung

1. Auf der Startseite „Zur Themenübersicht“ wählen.
2. In der Themenübersicht ein Thema anklicken.
3. Werte eingeben. Dezimalzahlen dürfen mit Komma oder Punkt geschrieben werden.
4. „Berechnen“ wählen. Das Tool zeigt Ergebnis, Grafik und Rechenweg.
5. Zum Üben „Neue Übungsaufgabe“ wählen, das eigene Ergebnis eingeben und prüfen lassen.

![Schwerpunkt einer Fläche: Eingabe links, Grafik, Ergebnis und Rechenweg rechts](docs/bilder/schwerpunkt.png)

## Weiteres Thema ergänzen

1. Im Ordner `themen` eine neue Datei anlegen, z. B. `themen/kragtraeger.py`.
2. Erste Zeile der Datei: `# Rechenkern M05-BD1-2627`.
3. Darin die Funktionen `ermittle_ergebnis_bd1` (Berechnung) und `ermittle_rechenweg_bd1`
   (Rechenweg) mit Parametern und Rückgabewert schreiben, wie in den vorhandenen Modulen.
   Die Datei enthält keinen Code für die Oberfläche.
4. In `app.py` den Namen des Themas in die Liste `THEMEN` eintragen.
5. In `app.py` eine Seite für das Thema ergänzen, die die beiden Funktionen aufruft.
6. In `test_themen.py` mindestens zwei Testfälle mit Sollwert ergänzen und
   `python -m pytest` ausführen.

Die vorhandenen Themenmodule bleiben dabei unverändert.

## Dokumentation

Die Projektdokumentation liegt im Ordner [`docs`](docs/README.md).
