
from Fases.mapa import mapa_romenia, heuristica_bucareste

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


# ----- EXERCÍCIO 2: TESTE DE OBJETIVO AO GERAR O VIZINHO -----

def busca_objetivo_antecipado(inicio, objetivo):

    # Inicializa a fronteira com a cidade inicial.
    fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]

    # Guarda as cidades já exploradas.
    explorados = set()

    # Continua enquanto houver cidades na fronteira.
    while fronteira:

        # Organiza a fronteira pelo menor f.
        fronteira.sort(key=lambda no: no[0])

        # Retira o nó com menor f.
        f_atual, g_atual, cidade_atual, caminho = fronteira.pop(0)

        # Ignora cidades que já foram exploradas.
        if cidade_atual in explorados:
            continue

        # Marca a cidade atual como explorada.
        explorados.add(cidade_atual)

        # Percorre os vizinhos da cidade atual.
        for vizinho, custo_estrada in mapa_romenia[cidade_atual]:

            # Considera apenas vizinhos ainda não explorados.
            if vizinho not in explorados:

                # Calcula o custo acumulado até o vizinho.
                novo_g = g_atual + custo_estrada

                # Verifica imediatamente se o vizinho é o destino.
                # Se for, retorna sem comparar os outros caminhos da fronteira.
                if vizinho == objetivo:
                    return caminho + [vizinho], novo_g

                # Calcula o custo estimado total.
                novo_f = novo_g + heuristica_bucareste[vizinho]

                # Adiciona o vizinho à fronteira.
                fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    # Retorna caso não encontre um caminho.
    return None, float('inf')

    # ----- EXECUÇÃO DOS EXERCÍCIOS -----

if __name__ == '__main__':

    # Executa o Exercício 1.
    caminho, custo = busca_gulosa('Arad', 'Bucharest')

    print('--- Exercício 1: Ordenação somente por h(n) ---')
    print('Caminho:', ' -> '.join(caminho))
    print('Custo total:', custo, 'km')

    print()

    # Executa o Exercício 2.
    caminho, custo = busca_objetivo_antecipado('Arad', 'Bucharest')

    print('--- Exercício 2: Teste antecipado do objetivo ---')
    print('Caminho:', ' -> '.join(caminho))
    print('Custo total:', custo, 'km')

