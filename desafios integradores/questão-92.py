from datetime import datetime

produtos = ["P1", "P2"]

lotes = [
    ["L1", "P1", "2026-12-20", 10],
        ["L2", "P1", "2026-12-15", 5],
            ["L3", "P2", "2026-12-25", 8]
            ]

            pedidos = [
                ["P1", 8],
                    ["P2", 3],
                        ["P3", 2]
                        ]

                        data = input("Digite a data de referência (AAAA-MM-DD): ")

                        try:
                            data = datetime.strptime(data, "%Y-%m-%d")

                                for pedido in pedidos:
                                        produto = pedido[0]
                                                quantidade = pedido[1]

                                                        if produto not in produtos:
                                                                    print("Produto inexistente:", produto)

                                                                            else:
                                                                                        disponivel = 0

                                                                                                    for lote in lotes:
                                                                                                                    validade = datetime.strptime(lote[2], "%Y-%m-%d")

                                                                                                                                    if lote[1] == produto and validade >= data:
                                                                                                                                                        disponivel += lote[3]

                                                                                                                                                                    if quantidade > disponivel:
                                                                                                                                                                                    print("Pedido recusado:", produto, "- estoque insuficiente")

                                                                                                                                                                                                else:
                                                                                                                                                                                                                print("Pedido atendido:", produto)

                                                                                                                                                                                                                                
                                                                                                                                                                                                                                                lotes.sort(key=lambda x: (x[2], x[0]))

                                                                                                                                                                                                                                                                for lote in lotes:
                                                                                                                                                                                                                                                                                    validade = datetime.strptime(lote[2], "%Y-%m-%d")

                                                                                                                                                                                                                                                                                                        if lote[1] == produto and validade >= data:
                                                                                                                                                                                                                                                                                                                                if quantidade > 0:
                                                                                                                                                                                                                                                                                                                                                            retirar = min(quantidade, lote[3])

                                                                                                                                                                                                                                                                                                                                                                                        lote[3] -= retirar
                                                                                                                                                                                                                                                                                                                                                                                                                    quantidade -= retirar

                                                                                                                                                                                                                                                                                                                                                                                                                                                print("Retirado do lote:", lote[0], retirar)

                                                                                                                                                                                                                                                                                                                                                                                                                                                    print("\nESTOQUE FINAL:")

                                                                                                                                                                                                                                                                                                                                                                                                                                                        for lote in lotes:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                print(lote)

                                                                                                                                                                                                                                                                                                                                                                                                                                                                    print("\nLOTES VENCIDOS:")

                                                                                                                                                                                                                                                                                                                                                                                                                                                                        for lote in lotes:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                validade = datetime.strptime(lote[2], "%Y-%m-%d")

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        if validade < data:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    print(lote[0])

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    except ValueError:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        print("Data inválida!")