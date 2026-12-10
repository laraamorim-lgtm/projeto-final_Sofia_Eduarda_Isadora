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

    