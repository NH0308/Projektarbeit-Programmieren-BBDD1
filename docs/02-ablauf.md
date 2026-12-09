# 2 Ablauf

Alle drei Themen haben Rechnen, Erklärung, Grafik und Übungsmodus. Die
Themenseiten sind deshalb gleich aufgebaut und gleich zu bedienen. Auf jeder Themenseite
wählt die Person zuerst, was sie tun will:

- **Aufgabe selbst eingeben**: Sie gibt eine eigene Aufgabe ein, z. B. aus einem
  Übungsblatt, und das Tool berechnet sie.
- **Übungsaufgabe stellen lassen**: Das Tool stellt eine Aufgabe mit zufälligen, sinnvollen
  Werten. Die Person rechnet selbst und gibt nur ihr Ergebnis ein.

Die Erklärung der Begriffe und Formeln mit Quelle ist auf jeder Themenseite aufrufbar.

## Use Case: Thema rechnen oder üben

| | |
|---|---|
| Akteur | Studierende/r (siehe Konzept, Nutzer) |
| Auslöser | Die Person will eine eigene Aufgabe nachrechnen oder für die Klausur üben. |
| Vorbedingung | Das Tool ist im Browser geöffnet. |
| Ergebnis | Die Person kennt Ergebnis und Rechenweg ihrer eigenen Aufgabe, oder sie hat eine Übungsaufgabe gelöst und eine Rückmeldung bekommen. |

**Hauptablauf: Aufgabe selbst eingeben**

1. Die Person öffnet die Startseite und wählt „Zur Themenübersicht“.
2. Sie wählt ein Thema.
3. Die Themenseite zeigt die Auswahl „Aufgabe selbst eingeben“ oder „Übungsaufgabe stellen
   lassen“. Die Person wählt „Aufgabe selbst eingeben“.
4. Sie gibt die Werte ihrer Aufgabe ein (siehe Tabelle unten). Bei Bedarf fügt sie weitere
   Elemente hinzu, z. B. eine weitere Kraft, Last oder Teilfläche.
5. Sie wählt „Berechnen“.
6. Das Tool zeigt das Ergebnis mit Einheit, die Grafik und den Rechenweg Schritt für Schritt.

**Alternativablauf A: Übungsaufgabe**

Schritt 1 und 2 wie im Hauptablauf, danach:

3. Die Person wählt „Übungsaufgabe stellen lassen“.
4. Das Tool zeigt eine Aufgabe mit zufälligen, sinnvollen Werten, mit Grafik und
   Aufgabentext.
5. Die Person rechnet und gibt ihr Ergebnis ein.
6. Das Tool prüft das Ergebnis mit einer Toleranz und meldet „richtig“ oder „falsch“.
7. Auf Wunsch zeigt das Tool den vollständigen Lösungsweg.
8. Die Person wählt „Neue Übungsaufgabe“ und macht mit Schritt 4 weiter. Sie kann auch zur
   Auswahl zurückkehren oder aufhören.

**Alternativablauf B: Fehleingabe**

Eine Fehleingabe kann auf beiden Wegen passieren: wenn die Person ihre eigene Aufgabe
berechnen lässt (Hauptablauf, Schritt 5) oder wenn sie ihr Ergebnis einer Übungsaufgabe
abschickt (Alternativablauf A, Schritt 5). Dann gilt:

1. Das Tool stellt fest, dass ein Feld leer ist, keine Zahl enthält oder einen unsinnigen
   Wert hat, z. B. eine negative Länge.
2. Das Tool zeigt eine Meldung, die das Feld und den Fehler nennt. Die Eingaben bleiben erhalten.
3. Die Person korrigiert den Wert und schickt die Eingabe erneut ab. Danach geht es im
   jeweiligen Ablauf normal weiter.

## Was je Thema eingegeben, geübt und gezeichnet wird

| Thema | Eigene Eingabe | Übungsaufgabe fragt nach | Grafik |
|---|---|---|---|
| 1 Zentrales ebenes Kräftesystem | bis zu fünf Kräfte mit Betrag und Richtungswinkel | Betrag und Richtung der Resultierenden | Lageplan und Kräfteplan |
| 2 Auflagerreaktionen am Einfeldträger | Spannweite, Kragarm, Einzellasten und Gleichstreckenlasten mit Lage | Auflagerkräfte A und B | Systemskizze mit Lasten und Auflagerkräften |
| 6 Schwerpunkt zusammengesetzter Flächen | Teilflächen (Rechteck, Dreieck, Kreis), auch als Aussparung, mit Maßen und Lage | Schwerpunktkoordinaten xₛ und yₛ | Fläche mit Teilflächen und Schwerpunkt |

## User Flow

Rechtecke sind Seiten oder Aktionen, Rauten sind Entscheidungen der Person oder Prüfungen
des Tools. Der Ablauf gilt für alle drei Themen gleich.

```mermaid
flowchart TD
    L[Landingpage] -->|Zur Themenübersicht| U[Themenübersicht]
    U -->|Thema wählen| T[Themenseite]
    T --> W{Was möchtest du tun?}
    T -.->|jederzeit| ER[Erklärung mit Quelle]

    W -->|Aufgabe selbst eingeben| E[Werte eingeben]
    E --> B[Berechnen]
    B --> P2{Eingaben gültig?}
    P2 -->|nein| F2[Fehlermeldung am Feld] --> E
    P2 -->|ja| R[Ergebnis, Grafik, Rechenweg]

    W -->|Übungsaufgabe stellen lassen| A[Zufallsaufgabe mit Grafik]
    A --> X[Ergebnis eingeben und prüfen]
    X --> P1{Eingabe gültig?}
    P1 -->|nein| F1[Fehlermeldung am Feld] --> X
    P1 -->|ja| K{Innerhalb der Toleranz?}
    K -->|ja| OK[Rückmeldung: richtig]
    K -->|nein| NO[Rückmeldung: falsch]
    OK --> S{Lösungsweg anzeigen?}
    NO --> S
    S -->|ja| LW[Lösungsweg] --> N
    S -->|nein| N{Neue Übungsaufgabe?}
    N -->|ja| A

    R --> Z{Weiter?}
    N -->|nein| Z
    Z -->|zur Auswahl| W
    Z -->|anderes Thema| U
    Z -->|Ende| END((Ende))
```
