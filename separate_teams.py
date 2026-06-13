from teams import players

# Formação desejada: 1 Goleiro, 2 Zagueiros, 2 Alas, 2 Meias, 1 Atacante = 8 jogadores
FORMACAO = {
    "Goleiro": 1,
    "Zagueiro": 2,
    "Ala": 2,
    "Meia": 2,
    "Atacante": 1
}

# Pesos das posições (influência no futebol)
POSITION_WEIGHTS = {
    "Goleiro": 2.0,
    "Zagueiro": 1.5,
    "Ala": 1.0,
    "Meia": 1.2,
    "Atacante": 1.4
}

def calcular_nota_ponderada(player):
    """Calcula a nota considerando a posição do jogador"""
    peso = POSITION_WEIGHTS.get(player["position"], 1.0)
    return player["score"] * peso

def calcular_poder_defesa(time):
    """Calcula o poder defensivo de um time (Goleiro + Zagueiros)"""
    poder = 0
    for player in time:
        if player["position"] in ["Goleiro", "Zagueiro"]:
            poder += calcular_nota_ponderada(player)
    return poder

def calcular_poder_ataque(time):
    """Calcula o poder ofensivo de um time (Alas + Meias + Atacantes)"""
    poder = 0
    for player in time:
        if player["position"] in ["Ala", "Meia", "Atacante"]:
            poder += calcular_nota_ponderada(player)
    return poder

def calcular_poder_time(time):
    """Calcula o poder total de um time"""
    return sum(calcular_nota_ponderada(player) for player in time)

def separar_times_formacao_estrategica(players, num_times=2, formacao=FORMACAO):
    """
    Separa os jogadores em N times com balanceamento dinâmico.
    Sempre adiciona o próximo melhor jogador ao time com menor poder total.
    Respeita a formação necessária para cada posição.
    """
    
    # Agrupa jogadores por posição
    jogadores_por_posicao = {}
    for player in players:
        pos = player["position"]
        if pos not in jogadores_por_posicao:
            jogadores_por_posicao[pos] = []
        jogadores_por_posicao[pos].append(player)
    
    # Ordena cada posição por score (maior para menor)
    for pos in jogadores_por_posicao:
        jogadores_por_posicao[pos].sort(
            key=lambda x: x["score"],
            reverse=True
        )
    
    # Inicializa os times
    times = [[] for _ in range(num_times)]
    poder_por_time = [0.0] * num_times  # Rastreia poder total de cada time
    
    # Ordem das posições
    ordem_posicoes = ["Goleiro", "Zagueiro", "Ala", "Meia", "Atacante"]
    
    # Para cada posição, distribuir os jogadores
    for posicao in ordem_posicoes:
        if posicao not in formacao:
            continue
        
        quantidade_por_time = formacao[posicao]
        jogadores = jogadores_por_posicao.get(posicao, [])
        
        # Contador de jogadores dessa posição em cada time
        contagem = [0] * num_times
        
        # Para cada jogador da posição (já ordenados do melhor para o pior)
        for player in jogadores:
            # Encontra o time que mais precisa de jogadores dessa posição
            # E tem o menor poder total (balanceamento dinâmico)
            melhor_time = -1
            min_poder = float('inf')
            
            for t in range(num_times):
                # Verifica se o time ainda precisa de jogadores dessa posição
                if contagem[t] < quantidade_por_time:
                    if poder_por_time[t] < min_poder:
                        min_poder = poder_por_time[t]
                        melhor_time = t
            
            # Se encontrou um time, adiciona o jogador
            if melhor_time != -1:
                times[melhor_time].append(player)
                contagem[melhor_time] += 1
                poder_por_time[melhor_time] += calcular_nota_ponderada(player)
    
    return times

def exibir_resumo_time(time, numero_time):
    """Exibe informações resumidas do time"""
    
    # Agrupa por posição
    por_posicao = {}
    for player in time:
        pos = player["position"]
        if pos not in por_posicao:
            por_posicao[pos] = []
        por_posicao[pos].append(player)
    
    poder_total = calcular_poder_time(time)
    poder_defesa = calcular_poder_defesa(time)
    poder_ataque = calcular_poder_ataque(time)
    nota_media = sum(p["score"] for p in time) / len(time) if time else 0
    
    print(f"\n{'='*105}")
    print(f"TIME {numero_time}")
    print(f"{'='*105}")
    print(f"Poder Total: {poder_total:.2f} | Defesa: {poder_defesa:.2f} | Ataque: {poder_ataque:.2f} | Nota Média: {nota_media:.2f}")
    
    # Mostra poder por posição
    print(f"\nPoder por Posição:")
    for pos in ["Goleiro", "Zagueiro", "Ala", "Meia", "Atacante"]:
        if pos in por_posicao:
            poder_pos = sum(calcular_nota_ponderada(p) for p in por_posicao[pos])
            print(f"  {pos:15} - {len(por_posicao[pos])} jogador(es) | Poder: {poder_pos:.2f}")
    
    # Lista de jogadores
    print(f"\nJogadores:")
    for pos in ["Goleiro", "Zagueiro", "Ala", "Meia", "Atacante"]:
        if pos in por_posicao:
            for player in por_posicao[pos]:
                nota_pond = calcular_nota_ponderada(player)
                print(f"  {player['name']:25} ({pos:12}) | Score: {player['score']:4.1f} | Pond: {nota_pond:6.2f}")

def mostrar_analise_geral(times):
    """Mostra análise geral dos times"""
    
    poder_total_times = [calcular_poder_time(time) for time in times]
    poder_defesa_times = [calcular_poder_defesa(time) for time in times]
    poder_ataque_times = [calcular_poder_ataque(time) for time in times]
    
    max_poder = max(poder_total_times)
    min_poder = min(poder_total_times)
    diferenca_total = max_poder - min_poder
    balanceamento_total = (1 - (diferenca_total / max_poder)) * 100 if max_poder > 0 else 0
    
    print(f"\n{'='*105}")
    print(f"ANÁLISE GERAL")
    print(f"{'='*105}")
    
    for i, time in enumerate(times, 1):
        print(f"TIME {i}: Poder Total: {poder_total_times[i-1]:7.2f} | Defesa: {poder_defesa_times[i-1]:7.2f} | Ataque: {poder_ataque_times[i-1]:7.2f}")
    
    print(f"\nDiferença de Poder: {diferenca_total:.2f}")
    print(f"Nível de Balanceamento: {balanceamento_total:.2f}%")
    print(f"{'='*105}\n")

# Executa a separação de times
if __name__ == "__main__":
    
    # Solicita número de times
    while True:
        try:
            num_times = int(input("Quantos times deseja criar? "))
            if num_times < 2:
                print("Deve ser no mínimo 2 times.")
                continue
            break
        except ValueError:
            print("Insira um número válido.")
    
    # Separa os times
    times = separar_times_formacao_estrategica(players, num_times, FORMACAO)
    
    # Mostra análise geral
    mostrar_analise_geral(times)
    
    # Exibe resumo de cada time
    for i, time in enumerate(times, 1):
        exibir_resumo_time(time, i)
