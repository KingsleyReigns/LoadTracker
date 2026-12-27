from flask import Flask, render_template, abort

from db import view_loads,get_load

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Load Tracker</h1><p><a href='/loads'>View past loads</a></p>"


@app.route("/loads")
def loads():
    rows = view_loads()
    return render_template("loads.html", loads=rows)

@app.route("/loads/<number>")
def load(number):
    row = get_load(number)
    if row is None:
        abort(404, description=f"There is no load {number}.")
    return f"Load {row[0]}: {row[2]} to {row[3]}"


if __name__ == "__main__":
    app.run(debug=True)