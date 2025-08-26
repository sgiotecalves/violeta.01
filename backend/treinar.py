import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib
import numpy as np

# Dados históricos fictícios (nota média e frequência por semestre)
dados = {
    "semestre": [1,2,3,4,5,6,7,8],
    "nota": [6.0, 6.5, 7.0, 6.8, 7.2, 7.5, 7.3, 7.8],
    "frequencia": [80, 82, 85, 80, 88, 90, 85, 92]
}

df = pd.DataFrame(dados)

# Previsão de nota e frequência para próximo semestre
X = df[["semestre"]]
y = df[["nota","frequencia"]]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

modelo = RandomForestRegressor()
modelo.fit(X_train, y_train)

# Salvar modelo
joblib.dump(modelo, "modelo.pkl")
print("✅ Modelo treinado com histórico e pronto para previsão futura!")
