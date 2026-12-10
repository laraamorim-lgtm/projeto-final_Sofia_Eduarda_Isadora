import csv
import os
import time
import dados

PASTA = os.path.dirname(os.path.abspath(_file_))

PASTA_CSV = os.path.join(PASTA, "CSV")

os.makedirs(PASTA_CSV, exist_ok=True)

ARQUIVO_ITENS = os.path.join(PASTA_CSV, "itens.csv")
ARQUIVO_PROGRESSO = os.path.join(PASTA_CSV, "progresso.csv")

def salvar_itens():
    with open(ARQUIVO_ITENS, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(dados.itens)

