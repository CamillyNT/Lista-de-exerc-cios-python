lista = [3, 1, 3, 2, 1]
nova_lista = []

for numero in lista:
    if numero not in nova_lista:
            nova_lista.append(numero)

            print("Lista original:", lista)
            print("Lista sem repetidos:", nova_lista)