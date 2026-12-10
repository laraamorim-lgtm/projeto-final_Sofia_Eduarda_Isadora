import dados
from lib import ler_csv, gravar_csv


def salvar_itens():
    gravar_csv("itens.csv", dados.itens)


def carregar_itens():
    linhas = ler_csv("itens.csv")

    if linhas is None:
        print("Arquivo itens.csv não encontrado.")
        return

    novos_itens = []

    for linha in linhas:

        if len(linha) == 5:

            try:
                item = [
                    int(linha[0]),
                    linha[1],
                    linha[2],
                    int(linha[3]),
                    int(linha[4])
                ]

                novos_itens.append(item)

            except ValueError:
                print("Uma linha inválida foi ignorada.")

    dados.itens.clear()
    dados.itens.extend(novos_itens)


def salvar_progresso():
    linhas = []

    linhas.append(["moedas", dados.moedas])
    linhas.append(["status"] + dados.status)

    for item in dados.inventario:
        linhas.append(["inventario", item[0], item[1]])

    gravar_csv("progresso.csv", linhas)


def carregar_progresso():
    linhas = ler_csv("progresso.csv")

    if linhas is None:
        salvar_progresso()

    else:
        dados.inventario.clear()

        for linha in linhas:

            if len(linha) == 0:
                continue

            try:
                if linha[0] == "moedas" and len(linha) == 2:
                    dados.moedas = int(linha[1])

                elif linha[0] == "status" and len(linha) == 5:
                    dados.status[:] = [
                        int(linha[1]),
                        int(linha[2]),
                        int(linha[3]),
                        int(linha[4])
                    ]

                elif linha[0] == "inventario" and len(linha) == 3:
                    dados.inventario.append([
                        int(linha[1]),
                        int(linha[2])
                    ])

            except ValueError:
                continue

        dados.limitar_status()


def carregar_dados():
    carregar_itens()
    carregar_progresso()
