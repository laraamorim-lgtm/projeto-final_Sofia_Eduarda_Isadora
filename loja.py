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