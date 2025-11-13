distancia = int(input())
if distancia <= 200:
    preco = distancia * 0.50
else:
    preco = distancia * 0.45
print(f"{preco:.2f}")
