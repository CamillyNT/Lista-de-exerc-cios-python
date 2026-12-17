arquivo = open("alunos.txt", "r", encoding="utf-8")

aceitos = []
rejeitados = []

linha_numero = 0

for linha in arquivo:
    linha_numero += 1

        dados = linha.strip().split(",")

            if len(dados) != 2:
                    rejeitados.append([linha_numero, "Formato incorreto"])

                        else:
                                nome = dados[0].strip()

                                        try:
                                                    nota = float(dados[1])

                                                                if nome == "":
                                                                                rejeitados.append([linha_numero, "Nome vazio"])

                                                                                            elif nota < 0 or nota > 10:
                                                                                                            rejeitados.append([linha_numero, "Nota fora da faixa"])

                                                                                                                        else:
                                                                                                                                        aceitos.append([nome, nota])

                                                                                                                                                except ValueError:
                                                                                                                                                            rejeitados.append([linha_numero, "Erro de conversão"])

                                                                                                                                                            arquivo.close()

                                                                                                                                                            print("Alunos aceitos:")

                                                                                                                                                            for aluno in aceitos:
                                                                                                                                                                print(aluno)

                                                                                                                                                                print("Alunos rejeitados:")

                                                                                                                                                                for erro in rejeitados:
                                                                                                                                                                    print(erro)

                                                                                                                                                                    print("Total de rejeições:", len(rejeitados))