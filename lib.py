import csv

def ler_inteiro(mensagem):
    try:
        numero = int(input(mensagem))
        return numero

    except ValueError:
        print("Digite um número inteiro válido.")
        return None

def ler_csv(nome_arquivo):
    try:
        with open(nome_arquivo, "r", newline="", encoding="utf-8") as arquivo:
            leitor = csv.reader(arquivo)
            return list(leitor)

    except FileNotFoundError:
        return None

def gravar_csv(nome_arquivo, linhas):
    with open(nome_arquivo, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerows(linhas)