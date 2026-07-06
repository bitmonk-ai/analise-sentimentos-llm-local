# Desafio Final:

# 1 - Carregar um arquivo .txt, onde cada linha será um elemento de uma lista.

resenhas_gpt = []

with open("Resenhas_App_ChatGPT_limpo.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        resenhas_gpt.append(linha.strip("\n"))


# 2 - Manda-la ao modelo que você está rodando localmente para extrair, 
#     em formato JSON, onde cada item terá "usuário", "resenha original",
#     "resenha_pt", "avaliação" (Positiva, Negativa, Neutra).

import requests

resenhas_json = []

# modelo instalado pelo ollama no servidor Debian.
model = "qwen3.5:4b"

# Substitua pelo IP e pela porta do servidor Ollama
result = requests.post(
     "http://IP_DO_SERVIDOR:PORTA/api/generate",
     json={
          "model": model,
          "prompt": f"""Transforme em extensão .json, a lista {resenhas_gpt}, onde cada item terá: id, usuário, resenha original,
          resenha_pt, e avaliação sendo (Positiva, Negativa, Neutra.).

          Exemplo:
          "id": 39485494,
          "usuario": "Habimana Therese",
          "resenha_original": "This app is very important mas por vezes dá mentiras.",
          "revisao_pt": "Este aplicativo é muito importante, mas às vezes ele mente.",
          "avaliacao": "Neutra"
          """,
          "format": "json",
          "stream": False,
          "think": False,
          "options": {
              "num_predict": 6000
          }
     }
)

result = result.json()["response"]
resenhas_json.append(result)

print(resenhas_json)

# Salvando .json em pasta

import json

with open("resenhasgpt.json", "w", encoding="utf-8") as f:
    f.write(result)

print("Arquivo .json salvo com sucesso.")