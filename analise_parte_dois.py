# 3 - Transformar a resposta do modelo em uma lista de dicionários Python.
# 4 - Criar arquivo ( .csv ).
# 5 - Busque o arquivo csv e abra com pandas.

import json
import pandas as pd

with open("resenhasgpt.json", "r", encoding="utf-8") as arquivo:
	dados = json.load(arquivo)
	
resenhas = dados["reviews"]

tabela_resenhas = pd.DataFrame(resenhas)

#Salvando em .csv

tabela_resenhas.to_csv("resenhasgpt.csv", index=False, encoding="utf-8")

print("Arquivo .csv salvo com sucesso.")

# 5 - Busque o arquivo csv e abra com pandas

df = pd.read_csv("resenhasgpt.csv", encoding="utf-8")

print(df)