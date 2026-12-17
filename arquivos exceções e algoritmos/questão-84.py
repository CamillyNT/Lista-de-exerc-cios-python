try:
        arquivo = open("nomes.txt", "r", encoding="utf-8")

            nomes = []

                for linha in arquivo:
                        nome = linha.strip()

                                if nome != "":
                                            nomes.append(nome)

                                                arquivo.close()

                                                    print("Nomes:", nomes)
                                                        print("Quantidade:", len(nomes))

                                                        except FileNotFoundError:
                                                            print("Arquivo não encontrado!")