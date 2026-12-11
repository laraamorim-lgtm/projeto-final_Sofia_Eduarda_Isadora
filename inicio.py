import dados

def mostrar_inicio():
    print("\n===============================")
    print("CUIDE DO PIPO")
    print("\n===============================")

    print("Seu bichinho se chama", dados.nome_bichinho)
    print("Moedas:", dados.moedas)
    print("Saciedade:", dados.status[0], "|Energia:", dados.status[1], "|Felicidade:", dados.status[2], "|Higiene:", dados.status[3])

    print("Cuide dele, se divirta brincando e compra itens!")