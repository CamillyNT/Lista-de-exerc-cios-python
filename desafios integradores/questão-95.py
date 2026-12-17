texto = input("Digite a expressão: ")
pos = 0

def numero():
    global pos

        while pos < len(texto) and texto[pos] == " ":
                pos += 1

                    inicio = pos

                        while pos < len(texto) and texto[pos].isdigit():
                                pos += 1

                                    if inicio == pos:
                                            raise ValueError("Número inválido")

                                                return int(texto[inicio:pos])


                                                def multiplicacao():
                                                    global pos

                                                        resultado = numero()

                                                            while True:
                                                                    while pos < len(texto) and texto[pos] == " ":
                                                                                pos += 1

                                                                                        if pos < len(texto) and texto[pos] == "*":
                                                                                                    pos += 1
                                                                                                                resultado = resultado * numero()

                                                                                                                        elif pos < len(texto) and texto[pos] == "/":
                                                                                                                                    pos += 1
                                                                                                                                                valor = numero()

                                                                                                                                                            if valor == 0:
                                                                                                                                                                            raise ZeroDivisionError

                                                                                                                                                                                        resultado = resultado / valor

                                                                                                                                                                                                else:
                                                                                                                                                                                                            break

                                                                                                                                                                                                                return resultado


                                                                                                                                                                                                                def soma():
                                                                                                                                                                                                                    global pos

                                                                                                                                                                                                                        resultado = multiplicacao()

                                                                                                                                                                                                                            while True:
                                                                                                                                                                                                                                    while pos < len(texto) and texto[pos] == " ":
                                                                                                                                                                                                                                                pos += 1

                                                                                                                                                                                                                                                        if pos < len(texto) and texto[pos] == "+":
                                                                                                                                                                                                                                                                    pos += 1
                                                                                                                                                                                                                                                                                resultado = resultado + multiplicacao()

                                                                                                                                                                                                                                                                                        elif pos < len(texto) and texto[pos] == "-":
                                                                                                                                                                                                                                                                                                    pos += 1
                                                                                                                                                                                                                                                                                                                resultado = resultado - multiplicacao()

                                                                                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                                                                                    break

                                                                                                                                                                                                                                                                                                                                        return resultado


                                                                                                                                                                                                                                                                                                                                        try:
                                                                                                                                                                                                                                                                                                                                            resultado = soma()

                                                                                                                                                                                                                                                                                                                                                while pos < len(texto) and texto[pos] == " ":
                                                                                                                                                                                                                                                                                                                                                        pos += 1

                                                                                                                                                                                                                                                                                                                                                            if pos != len(texto):
                                                                                                                                                                                                                                                                                                                                                                    raise ValueError

                                                                                                                                                                                                                                                                                                                                                                        print("Resultado:", resultado)

                                                                                                                                                                                                                                                                                                                                                                        except ZeroDivisionError:
                                                                                                                                                                                                                                                                                                                                                                            print("Erro: divisão por zero!")

                                                                                                                                                                                                                                                                                                                                                                            except ValueError:
                                                                                                                                                                                                                                                                                                                                                                                print("Expressão inválida!")