from app import app, THEMEN
import pytest

from themen.schwerpunkt import (
    ermittle_ergebnis_bd1,
    ermittle_rechenweg_bd1,
)


def test_startseite_zeigt_alle_drei_themen():
    response = app.test_client().get("/")

    assert response.status_code == 200
    for thema in THEMEN:
        assert thema.encode() in response.data


def test_schwerpunktseite_zeigt_eingabe_und_exercise():
    response = app.test_client().get("/themen/schwerpunkt")
    assert response.status_code == 200
    assert "Schwerpunkt zusammengesetzter Flächen".encode() in response.data
    assert "Teilfläche 1".encode() in response.data


def test_rechteck_schwerpunkt():
    teilflaechen = [{
        "form": "rechteck",
        "art": "voll",
        "b": "12",
        "h": "8",
        "r": "0",
        "x": "0",
        "y": "0",
    }]
    ergebnis = ermittle_ergebnis_bd1(teilflaechen)

    assert ergebnis["gesamtflaeche"] == pytest.approx(96)
    assert ergebnis["schwerpunkt_x"] == pytest.approx(6)
    assert ergebnis["schwerpunkt_y"] == pytest.approx(4)


def test_rechteck_mit_aussparung():
    teilflaechen = [
        {
            "form": "rechteck", "art": "voll",
            "b": "10", "h": "10", "r": "0", "x": "0", "y": "0",
        },
        {
            "form": "kreis", "art": "aussparung",
            "b": "0", "h": "0", "r": "2", "x": "6", "y": "6",
        },
    ]
    ergebnis = ermittle_ergebnis_bd1(teilflaechen)
    soll_ges = 100 - 4 * 3.141592653589793

    assert ergebnis["gesamtflaeche"] == pytest.approx(soll_ges)
    assert 4 < ergebnis["schwerpunkt_x"] < 5
    assert 4 < ergebnis["schwerpunkt_y"] < 5


def test_komma_und_punkt_werden_unterschiedlich_aber_richtig_akzeptiert():
    teilflaechen = [{
        "form": "rechteck", "art": "voll",
        "b": "1,5", "h": "2.0", "r": "0", "x": "0", "y": "0",
    }]
    ergebnis = ermittle_ergebnis_bd1(teilflaechen)
    assert ergebnis["gesamtflaeche"] == pytest.approx(3)
    assert ermittle_rechenweg_bd1(teilflaechen)
