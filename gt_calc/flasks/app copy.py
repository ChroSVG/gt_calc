# app.py
from flask import Flask, render_template, request, redirect, url_for, flash , jsonify
from growcalc_core.models import GrowtopiaItem
from growcalc_core.orchestrator import GrowtopiaFarmCalculator
from growcalc_core.utils import format_duration
from growcalc_core.aggregator import FarmResultAggregator

app = Flask(__name__)
app.secret_key = "ganti-dengan-kunci-rahasia-anda"  # ganti jika production

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        name = request.form.get("name", "Item")
        tree_rarity = int(request.form.get("tree_rarity", 1))
        max_blocks_per_fruit = int(request.form.get("max_blocks_per_fruit", 1))
        jumlah_pohon = int(request.form.get("jumlah_pohon", 0))

        item = GrowtopiaItem(
            name=name,
            tree_rarity=tree_rarity,
            max_blocks_per_fruit=max_blocks_per_fruit,
            jumlah_pohon=jumlah_pohon
        )

        calc = GrowtopiaFarmCalculator(item)
        result = calc.calculate()

        data = result.to_dict()
        data["grow_time_readable"] = format_duration(data["grow_time_seconds"])
        return render_template("result.html", data=data)

    except Exception as e:
        flash(f"Terjadi kesalahan: {e}")
        return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
