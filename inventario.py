from dados import itens , inventario , status , limitar_status

def mostrar_inventario():
    print("\n--- INVENTARIO ---")
    if len(inventario)==0:
        print("Seu inventario está vazio.")
        return
    for linha in inventario:
        id_item = linha[0]
        quantidade = linha[1]
        for item in itens:
            if item[0] == id_item:
                print("ID:" , id_item , "|" , item[1] , "|" , "Quantidade")
                break

def usar_item():
    mostrar_inventario()
    if len(inventario)==0:
        return
    try:
        id_item = int(input("Digite o ID do item para usar ( 0 para cancelar): "))
    except ValueError:
        print("Digite um número válido.")
        return

    if id_item==0:
        return

    linha_inventario = None
    for linha in inventario:
        if linha[0]==id_item:
            linha_inventario = linha
            break

        if linha_inventario is None:
            print("Você não possui esse item.")
            return

        item_escolhido = None
        for item in itens:
            if item[0]==id_item:
                item_escolhido = item
                break

        if linha_inventario is None:
            print(" Esse item não está mais no catálogo")
            return

        categoria = item_escolhido[2]
        efeito =item_escolhido[4]

        if categoria == "comida":
            status[0] -= efeito
            print("você usou ", item_escolhido[1], "e alimentou seu bichinho")
        elif categoria == "brinquedo":
            status[2] += efeito
            status[1] -= 5
            print("Você brincou" , item_escolhido[1] , "!" )
        elif categoria == "higiene":
            status[3] += efeito
            print("você usou" , item_escolhido[1] , " para cuidar da higiene")
        elif categoria == "descanso":
            status[1] += efeito
            print("você usou " , item_escolhido[1] , "para descansar!")

        linha_inventario[1] -= 1
        if linha_inventario[1] ==0:
            inventario.remove(linha_inventario)
        limitar_status()

        def menu_inventario():
            while true:
                print("\n ---inventario---")
                print("1-ver itens")
                print("2- usar item")
                print("0- voltar")
                escolha = input("Escolha: ")
                if escolha == "1":
                    mostrar_inventario()
                elif escolha =="2":
                    usar_item()
                elif escolha == "0":
                    break
                else :
                    print("Opção inválida")