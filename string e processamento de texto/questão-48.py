nome = input("Digite seu nome completo: ")

partes = nome.split()

if len(partes) == 0:
    print("Nome vazio")
    else:
        nome = " ".join(partes)
            print("Nome organizado:", nome)