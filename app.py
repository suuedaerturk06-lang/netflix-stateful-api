from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Hafızada rezervasyonları tutacağız (stateful)
reservations = []

# Anasayfa
@app.route("/")
def index():
    return render_template("index.html", reservations=reservations)

# Koltuk rezervasyonu
@app.route("/reserve", methods=["POST"])
def reserve():
    data = request.json
    seat = data.get("seatNo")
    
    # Koltuk dolu mu kontrolü
    if any(r["seatNo"] == seat for r in reservations):
        return jsonify({"error": "Koltuk dolu"}), 409
    
    # Rezervasyonu kaydet
    reservations.append({
        "userId": data.get("userId"),
        "seatNo": seat,
        "price": data.get("price")
    })
    return jsonify({"message": "Rezervasyon yapıldı"}), 201

# Tüm rezervasyonları listele
@app.route("/reservations", methods=["GET"])
def get_reservations():
    return jsonify(reservations)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
