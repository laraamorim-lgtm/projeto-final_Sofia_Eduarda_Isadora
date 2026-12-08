from dados import status, limitar_status
from salvar import salvar_progresso
from moedas import ganhar_moedas

def mostrar_status():
    print("\n---STATUS DO BICHINHO---")
    print("Fome:", status[0], "/100")
    print("Energia:", status[1], "/100")
    print("Felicidade:", status[2], "/100")
    print("Higiene:", status[3], "/100")

def alimentar():
    if status[0] <= 0:
        print("Seu bichinho não está com fome!")
    else:
        status[0] = status[0] - 20
        print("Você alimentou o bichinho. A fome diminuiu!")
        limitar_status()
        ganhar_moedas(10)
        salvar_progresso()

def brincar():
    if status[1] < 10:
        print("Ele está cansado demais para brincar.")
    else:
        status[1] = status[1] - 10
        status[2] = status[2] + 15
        print("Vocês brincaram! A felicidade aumentou.")
        limitar_status()
        ganhar_moedas(8)
        salvar_progresso()

def dormir():
    status[1] = status[1] + 30
    status[0] = status[0] + 10
    print("Seu bichinho descansou. A energia aumentou, mas ele ficou com um pouco de fome.")
    limitar_status()
    ganhar_moedas(15)
    salvar_progresso()

def tomar_banho():
    status[3] = status[3] + 25
    status[2] = status[2] + 5
    print("Banho tomado! Ele está limpinho.")
    limitar_status()
    ganhar_moedas(5)
    salvar_progresso()

def menu_cuidados():
    while True:
        print("\n--- CUIDADOS ---")
        print("1 - Ver status")
        print("2 - Alimentar")
        print("3 - Brincar")
        print("4 - Dormir")
        print("5 - Tomar banho")
        print("0 - Voltar")
        escolha = input("Escolha:")

        if escolha == "1":
            mostrar_status()
        elif escolha == "2":
            alimentar()
        elif escolha == "3":
            brincar()
        elif escolha == "4":
            dormir()
        elif escolha == "5":
            tomar_banho()
        elif escolha == "0":
            break
        else:
            print("Opção inválida.")

