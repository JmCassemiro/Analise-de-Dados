# Faça um programa que leia um número entre 1000 e 9999 e mostre na tela

# qual o número da unidade
# número da dezena
# número da centena
# E número do milhar
# Entrada
# A entrada consiste de um único inteiro entre 1000 e 9999.

# Saída
# Na saída, o programa deve mostrar os dígitos que correspondem às unidades, dezenas, centenas e milhares, como no exemplo abaixo.
numero = int(input().strip())
if numero < 1000 or numero > 9999:
    print("Número inválido")
else:
    unidade = numero % 10
    dezena = (numero // 10) % 10
    centena = (numero // 100) % 10
    milhar = (numero // 1000) % 10
    print(f"Unidade: {unidade}")
print(f"Dezena: {dezena}")
print(f"Centena: {centena}")
print(f"Milhar: {milhar}")
