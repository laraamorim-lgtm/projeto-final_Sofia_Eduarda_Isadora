import csv
import os
import time
import dados

PASTA = os.path.dirname(os.path.abspath(__file__))

PASTA_CSV = os.path.join(PASTA, "CSV")

os.makedirs(PASTA_CSV, exist_ok=True)

ARQUIVO_ITENS = os.path.join(PASTA_CSV, "itens.csv")
ARQUIVO_PROGRESSO = os.path.join(PASTA_CSV, "progresso.csv")

def salvar_itens():
    with open(ARQUIVO_ITENS, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(dados.itens)

def carregar_itens():
    if not os.path.exists(ARQUIVO_ITENS):
        with open(ARQUIVO_ITENS, "w", newline="", encoding="utf-8"):
            pass

    novos_itens = []

    with open(ARQUIVO_ITENS, "r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.reader(arquivo)
        for linha in leitor:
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
                    print("Linha inválida no catálogo.")

    dados.itens.clear()
    dados.itens.extend(novos_itens)

    print("Quantidade de itens carregados:", len(dados.itens))

def salvar_progresso():
    linhas = []

    linhas.append(["moedas", dados.moedas])
    linhas.append(["status"] + dados.status)
    linhas.append(["ultimo_tempo", dados.ultimo_tempo])

    for item in dados.inventario:
        linhas.append(["inventario", item[0], item[1]])

    with open(ARQUIVO_PROGRESSO, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)



