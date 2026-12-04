from inicio import mostrar_inicio
from cuidados import menu_cuidados
from loja import menu_loja
from inventario import menu_inventario
from crud import menu_crud
import dados


def passar_tempo():
    # Ao terminar uma rodada, a fome sobe e a energia cai um pouco.
    dados.status[0] += 5
    dados.status[1] -= 5
    dados.status[3] -= 3
    dados.limitar_status()
    print("O tempo passou um pouco...")


def jogar():
    while True:
        mostrar_inicio()
        print("\n--- MENU PRINCIPAL ---")
        print("1 - Cuidados")
        print("2 - Loja")
        print("3 - Inventário")
        print("4 - Gerenciar catálogo (CRUD)")
        print("5 - Passar o tempo")
        print("0 - Sair do jogo")
        escolha = input("Escolha: ")

        if escolha == "1":
            menu_cuidados()
        elif escolha == "2":
            menu_loja()
        elif escolha == "3":
            menu_inventario()
        elif escolha == "4":
            menu_crud()
        elif escolha == "5":
            passar_tempo()
        elif escolha == "0":
            print("Até a próxima! Cuide bem do seu bichinho.")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "_main_":
    jogar()