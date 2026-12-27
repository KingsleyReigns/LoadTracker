from flask import Flask, render_template

from db import view_loads

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Load Tracker</h1><p><a href='/loads'>View past loads</a></p>"


@app.route("/loads")
def loads():
    rows = view_loads()
    return render_template("loads.html", loads=rows)


if __name__ == "__main__":
    app.run(debug=True)