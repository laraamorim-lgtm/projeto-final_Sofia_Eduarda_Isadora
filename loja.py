from dados import itens, inventario 
import dados 


def mostrar_loja():
    print("\n--LOJA--")
    print("ID | Item | Categoria | Preço")
    for item in itens:
        print(item[0] , "|" , item[1] , "|" , item[2] , "|" , item[3] , "moedas")

def comprar_item():
    mostrar_loja()
    try:
        id_item = int(input("Digite o ID do item que deseja comprar (0 para cancelar): "))
    except ValueError:
        print("Digite um número válido")
        return

    if id_item == 0:
        return

    item_escolhido = None
    for item in itens:
        if item[0] == id_item:
            item_escolhido = item
            break

    if item_escolhido is None:
        print("Esse item não existe.")
    elif dados.moedas < item_escolhido[3] :
        print("você não tem moedas suficientes.")
    else:
        dados.moedas -= item_escolhido[3]
        encontrado = False
        for linha in inventario:
            if linha [0] == id_item:
                linha[1] += 1
                encontrado = True 
                break
    if not encontrado:
        inventario.append([id_item , 1])
    print("Compra realizada!" , item_escolhido[1] , "adicionar ao inventario.")

def menu_loja():
    while True :
        print("\n---MENU DA LOJA---")
        print("Moedas : " , dados.moedas)
        print("1 - ver itens")
        print("2 - comprar item")
        print("0 - voltar")
        escolha = input("Escolha: ")
        if escolha =="1":
            mostrar_loja()
        elif escolha == "2":
            comprar_item()
        elif escolha == "0":
            break
        else:
            print("Opção invalida")