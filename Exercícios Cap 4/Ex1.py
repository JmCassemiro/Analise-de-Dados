import numpy as np

# Array 1: preenchido automaticamente com 1
array1 = np.ones(8, dtype=int)

# Array 2: números digitados pelo usuário (0 a 9)
entrada = list(map(int, input().split()))
array2 = np.array(entrada)

# Array 3: soma dos dois arrays
array3 = array1 + array2

# Soma dos elementos do array resultante
soma = np.sum(array3)

# Impressões
print("Array resultante da soma:")
print(array3)

print("\nSoma de todos os elementos:")
print(soma)

# Remodelagem dependendo da soma
if soma >= 40:
    matriz = array3.reshape(4, 2)
    print("\nMatriz (4 x 2):")
else:
    matriz = array3.reshape(2, 4)
    print("\nMatriz (2 x 4):")

print(matriz)
