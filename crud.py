from dados import itens


def consultar_itens():
    print("\n--- CATÁLOGO DE ITENS ---")
    for item in itens:
        print("ID:", item[0], "| Nome:", item[1], "| Categoria:", item[2], "| Preço:", item[3], "| Efeito:", item[4])
    print("Total de itens cadastrados:", len(itens))


def cadastrar_item():
    try:
        novo_id = int(input("ID numérico do novo item: "))
        preco = int(input("Preço: "))
        efeito = int(input("Valor do efeito: "))
    except ValueError:
        print("ID, preço e efeito precisam ser números inteiros.")
        return

    for item in itens:
        if item[0] == novo_id:
            print("Já existe um item com esse ID.")
            return

    nome = input("Nome do item: ")
    categoria = input("Categoria (comida/brinquedo/higiene/descanso): ").lower()
    categorias_validas = ["comida", "brinquedo", "higiene", "descanso"]

    if categoria not in categorias_validas:
        print("Categoria inválida.")
        return
    if preco < 0 or efeito < 0:
        print("Preço e efeito não podem ser negativos.")
        return

    itens.append([novo_id, nome, categoria, preco, efeito])
    print("Item cadastrado!")


def alterar_item():
    try:
        id_item = int(input("ID do item que deseja alterar: "))
    except ValueError:
        print("Digite um ID numérico.")
        return

    for item in itens:
        if item[0] == id_item:
            print("Item encontrado:", item[1])
            novo_nome = input("Novo nome (Enter mantém): ")
            novo_preco = input("Novo preço (Enter mantém): ")
            if novo_nome != "":
                item[1] = novo_nome
            if novo_preco != "":
                try:
                    preco = int(novo_preco)
                    if preco >= 0:
                        item[3] = preco
                    else:
                        print("Preço negativo não foi aceito.")
                except ValueError:
                    print("Preço inválido; mantive o preço anterior.")
            print("Item alterado.")
            return
    print("Item não encontrado.")


def excluir_item():
    try:
        id_item = int(input("ID do item que deseja excluir: "))
    except ValueError:
        print("Digite um ID numérico.")
        return

    for item in itens:
        if item[0] == id_item:
            itens.remove(item)
            print("Item excluído do catálogo.")
            return
    print("Item não encontrado.")


def menu_crud():
    while True:
        print("\n--- GERENCIAR ITENS (CRUD) ---")
        print("1 - Consultar itens")
        print("2 - Cadastrar item")
        print("3 - Alterar item")
        print("4 - Excluir item")
        print("0 - Voltar")
        escolha = input("Escolha: ")
        if escolha == "1":
            consultar_itens()
        elif escolha == "2":
            cadastrar_item()
        elif escolha == "3":
            alterar_item()
        elif escolha == "4":
            excluir_item()
        elif escolha == "0":
            break
        else:
            print("Opção inválida.")
        