from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

# Carregar modelo treinado
try:
    modelo = joblib.load("modelo.pkl")
    print("✅ Modelo carregado com sucesso!")
except FileNotFoundError:
    print("❌ modelo.pkl não encontrado! Rode o treinar.py antes de iniciar a API.")
    exit(1)

# Lista global para armazenar todos os alertas
alertas_acumulados = []

# Rota para retornar histórico + previsão do próximo semestre
@app.route("/previsao", methods=["GET"])
def previsao():
    historico = pd.DataFrame({
        "semestre": [1,2,3,4,5,6,7,8],
        "nota": [6.0,6.5,7.0,6.8,7.2,7.5,7.3,7.8],
        "frequencia": [80,82,85,80,88,90,85,92]
    })

    prox_semestre = pd.DataFrame({"semestre": [9]})
    previsao_futura = modelo.predict(prox_semestre)

    result = historico.to_dict(orient="list")
    result["nota"].append(round(previsao_futura[0][0],2))
    result["frequencia"].append(round(previsao_futura[0][1],2))
    result["semestre"].append(9)

    return jsonify(result)

# Rota para gerar alertas (POST ou GET)
@app.route("/alerta", methods=["POST", "GET"])
def alerta():
    novos_alertas = []

    if request.method == "POST":
        dados = request.get_json()
        nota = dados.get("nota", 0)
        frequencia = dados.get("frequencia", 0)
    elif request.method == "GET":
        nota = float(request.args.get("nota", 0))
        frequencia = float(request.args.get("frequencia", 0))

    if nota < 6.0:
        novos_alertas.append(f"⚠ Nota abaixo do esperado: {nota}")
    if frequencia < 80:
        novos_alertas.append(f"⚠ Frequência abaixo do esperado: {frequencia}")

    # Adiciona novos alertas ao histórico acumulado
    alertas_acumulados.extend(novos_alertas)

    return jsonify({"alertas": novos_alertas})

# Rota para buscar todos os alertas acumulados
@app.route("/alertas_todos", methods=["GET"])
def alertas_todos():
    return jsonify({"alertas": alertas_acumulados})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
