# ex3.py
# Lê o nome do CSV pela entrada padrão, remove linhas com "?" nos medidores,
# converte para numérico e imprime médias e máximos.

import pandas as pd

# Nome do arquivo (ex.: dados1.csv ou dados2.csv)
arquivo = input().strip()

# Lê tudo como string para poder detectar "?"
# Se seu CSV usar ponto-e-vírgula, troque por: pd.read_csv(arquivo, dtype=str, sep=';')
df = pd.read_csv(arquivo, dtype=str)

cols = ["Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]

# Elimina linhas que tenham "?" em QUALQUER um dos medidores (dica do PDF)
linhas_com_interrog = (df[cols] == "?").any(axis=1)
df = df.loc[~linhas_com_interrog].copy()

# Converte as colunas de medidores para numérico (observação do enunciado)
df[cols] = df[cols].apply(pd.to_numeric)

# Calcula estatísticas
medias = df[cols].mean()
maximos = df[cols].max()

# Saída no formato pedido
print("Consumo médio do medidor 1:")
print(f"{medias['Sub_metering_1']:.2f}\n")

print("Consumo médio do medidor 2:")
print(f"{medias['Sub_metering_2']:.2f}\n")

print("Consumo médio do medidor 3:")
print(f"{medias['Sub_metering_3']:.2f}\n")

print("Consumo máximo do medidor 1:")
print(f"{maximos['Sub_metering_1']:.2f}\n")

print("Consumo máximo do medidor 2:")
print(f"{maximos['Sub_metering_2']:.2f}\n")

print("Consumo máximo do medidor 3:")
print(f"{maximos['Sub_metering_3']:.2f}")
