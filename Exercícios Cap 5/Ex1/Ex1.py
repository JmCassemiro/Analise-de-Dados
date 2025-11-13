# A popularidade das linguagens de programação varia com o passar dos anos, de acordo com a sua adequação às necessidades do momento.

# Vamos fazer um programa que leia estes dados das 3 linguagens mais populares em 2 anos consecutivos, e mostre algumas estatísticas:

# A porcentagem que elas juntas representam no mercado no primeiro e no segundo anos
# O crescimento/declínio de cada linguagem do primeiro para o segundo ano
# Os dados das linguagens que tiveram crescimento
# Se estas porcentagens de crescimento/declínio se mantiverem, qual seria a linguagem mais popular depois de 2 anos
# Entrada
# A entrada consiste do nome e da porcentagem de cada uma das 3 linguagens mais populares em 2 anos consecutivos.
import pandas as pd

df = pd.read_csv("linguagens.csv", delimiter=",")

# Participação das linguagens
total_ano1 = df[df["Ano"] == 1]["Valor"].sum()
total_ano2 = df[df["Ano"] == 2]["Valor"].sum()
print("Participacao das linguagens:")
print(f"Ano 1: {total_ano1:.2f}")
print(f"Ano 2: {total_ano2:.2f}\n")

# Crescimento das linguagens
print("Crescimento das linguagens:")
crescimento = {}
for linguagem in df["Linguagem"].unique():
    valor_ano1 = df[(df["Linguagem"] == linguagem) & (df["Ano"] == 1)]["Valor"].values[
        0
    ]
    valor_ano2 = df[(df["Linguagem"] == linguagem) & (df["Ano"] == 2)]["Valor"].values[
        0
    ]
    taxa = ((valor_ano2 - valor_ano1) / valor_ano1) * 100
    crescimento[linguagem] = taxa
    print(f"{linguagem}: crescimento = {taxa:.2f}%")
print()

# Linguagens que tiveram crescimento positivo
print("Linguagens que tiveram crescimento positivo:")
for linguagem, taxa in crescimento.items():
    if taxa > 0:
        dados = df[df["Linguagem"] == linguagem][["Linguagem", "Ano", "Valor"]]
        print(dados.to_string(index=False))
        print(f"Crescimento: {taxa:.2f}%")
print()

# Projeções para daqui a dois anos (corrigido)
# ...existing code...
print("Projeções para daqui a dois anos:")
projecoes = {}
for linguagem in df["Linguagem"].unique():
    valor_ano1 = df[(df["Linguagem"] == linguagem) & (df["Ano"] == 1)]["Valor"].values[
        0
    ]
    valor_ano2 = df[(df["Linguagem"] == linguagem) & (df["Ano"] == 2)]["Valor"].values[
        0
    ]
    taxa = (valor_ano2 - valor_ano1) / valor_ano1
    projecao = valor_ano2 * (1 + taxa) * (1 + taxa)
    projecoes[linguagem] = projecao
    print(f"{linguagem}: {projecao:.2f}")

mais_popular = max(projecoes, key=projecoes.get)
print(f"\nA linguagem mais popular será: {mais_popular}")
# ...existing code...
