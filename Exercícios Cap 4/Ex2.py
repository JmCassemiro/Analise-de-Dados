import numpy as np

entrada = list(map(int, input().split()))
N1, N2, N3, N4 = entrada

# Criar arrays para os números pares
array1 = np.array([i for i in range(min(N1, N2), max(N1, N2) + 1) if i % 2 == 0])
array2 = np.array([i for i in range(min(N3, N4), max(N3, N4) + 1) if i % 2 == 0])

# Concatenar os arrays
array_resultante = np.concatenate((array1, array2))

# Mostrar o array resultante em ordem crescente
print(np.sort(array_resultante))
