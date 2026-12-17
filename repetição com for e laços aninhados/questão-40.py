n = int(input("Quantas temperaturas deseja informar? "))

if n <= 0:
    print("Erro! Digite uma quantidade positiva.")

    else:
        soma = 0

            for i in range(n):
                    temperatura = float(input("Digite a temperatura: "))

                            soma = soma + temperatura

                                    if i == 0:
                                                maior = temperatura
                                                            menor = temperatura

                                                                    else:
                                                                                if temperatura > maior:
                                                                                                maior = temperatura

                                                                                                            if temperatura < menor:
                                                                                                                            menor = temperatura

                                                                                                                                media = soma / n

                                                                                                                                    print("Soma:", soma)
                                                                                                                                        print("Média:", media)
                                                                                                                                            print("Maior temperatura:", maior)
                                                                                                                                                print("Menor temperatura:", menor)