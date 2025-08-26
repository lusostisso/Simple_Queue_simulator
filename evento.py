import heapq
from LGC import LCG

class Evento:
    def __init__(self, tempo, tipo, servidor=None):
        self.tempo = tempo
        self.tipo = tipo  # chegada/saida
        self.servidor = servidor

    def __lt__(self, other):
        return self.tempo < other.tempo


def simular_fila(c=1, K=5, num_random=100000, seed=42,
                 chegada_min=2, chegada_max=5,
                 servico_min=3, servico_max=5):
    
    rng = LCG(seed=seed)
    tempo_atual = 0.0
    fila = 0
    servidores = [0] * c  # 0 = livre, 1 = ocupado
    perdas = 0

    eventos = []
    heapq.heappush(eventos, Evento(tempo=2.0, tipo="chegada"))

    tempo_estado = {}
    ultimo_tempo = 0.0

    while eventos and rng.count < num_random:
        evento = heapq.heappop(eventos)
        tempo_atual = evento.tempo

        # atualizar tempo
        delta = tempo_atual - ultimo_tempo
        tempo_estado[fila] = tempo_estado.get(fila, 0.0) + delta
        ultimo_tempo = tempo_atual

        if evento.tipo == "chegada":
            # agenda próxima chegada
            inter = chegada_min + (chegada_max - chegada_min) * rng.next()
            if rng.count >= num_random:  # parar se chegamos ao fim dos numeros aleatorios
                break
            heapq.heappush(eventos, Evento(tempo=tempo_atual + inter, tipo="chegada"))

            # tentar colocar cliente na fila
            if fila < K:
                fila += 1
                # procurar servidor livre
                for i in range(c):
                    if servidores[i] == 0:
                        servidores[i] = 1
                        tempo_servico = servico_min + (servico_max - servico_min) * rng.next()
                        if rng.count >= num_random:
                            break
                        heapq.heappush(eventos, Evento(tempo=tempo_atual + tempo_servico,
                                                       tipo="saida", servidor=i))
                        break
            else:
                perdas += 1

        elif evento.tipo == "saida":
            fila -= 1
            servidores[evento.servidor] = 0
            if fila >= c:  # ainda há clientes esperando
                servidores[evento.servidor] = 1
                tempo_servico = servico_min + (servico_max - servico_min) * rng.next()
                if rng.count >= num_random:
                    break
                heapq.heappush(eventos, Evento(tempo=tempo_atual + tempo_servico,
                                               tipo="saida", servidor=evento.servidor))

    tempo_total = sum(tempo_estado.values())
    distribuicao = {k: v/tempo_total for k, v in tempo_estado.items()}

    return {
        "tempo_estado": tempo_estado,
        "distribuicao": distribuicao,
        "perdas": perdas,
        "tempo_global": tempo_total
    }