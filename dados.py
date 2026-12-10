nome_bichinho = "Pipo"
moedas = 100

status = [100, 100, 100, 100]

itens = []

inventario = [[1, 2], [11, 1], [21, 1]]

def limitar_status():

    for i in range(len(status)):
        if status[i] < 0:
            status[i] = 0

        elif status[i] > 100:
            status[i] = 100

ultimo_tempo = None