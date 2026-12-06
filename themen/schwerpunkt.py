# Rechenkern M05-BD1-2627
import math
import random


QUELLENANGABE = (
    "Prof. Dr.-Ing. Michael Volz, Technische Mechanik 1 - Kapitel 4: Der Schwerpunkt, "
    "vorlesungsbegleitende Unterlagen, THWS, Seiten 7 und 10, Stand 21.11.2026."
)


def _zahl(text, feldname):
    if text is None or str(text).strip() == "":
        raise ValueError(f"{feldname}: Bitte einen Wert eingeben.")
    try:
        wert = float(str(text).strip().replace(",", "."))
    except (TypeError, ValueError):
        raise ValueError(f"{feldname}: Keine gültige Zahl.")
    if not math.isfinite(wert):
        raise ValueError(f"{feldname}: Keine gültige Zahl.")
    return wert


def ermittle_teilflaeche(teilflaeche):
    form = teilflaeche["form"]
    lage_x = _zahl(teilflaeche["x"], "x-Lage")
    lage_y = _zahl(teilflaeche["y"], "y-Lage")
    art = teilflaeche.get("art", "voll")

    if form == "rechteck":
        b = _zahl(teilflaeche["b"], "Breite b")
        h = _zahl(teilflaeche["h"], "Höhe h")
        if b <= 0 or h <= 0:
            raise ValueError("Breite und Höhe müssen größer als null sein.")
        flaeche = b * h
        schwerpunkt_x = lage_x + b / 2
        schwerpunkt_y = lage_y + h / 2
        beschreibung = f"Rechteck b = {b:g} cm, h = {h:g} cm"
    elif form == "dreieck":
        b = _zahl(teilflaeche["b"], "Grundseite b")
        h = _zahl(teilflaeche["h"], "Höhe h")
        if b <= 0 or h <= 0:
            raise ValueError("Grundseite und Höhe müssen größer als null sein.")
        flaeche = b * h / 2
        schwerpunkt_x = lage_x + b / 3
        schwerpunkt_y = lage_y + h / 3
        beschreibung = f"rechtwinkliges Dreieck b = {b:g} cm, h = {h:g} cm"
    elif form == "kreis":
        r = _zahl(teilflaeche["r"], "Radius r")
        if r <= 0:
            raise ValueError("Der Radius muss größer als null sein.")
        flaeche = math.pi * r ** 2
        schwerpunkt_x = lage_x + r
        schwerpunkt_y = lage_y + r
        beschreibung = f"Kreis r = {r:g} cm"
    else:
        raise ValueError("Unbekannte Teilflächenform.")

    if art == "aussparung":
        flaeche = -flaeche

    return {
        "form": form,
        "art": art,
        "beschreibung": beschreibung,
        "flaeche": flaeche,
        "x": schwerpunkt_x,
        "y": schwerpunkt_y,
    }


def ermittle_ergebnis_bd1(teilflaechen):
    if not teilflaechen:
        raise ValueError("Mindestens eine Teilfläche wird benötigt.")

    berechnete_flaechen = [
        ermittle_teilflaeche(teilflaeche) for teilflaeche in teilflaechen
    ]
    gesamtflaeche = sum(item["flaeche"] for item in berechnete_flaechen)
    if abs(gesamtflaeche) < 1e-10:
        raise ValueError("Die Gesamtfläche darf nicht null sein.")
    if gesamtflaeche <= 0:
        raise ValueError("Die Gesamtfläche muss größer als null sein.")

    moment_x = sum(item["flaeche"] * item["x"] for item in berechnete_flaechen)
    moment_y = sum(item["flaeche"] * item["y"] for item in berechnete_flaechen)
    schwerpunkt_x = moment_x / gesamtflaeche
    schwerpunkt_y = moment_y / gesamtflaeche

    return {
        "gesamtflaeche": gesamtflaeche,
        "moment_x": moment_x,
        "moment_y": moment_y,
        "schwerpunkt_x": schwerpunkt_x,
        "schwerpunkt_y": schwerpunkt_y,
        "teilflaechen": berechnete_flaechen,
        "quelle": QUELLENANGABE,
    }


def ermittle_rechenweg_bd1(teilflaechen):
    if isinstance(teilflaechen, dict):
        teilflaechen = teilflaechen.get("teilflaechen", [])

    ergebnis = ermittle_ergebnis_bd1(teilflaechen)
    zeilen = [
        "Gleichungen aus den vorlesungsbegleitenden Unterlagen:",
        "A = Summe(Ai),  xS = Summe(Ai · xi) / A,  yS = Summe(Ai · yi) / A.",
        "",
    ]

    for nr, item in enumerate(ergebnis["teilflaechen"], start=1):
        vorzeichen = "-" if item["art"] == "aussparung" else "+"
        zeilen.append(
            f"Teilfläche {nr}: {item['beschreibung']}; {vorzeichen}A{nr} = "
            f"{item['flaeche']:.6g} cm²"
        )
        zeilen.append(
            f"  Schwerpunkt: x{nr} = {item['x']:.6g} cm, "
            f"y{nr} = {item['y']:.6g} cm"
        )

    zeilen.extend([
        "",
        f"Gesamtfläche: A = {ergebnis['gesamtflaeche']:.6g} cm².",
        f"1. Moment: Summe(Ai · xi) = {ergebnis['moment_x']:.6g} cm³.",
        f"xS = {ergebnis['moment_x']:.6g} / {ergebnis['gesamtflaeche']:.6g} "
        f"= {ergebnis['schwerpunkt_x']:.6g} cm.",
        f"2. Moment: Summe(Ai · yi) = {ergebnis['moment_y']:.6g} cm³.",
        f"yS = {ergebnis['moment_y']:.6g} / {ergebnis['gesamtflaeche']:.6g} "
        f"= {ergebnis['schwerpunkt_y']:.6g} cm.",
        "",
        f"Quelle: {QUELLENANGABE}",
    ])
    return zeilen


def ermittle_uebungsaufgabe_bd1():
    teilflaechen = [{
        "form": "rechteck",
        "art": "voll",
        "b": str(random.randint(8, 16)),
        "h": str(random.randint(6, 12)),
        "r": "0",
        "x": str(random.randint(-2, 2)),
        "y": str(random.randint(-1, 3)),
    }]
    ergebnis = ermittle_ergebnis_bd1(teilflaechen)
    return {
        "aufgabe": (
            "Berechne die Schwerpunktlage eines Rechtecks. Die linke untere Ecke liegt "
            f"bei x = {teilflaechen[0]['x']} cm und y = {teilflaechen[0]['y']} cm."
        ),
        "teilflaechen": teilflaechen,
        "loesung_x": ergebnis["schwerpunkt_x"],
        "loesung_y": ergebnis["schwerpunkt_y"],
    }
