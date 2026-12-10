from collections import deque

from inicio import mostrar_inicio
from cuidados import menu_cuidados
from loja import menu_loja
from inventario import menu_inventario
from crud import menu_crud
from salvar import carregar_dados
from pipo import set_emoji
from status.atualizacao import atualizar_status

import dados

def ciclo_tempo():
    fases = ("Manhã", "Tarde", "Noite", "Madrugada")
    passo = 0

    while True:
        yield fases[passo % len(fases)]
        passo += 1

relogio = ciclo_tempo()
historico = deque(maxlen=4)

ACOES = {
    "1": menu_cuidados,
    "2": menu_loja,
    "3": menu_inventario,
    "4": menu_crud
}

def jogar():
    while True:
        # Atualiza os indicadores conforme o tempo passado
        atualizar_status()

        mostrar_inicio()

        print("\n--- MENU PRINCIPAL ---")
        print("1 - Cuidados")
        print("2 - Loja")
        print("3 - Inventário")
        print("4 - Gerenciar catálogo (crud)")
        print("0 - Sair do jogo")

        escolha = input("Escolha: ").strip()

        match escolha:

            case "0":
                print("Até a próxima! Cuide bem do seu bichinho.")
                break

            case _ if escolha in ACOES:
                ACOES[escolha]()
                historico.append(
                    f"[{next(relogio)}] Opção {escolha}."
                )

            case _:
                print("Opção inválida. Tente novamente.")

set_emoji("dormir")
set_emoji("comer")
set_emoji("picole") 


if __name__ == "_main_": 
    carregar_dados()
    jogar()             



















