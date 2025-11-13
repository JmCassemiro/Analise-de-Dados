while True:
    sexo = input().strip().upper()
    if sexo == "M":
        print("homem")
        break
    elif sexo == "F":
        print("mulher")
        break
    else:
        print("Caracter invalido")
