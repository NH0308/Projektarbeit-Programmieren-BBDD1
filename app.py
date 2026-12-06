from flask import Flask, render_template_string, request

from themen.schwerpunkt import (
    ermittle_ergebnis_bd1,
    ermittle_rechenweg_bd1,
    ermittle_uebungsaufgabe_bd1,
)


THEMEN = (
    "Zentrales ebenes Kräftesystem",
    "Auflagerreaktionen am Einfeldträger",
    "Schwerpunkt zusammengesetzter Flächen",
)

app = Flask(__name__)


@app.get("/")
def startseite():
    return render_template_string(
        """<!doctype html>
<html lang="de">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>TM Rechen- und Lerntool</title>
  </head>
  <body>
    <h1>TM Rechen- und Lerntool</h1>
    <p>Projektarbeit im Modul M05-BD1, Wintersemester 2026/27</p>
    <ul>{% for thema in themen %}<li>{{ thema }}</li>{% endfor %}</ul>
    <p><a href="/themen">Zur Themenübersicht</a></p>
  </body>
</html>""",
        themen=THEMEN,
    )


@app.get("/themen")
def themenuebersicht():
    return render_template_string(
        """<!doctype html>
<html lang="de">
  <head><meta charset="utf-8"><title>Themenübersicht</title></head>
  <body>
    <h1>Themenübersicht</h1>
    <ul>
      <li>Zentrales ebenes Kräftesystem</li>
      <li>Auflagerreaktionen am Einfeldträger</li>
      <li><a href="/themen/schwerpunkt">Schwerpunkt zusammengesetzter Flächen</a></li>
    </ul>
    <p><a href="/">Zur Landingpage</a></p>
  </body>
</html>"""
    )


SCHWERPUNKT_TEMPLATE = """<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Schwerpunkt zusammengesetzter Flächen</title>
  <style>
    :root { font-family: Arial, sans-serif; color: #17212b; }
    body { margin: 0; background: #f3f5f7; }
    header, main { max-width: 1180px; margin: auto; }
    header { display: flex; justify-content: space-between; align-items: center; padding: 18px 24px; }
    header a { color: #17212b; }
    main { display: grid; grid-template-columns: 1.15fr .85fr; gap: 18px; padding: 16px 24px 32px; }
    section { background: white; border: 1px solid #bdc7d0; border-radius: 8px; padding: 18px; }
    .teilflaeche { border-top: 1px solid #d9e0e6; padding: 14px 0; }
    .grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; }
    label { display: block; font-weight: bold; }
    input, select { box-sizing: border-box; width: 100%; margin-top: 5px; padding: 8px; border: 1px solid #8d99a5; border-radius: 4px; }
    table { width: 100%; border-collapse: collapse; margin-top: 12px; }
    th, td { border: 1px solid #cfd6dc; padding: 7px; text-align: left; }
    .actions { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }
    button { padding: 9px 12px; border: 1px solid #1f6fb2; border-radius: 4px; background: white; color: #1f6fb2; }
    .primary { background: #1f6fb2; color: white; }
    .grafik { height: 260px; border: 1px dashed #8793a0; background: #fafbfc; display: grid; place-items: center; }
    .ergebnis { margin: 14px 0; padding: 12px; border-left: 5px solid #1f6fb2; background: #edf5fb; }
    .fehler { padding: 12px; border-left: 5px solid #a11d33; background: #fff1f3; }
    .hinweis { color: #576575; }
    pre { white-space: pre-wrap; font-family: inherit; }
    @media (max-width: 850px) { main { grid-template-columns: 1fr; } .grid { grid-template-columns: 1fr 1fr; } }
  </style>
</head>
<body>
  <header>
    <strong>TM Rechen- und Lerntool</strong>
    <a href="/themen">Zur Themenübersicht</a>
  </header>
  <main>
    <section>
      <h1>Schwerpunkt zusammengesetzter Flächen</h1>
      <form method="post">
        <input type="hidden" name="anzahl" value="{{ teilflaechen|length }}">
        {% for teil in teilflaechen %}
        <div class="teilflaeche">
          <h2>Teilfläche {{ loop.index }}</h2>
          <div class="grid">
            <label>Form
              <select name="form_{{ loop.index0 }}">
                <option value="rechteck" {% if teil.form == 'rechteck' %}selected{% endif %}>Rechteck</option>
                <option value="dreieck" {% if teil.form == 'dreieck' %}selected{% endif %}>rechtwinkliges Dreieck</option>
                <option value="kreis" {% if teil.form == 'kreis' %}selected{% endif %}>Kreis</option>
              </select>
            </label>
            <label>Art
              <select name="art_{{ loop.index0 }}">
                <option value="voll" {% if teil.art == 'voll' %}selected{% endif %}>positive Fläche</option>
                <option value="aussparung" {% if teil.art == 'aussparung' %}selected{% endif %}>Aussparung</option>
              </select>
            </label>
            <label>Breite b [cm]<input name="b_{{ loop.index0 }}" value="{{ teil.b }}"></label>
            <label>Höhe h [cm]<input name="h_{{ loop.index0 }}" value="{{ teil.h }}"></label>
            <label>Radius r [cm]<input name="r_{{ loop.index0 }}" value="{{ teil.r }}"></label>
            <label>untere/links x [cm]<input name="x_{{ loop.index0 }}" value="{{ teil.x }}"></label>
            <label>untere/links y [cm]<input name="y_{{ loop.index0 }}" value="{{ teil.y }}"></label>
          </div>
        </div>
        {% endfor %}
        <div class="actions">
          <button type="submit" name="aktion" value="hinzufuegen">Teilfläche hinzufügen</button>
          <button type="submit" name="aktion" value="berechnen" class="primary">Schwerpunkt berechnen</button>
          <button type="submit" name="aktion" value="uebung">Neue Übungsaufgabe</button>
        </div>
      </form>

      {% if fehler %}
      <p class="fehler">{{ fehler }}</p>
      {% endif %}

      {% if ergebnis %}
      <h2>Teilflächentabelle</h2>
      <table>
        <thead><tr><th>Nr.</th><th>Teilfläche</th><th>Aᵢ [cm²]</th><th>xₛᵢ [cm]</th><th>yₛᵢ [cm]</th></tr></thead>
        <tbody>
        {% for item in ergebnis.teilflaechen %}
          <tr><td>{{ loop.index }}</td><td>{{ item.beschreibung }}</td><td>{{ "%.3f"|format(item.flaeche) }}</td><td>{{ "%.3f"|format(item.x) }}</td><td>{{ "%.3f"|format(item.y) }}</td></tr>
        {% endfor %}
        </tbody>
      </table>
      {% endif %}
    </section>

    <section>
      <h2>Ergebnis und Grafik</h2>
      <div class="grafik">
        {% if ergebnis %}
        <svg width="320" height="230" viewBox="-20 -20 320 230" role="img" aria-label="Skizze der Gesamtfläche und ihres Schwerpunkts">
          {% for item in grafik_teile %}
            {% if item.form == 'rechteck' %}
              <rect x="{{ item.x }}" y="{{ item.y }}" width="{{ item.b }}" height="{{ item.h }}" fill="{% if item.art == 'aussparung' %}#fff1f3{% else %}#dbeaf5{% endif %}" stroke="{% if item.art == 'aussparung' %}#a11d33{% else %}#365b78{% endif %}" stroke-width="2" {% if item.art == 'aussparung' %}stroke-dasharray="6,4"{% endif %}/>
            {% elif item.form == 'dreieck' %}
              <polygon points="{{ item.x }},{{ item.y }} {{ item.x + item.b }},{{ item.y }} {{ item.x }},{{ item.y + item.h }}" fill="{% if item.art == 'aussparung' %}#fff1f3{% else %}#dbeaf5{% endif %}" stroke="{% if item.art == 'aussparung' %}#a11d33{% else %}#365b78{% endif %}" stroke-width="2"/>
            {% elif item.form == 'kreis' %}
              <circle cx="{{ item.x }}" cy="{{ item.y }}" r="{{ item.r }}" fill="{% if item.art == 'aussparung' %}#fff1f3{% else %}#dbeaf5{% endif %}" stroke="{% if item.art == 'aussparung' %}#a11d33{% else %}#365b78{% endif %}" stroke-width="2" {% if item.art == 'aussparung' %}stroke-dasharray="6,4"{% endif %}/>
            {% endif %}
          {% endfor %}
          <circle cx="{{ grafik_sx }}" cy="{{ grafik_sy }}" r="5" fill="#a11d33"/>
          <line x1="{{ grafik_sx - 8 }}" y1="{{ grafik_sy }}" x2="{{ grafik_sx + 8 }}" y2="{{ grafik_sy }}" stroke="#a11d33"/>
          <line x1="{{ grafik_sx }}" y1="{{ grafik_sy - 8 }}" x2="{{ grafik_sx }}" y2="{{ grafik_sy + 8 }}" stroke="#a11d33"/>
          <text x="{{ grafik_sx + 8 }}" y="{{ grafik_sy - 8 }}">S</text>
        </svg>
        {% else %}
        <p class="hinweis">Die Grafik erscheint nach der Berechnung.</p>
        {% endif %}
      </div>

      {% if ergebnis %}
      <div class="ergebnis">
        <strong>A = {{ "%.3f"|format(ergebnis.gesamtflaeche) }} cm²</strong><br>
        <strong>xₛ = {{ "%.3f"|format(ergebnis.schwerpunkt_x) }} cm</strong><br>
        <strong>yₛ = {{ "%.3f"|format(ergebnis.schwerpunkt_y) }} cm</strong>
      </div>
      <h3>Rechenweg</h3>
      <pre>{% for zeile in rechenweg %}{{ zeile }}
{% endfor %}</pre>
      <p class="hinweis">Quelle: {{ ergebnis.quelle }}</p>
      {% endif %}

      {% if uebung %}
      <h3>Übungsmodus</h3>
      <p>{{ uebung.aufgabe }}</p>
      <form method="post">
        <input type="hidden" name="loesung_x" value="{{ uebung.loesung_x }}">
        <input type="hidden" name="loesung_y" value="{{ uebung.loesung_y }}">
        <label>xₛ [cm]<input name="eingabe_x" value="{{ eingabe_x }}"></label>
        <label>yₛ [cm]<input name="eingabe_y" value="{{ eingabe_y }}"></label>
        <div class="actions"><button type="submit" name="aktion" value="pruefen" class="primary">Antwort prüfen</button></div>
      </form>
      {% if uebungsmeldung %}<p>{{ uebungsmeldung }}</p>{% endif %}
      {% endif %}
    </section>
  </main>
</body>
</html>"""


@app.route("/themen/schwerpunkt", methods=["GET", "POST"])
def schwerpunktseite():
    standard = [{"form": "rechteck", "art": "voll", "b": "12,0", "h": "8,0", "r": "4,0", "x": "0", "y": "0"}]
    teilflaechen = standard
    ergebnis = None
    rechenweg = None
    fehler = None
    uebung = None
    uebungsmeldung = None
    eingabe_x = ""
    eingabe_y = ""
    grafik_teile = []
    grafik_sx = 0
    grafik_sy = 0

    if request.method == "POST":
        aktion = request.form.get("aktion")
        if aktion == "pruefen":
            uebung = {
                "aufgabe": "Berechne die x- und y-Koordinate des Rechteckschwerpunkts.",
                "loesung_x": request.form.get("loesung_x"),
                "loesung_y": request.form.get("loesung_y"),
            }
            eingabe_x = request.form.get("eingabe_x", "")
            eingabe_y = request.form.get("eingabe_y", "")
            try:
                x = float(eingabe_x.replace(",", "."))
                y = float(eingabe_y.replace(",", "."))
                sx = float(request.form["loesung_x"])
                sy = float(request.form["loesung_y"])
                if abs(x - sx) <= 0.01 and abs(y - sy) <= 0.01:
                    uebungsmeldung = "Richtig. Die Koordinaten liegen innerhalb der Toleranz."
                else:
                    uebungsmeldung = f"Leider falsch. Richtige Lösung: xₛ = {sx:.3f} cm, yₛ = {sy:.3f} cm."
            except (TypeError, ValueError):
                uebungsmeldung = "Bitte geben Sie für xₛ und yₛ jeweils eine Zahl ein."
        else:
            anzahl = int(request.form.get("anzahl", "1"))
            teilflaechen = []
            for i in range(anzahl):
                teilflaechen.append({
                    "form": request.form.get(f"form_{i}", "rechteck"),
                    "art": request.form.get(f"art_{i}", "voll"),
                    "b": request.form.get(f"b_{i}", ""),
                    "h": request.form.get(f"h_{i}", ""),
                    "r": request.form.get(f"r_{i}", ""),
                    "x": request.form.get(f"x_{i}", ""),
                    "y": request.form.get(f"y_{i}", ""),
                })
            if aktion == "hinzufuegen":
                teilflaechen.append({"form": "rechteck", "art": "voll", "b": "10", "h": "10", "r": "4", "x": "0", "y": "0"})
            elif aktion == "uebung":
                uebung = ermittle_uebungsaufgabe_bd1()
                teilflaechen = uebung["teilflaechen"]
            elif aktion == "berechnen":
                try:
                    ergebnis = ermittle_ergebnis_bd1(teilflaechen)
                    rechenweg = ermittle_rechenweg_bd1(teilflaechen)
                    grafik_teile = []
                    for teil in teilflaechen:
                        grafik_teile.append({
                            **teil,
                            "b": float(str(teil["b"]).replace(",", ".")),
                            "h": float(str(teil["h"]).replace(",", ".")),
                            "r": float(str(teil["r"]).replace(",", ".")),
                            "x": float(str(teil["x"]).replace(",", ".")),
                            "y": float(str(teil["y"]).replace(",", ".")),
                        })
                    grafik_sx = ergebnis["schwerpunkt_x"]
                    grafik_sy = ergebnis["schwerpunkt_y"]
                except (ValueError, KeyError) as exc:
                    fehler = str(exc)

    return render_template_string(
        SCHWERPUNKT_TEMPLATE,
        teilflaechen=teilflaechen,
        ergebnis=ergebnis,
        rechenweg=rechenweg,
        fehler=fehler,
        uebung=uebung,
        uebungsmeldung=uebungsmeldung,
        eingabe_x=eingabe_x,
        eingabe_y=eingabe_y,
        grafik_teile=grafik_teile,
        grafik_sx=grafik_sx,
        grafik_sy=grafik_sy,
    )


if __name__ == "__main__":
    app.run(debug=True)
