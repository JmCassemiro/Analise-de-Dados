import math

numero = float(input().strip())
print(f"Raiz Quadrada: {numero**0.5:.3f}")
print(f"Teto: {math.ceil(numero):.3f}")
print(f"Chão: {math.floor(numero):.3f}")
print(f"Parte Inteira: {int(numero)}")
