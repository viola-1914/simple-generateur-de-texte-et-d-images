# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import modele
import formes

app = Flask(__name__)
CORS(app)  # autorise les appels depuis React

# --- Route 1 : générer du texte ---
@app.route("/generer-texte", methods=["POST"])
def route_generer_texte():
    data        = request.get_json()
    mot         = data.get("mot", "peuple")
    nb_mots     = data.get("nb_mots", 20)
    temperature = data.get("temperature", 1.0)

    texte = modele.generer_texte(mot, nb_mots, temperature)
    return jsonify({"texte": texte})


# --- Route 2 : générer une forme (renvoie du SVG) ---
@app.route("/generer-forme", methods=["POST"])
def route_generer_forme():
    forme = request.json.get("forme")
    svg = formes.generer_svg(forme)
    return jsonify({"svg": svg, "forme": forme})


# --- Route 3 : liste des mots du vocabulaire ---
@app.route("/vocabulaire", methods=["GET"])
def route_vocabulaire():
    return jsonify({"mots": modele.vocabulaire})


# --- Route 4 : liste des formes disponibles ---
@app.route("/formes", methods=["GET"])
def route_formes():
    return jsonify({"formes": ["cercle", "carre", "tomate", "banane"]})


if __name__ == "__main__":
    app.run(debug=True, port=5000)