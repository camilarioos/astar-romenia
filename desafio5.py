
# ----- EXERCÍCIO 1 -----

def busca_gulosa(inicio, objetivo):

    # Cria a fronteira com a cidade inicial.
    # Cada nó possui: (f, g, cidade, caminho).
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

    # Cria um conjunto vazio para guardar cidades exploradas.
    explorados = set()

    # Repete enquanto houver cidades na fronteira.
    while fronteira:

        # Ordena a fronteira pela heurística h.
        # Escolhe a cidade que parece estar mais perto do destino.
        fronteira.sort(key=lambda no: heuristica_bucareste[no[2]])

        # Retira o primeiro nó da lista.
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Verifica se a cidade retirada é o destino.
        if cidade_atual == objetivo:
            return caminho, g_atual

        # Se a cidade já foi explorada, pula para a próxima repetição.
        if cidade_atual in explorados:
            continue

        # Marca a cidade atual como explorada.
        explorados.add(cidade_atual)

        # Percorre os vizinhos da cidade atual e seus custos.
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:

            # Verifica se o vizinho ainda não foi explorado.
            if vizinho not in explorados:

                # Soma o custo da estrada ao custo já percorrido.
                novo_g = g_atual + custo_estrada

                # Calcula o valor de f (g + h).
                novo_f = novo_g + heuristica_bucareste[vizinho]

                # Adiciona o vizinho à fronteira.
                # Também atualiza o caminho percorrido.
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # Se não encontrar o destino, retorna ausência de caminho.
    return None, float('inf')


