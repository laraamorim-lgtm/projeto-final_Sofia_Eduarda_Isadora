from dados import itens, inventario, status, limitar_status
from salvar import salvar_progresso
from lib import ler_inteiro


def mostrar_inventario():
    print("\n--- INVENTÁRIO ---")

    if len(inventario) == 0:
        print("Seu inventário está vazio.")
        return

    for linha in inventario:
        id_item = linha[0]
        quantidade = linha[1]
        encontrado = False

        for item in itens:
            if item[0] == id_item:
                print("ID:", id_item, "|", item[1], "| Quantidade:", quantidade)
                encontrado = True
                break

        if not encontrado:
            print("ID:", id_item, "| Item não encontrado no catálogo.")


def usar_item():
    mostrar_inventario()

    if len(inventario) == 0:
        return

    id_item = ler_inteiro("Digite o ID do item para usar (0 para cancelar):")

    if id_item is None or id_item == 0:
        return

    linha_inventario = None

    for linha in inventario:
        if linha[0] == id_item:
            linha_inventario = linha
            break

    if linha_inventario is None:
        print("Você não possui esse item.")
        return

    item_escolhido = None

    for item in itens:
        if item[0] == id_item:
            item_escolhido = item
            break

    if item_escolhido is None:
        print("Esse item não está mais no catálogo.")

        inventario.remove(linha_inventario)
        salvar_progresso()

        print("O item foi retirado do inventário.")
        return

    categoria = item_escolhido[2]
    efeito = item_escolhido[4]

    if categoria == "comida 🧸":
        status[0] += efeito
        print("Você usou", item_escolhido[1], "e aumentou a saciedade do Pipo!")

    elif categoria == "brinquedo ⚽️":
        status[2] += efeito
        status[1] -= 5
        print("Você brincou com", item_escolhido[1], "!")

    elif categoria == "higiene 🧼":
        status[3] += efeito
        print("Você usou", item_escolhido[1], "para cuidar da higiene!")

    elif categoria == "descanso 🛌":
        status[1] += efeito
        print("Você usou", item_escolhido[1], "para descansar!")

    linha_inventario[1] -= 1

    if linha_inventario[1] == 0:
        inventario.remove(linha_inventario)

    limitar_status()
    salvar_progresso()


def menu_inventario():
    while True:
        print("\n--- INVENTÁRIO ---")
        print("1 - Ver itens")
        print("2 - Usar item")
        print("0 - Voltar")

        escolha = input("Escolha: ")

        if escolha == "1":
            mostrar_inventario()
        elif escolha == "2":
            usar_item()
        elif escolha == "0":
            break
        else:
            print("Opção inválida.")