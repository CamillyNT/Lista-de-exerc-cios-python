agenda = {}

opcao = ""

while opcao != "4":

    print("\n--- AGENDA DE CONTATOS ---")
        print("1 - Cadastrar")
            print("2 - Consultar")
                print("3 - Excluir")
                    print("4 - Sair")

                        opcao = input("Escolha uma opção: ")

                            if opcao == "1":

                                    identificador = input("Digite o ID: ")

                                            if identificador == "":
                                                        print("ID não pode ser vazio!")

                                                                elif identificador in agenda:
                                                                            print("Esse ID já existe!")

                                                                                    else:
                                                                                                nome = input("Digite o nome: ")
                                                                                                            telefone = input("Digite o telefone: ")

                                                                                                                        agenda[identificador] = [nome, telefone]

                                                                                                                                    print("Contato cadastrado!")

                                                                                                                                        elif opcao == "2":

                                                                                                                                                identificador = input("Digite o ID: ")

                                                                                                                                                        if identificador in agenda:
                                                                                                                                                                    print("Nome:", agenda[identificador][0])
                                                                                                                                                                                print("Telefone:", agenda[identificador][1])

                                                                                                                                                                                        else:
                                                                                                                                                                                                    print("Contato não encontrado!")

                                                                                                                                                                                                        elif opcao == "3":

                                                                                                                                                                                                                identificador = input("Digite o ID: ")

                                                                                                                                                                                                                        if identificador in agenda:
                                                                                                                                                                                                                                    del agenda[identificador]
                                                                                                                                                                                                                                                print("Contato excluído!")

                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                    print("Contato não encontrado!")

                                                                                                                                                                                                                                                                        elif opcao == "4":
                                                                                                                                                                                                                                                                                print("Saindo da agenda...")

                                                                                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                                                                            print("Opção inválida!")