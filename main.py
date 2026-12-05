from inicio import mostrar_inicio
from cuidados import menu_cuidados
from loja import menu_loja
from inventario import menu_inventario
from crud import menu_crud
from salvar import carregar_dados, salvar_progresso
import dados


def passar_tempo():
    dados.status[0] += 5
    dados.status[1] -= 5
    dados.status[3] -= 3

    dados.limitar_status()
    salvar_progresso()

    print("O tempo passou um pouco...")


def jogar():
    carregar_dados()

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


if __name__ == "__main__":
    jogar()
