import dados
from salvar import salvar_progresso

def ganhar_moedas(quantidade):
    dados.moedas = dados.moedas + quantidade

    print("\nVocê ganhou", quantidade, "moedas!")
    print("Saldo atual:", dados.moedas)

def mostrar_moedas():
    print("\n--- CARTEIRA ---/")
    print("Moedas:", dados.moedas)