from app import app, THEMEN


def test_startseite_zeigt_alle_drei_themen():
    response = app.test_client().get("/")

    assert response.status_code == 200
    for thema in THEMEN:
        assert thema.encode() in response.data
