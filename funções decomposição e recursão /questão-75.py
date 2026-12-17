def celsius_para_fahrenheit(c):
        return c * 9 / 5 + 32

        def fahrenheit_para_celsius(f):
            return (f - 32) * 5 / 9


            opcao = input("1 - Celsius para Fahrenheit\n2 - Fahrenheit para Celsius\nEscolha: ")

            if opcao == "1":
                c = float(input("Digite a temperatura: "))
                    resultado = celsius_para_fahrenheit(c)
                        print("Resultado:", resultado)

                        elif opcao == "2":
                            f = float(input("Digite a temperatura: "))
                                resultado = fahrenheit_para_celsius(f)
                                    print("Resultado:", resultado)

                                    else:
                                        print("Opção inválida!")