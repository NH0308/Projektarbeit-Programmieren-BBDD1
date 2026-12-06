from flask import Flask, render_template_string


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
  </body>
</html>""",
        themen=THEMEN,
    )


if __name__ == "__main__":
    app.run(debug=True)
