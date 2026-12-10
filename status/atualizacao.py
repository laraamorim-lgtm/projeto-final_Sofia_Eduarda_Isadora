import time
import dados
from salvar import salvar_progresso


def atualizar_status():
    agora = time.time()

    if dados.ultimo_tempo is None:
        dados.ultimo_tempo = agora
        salvar_progresso()
        return
    
    tempo_passado = agora - dados.ultimo_tempo

    # Atualiza a cada minuto completo
    minutos = int(tempo_passado // 60)

    if minutos <= 0:
        return

    # Valores perdidos por minuto
    dados.status[0] += 1  # Fome aumenta
    dados.status[1] -= 1  # Energia diminui
    dados.status[2] -= 1  # Felicidade diminui
    dados.status[3] -= 1  # Higiene diminui

    # Repete a atualização para cada minuto passado
    for i in range(1, minutos):
        dados.status[0] += 1
        dados.status[1] -= 1
        dados.status[2] -= 1
        dados.status[3] -= 1

    # Impede os valores de ultrapassarem 0 e 100
    dados.status[0] = min(100, max(0, dados.status[0]))
    dados.status[1] = min(100, max(0, dados.status[1]))
    dados.status[2] = min(100, max(0, dados.status[2]))
    dados.status[3] = min(100, max(0, dados.status[3]))

    dados.ultimo_tempo = agora
    salvar_progresso()

    