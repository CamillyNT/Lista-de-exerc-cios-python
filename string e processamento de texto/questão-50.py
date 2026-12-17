texto = input("Digite uma palavra ou frase: ")

texto = texto.lower()

novo = ""

for letra in texto:
    if letra.isalnum():
            novo = novo + letra

            if novo == "":
                print("Texto sem conteúdo analisável")
                elif novo == novo[::-1]:
                    print("É palíndromo")
                    else:
                        print("Não é palíndromo")