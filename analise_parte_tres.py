# 6 - Criar uma função que, dada uma lista de dicionários,
#     percorre a lista e faz 2 coisas:

#    (a) conta a quantidade de avaliações positivas, negativas e neutras.
#    (b) une cada item desta lista em uma variável tipo str com algum
#        separador.

import json

with open("resenhasgpt.json", "r", encoding="utf-8") as f:
    review_gpt = json.load(f)["reviews"]

print(review_gpt)

def quantity_analys(rev):
    Positiva = 0
    Negativa = 0
    Neutra = 0

    review_em_texto = []

    for review in rev:
        Avaliacao = review["avaliacao"]
        if Avaliacao == "Positiva":
            Positiva += 1
        elif Avaliacao == "Negativa":
            Negativa += 1
        elif Avaliacao == "Neutra":
            Neutra += 1

        review_texto = json.dumps(review, ensure_ascii=False)
        review_em_texto.append(review_texto)

    texto_unido = "\n---\n".join(review_em_texto)

    return Positiva, Negativa, Neutra, texto_unido

Positiva, Negativa, Neutra, texto_final = quantity_analys(review_gpt)

print("Positiva:", Positiva)
print("Negativa:", Negativa)
print("Neutra:", Neutra)

print("\nTexto unido:")
print(texto_final)

with open("juncao_de_texto_final.txt", "w", encoding="utf-8") as y:
    y.write(texto_final)

print("Arquivo .txt salvo com sucesso.")  