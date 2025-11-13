import pandas as pd

df = pd.read_csv(
    r'C:\Users\jmxd\OneDrive\Documentos\INATEL-Analise-de-Dados\Exercícios Cap 5\Ex2\dados.csv',
    index_col=0  # transforma A, B, C, D, E em índice
)

# Média dos elementos da coluna X que são menores que 30
media_x_menor_30 = df[df["X"] < 30]["X"].mean()
print("Media dos elementos menores que 30 da coluna X:", media_x_menor_30)

# Média dos elementos da linha D usando loc
media_linha_d_loc = df.loc["D"].mean()
print("Media da linha D com loc:", media_linha_d_loc)

# Média dos elementos da linha D usando iloc
media_linha_d_iloc = df.iloc[3].mean()
print("Media da linha D com iloc:", media_linha_d_iloc)

# Slicing do dataframe
df_reduzido = df.loc[["A", "C", "E"], ["X", "Y"]]
print("Dataframe reduzido:")
print(df_reduzido)

# Soma das colunas e linhas
print("Medias das colunas:")
print(df_reduzido.mean())
print("Medias das linhas:")
print(df_reduzido.mean(axis=1))
