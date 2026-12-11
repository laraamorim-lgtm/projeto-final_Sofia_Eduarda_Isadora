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

    minutos = int(tempo_passado // 60)

    if minutos <= 0:
        return

    dados.status[0] -= minutos  
    dados.status[1] -= minutos  
    dados.status[2] -= minutos  
    dados.status[3] -= minutos  

    dados.limitar_status()

    dados.ultimo_tempo += minutos * 60

    salvar_progresso()
