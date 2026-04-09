import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask_cors import CORS
# app.py
from flask import Flask, render_template, request, redirect, url_for, flash , jsonify
from growcalc_core.models import GrowtopiaItem # Asumsi modul ini ada
from growcalc_core.orchestrator import GrowtopiaFarmCalculator # Asumsi modul ini ada
from growcalc_core.utils import format_duration # Asumsi modul ini ada
from growcalc_core.aggregator import FarmResultAggregator # Asumsi modul ini ada

app = Flask(__name__)
# Tambahkan ini untuk mengizinkan permintaan dari domain yang berbeda (CORS)
# Walaupun biasanya tidak perlu jika frontend dan backend berjalan di localhost yang sama, ini adalah praktik yang baik.
CORS(app) 

app.secret_key = "ganti-dengan-kunci-rahasia-anda"

# Hapus atau abaikan route lama untuk render_template dan redirect

# Endpoint utama (Opsional, untuk debug/halaman utama)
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
# Endpoint API baru untuk menerima multiple item dari Vue
@app.route("/api/calculate", methods=["POST"])
def calculate_api():
    try:
        # Menerima data JSON dari request (yang dikirim oleh Axios)
        data = request.get_json()
        items_data = data.get('items', [])
        
        calculated_results = []

        for item_input in items_data:
            # Mengonversi input dari Vue ke model backend
            item = GrowtopiaItem(
                name=item_input.get("name", "Item"),
                tree_rarity=int(item_input.get("tree_rarity", 1)),
                max_blocks_per_fruit=int(item_input.get("max_blocks", 1)), # Perhatikan 'max_blocks' dari Vue
                jumlah_pohon=int(item_input.get("jumlah_pohon", 0))
            )
            
            # Hanya hitung jika jumlah pohon > 0
            if item.jumlah_pohon > 0:
                calc = GrowtopiaFarmCalculator(item)
                result = calc.calculate()
                
                # Mengubah hasil menjadi dictionary
                result_dict = result.to_dict()
                result_dict["grow_time_readable"] = format_duration(result_dict.get("grow_time_seconds", 0))
                
                # Tambahkan ID agar Vue dapat melacaknya
                result_dict["id"] = item_input.get("id") 
                
                calculated_results.append(result_dict)

        # Mengembalikan array hasil dalam format JSON
        return jsonify(calculated_results)

    except Exception as e:
        # Mengembalikan pesan error jika terjadi masalah
        print(f"Error during calculation: {e}")
        return jsonify({"error": f"Terjadi kesalahan pada server: {e}"}), 500

if __name__ == "__main__":
    # Gunakan host '0.0.0.0' jika Anda menjalankan frontend di perangkat lain
    app.run(debug=True, host='127.0.0.1', port=5000)