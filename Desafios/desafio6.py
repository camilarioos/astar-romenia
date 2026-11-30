
# -*- coding: utf-8 -*-
# exercicio6.py — Exercícios da busca A*

from Fases.mapa import mapa_romenia, heuristica_bucareste


# ----- FUNÇÃO DE BUSCA -----
# Realizar a busca e contar as iterações do laço.

def busca_a_estrela(inicio, objetivo, grafo, heuristica):

    fronteira = [(0, 0, inicio, [inicio])]
    explorados = set()
    iteracoes = 0

    while fronteira:

        # Conta cada execução do laço.
        iteracoes += 1

        # Ordena a fronteira pelo menor valor de f.
        fronteira.sort(key=lambda no: no[0])

        # Remove o primeiro elemento da fronteira.
        f, g, cidade_atual, caminho = fronteira.pop(0)

        # Verifica se chegou ao objetivo.
        if cidade_atual == objetivo:
            return caminho, g, iteracoes

        # Verifica se a cidade já foi explorada.
        if cidade_atual in explorados:
            continue

        # Adiciona a cidade ao conjunto de explorados.
        explorados.add(cidade_atual)

        # Percorre as cidades vizinhas.
        for vizinho, custo_estrada in grafo[cidade_atual]:

            if vizinho not in explorados:

                # Calcula o custo acumulado até o vizinho.
                novo_g = g + custo_estrada

                # Calcula o valor de f usando a heurística.
                novo_f = novo_g + heuristica[vizinho]

                # Adiciona o vizinho à fronteira.
                fronteira.append((
                    novo_f,
                    novo_g,
                    vizinho,
                    caminho + [vizinho]
                ))

    return None, 0, iteracoes


# ----- PARTE 1 -----
# Trocar a heurística original por zero.

# Cria um dicionário com valor zero para todas as cidades.
h_zero = {c: 0 for c in mapa_romenia}

# Executa a busca de Arad até Bucharest usando h_zero.
caminho, custo, iteracoes = busca_a_estrela(
    'Arad',
    'Bucharest',
    mapa_romenia,
    h_zero
)

print('--- PARTE 1 ---')
print('Caminho:', ' -> '.join(caminho))
print('Custo total:', custo, 'km')
print('Iterações:', iteracoes)


# ----- PARTE 2 -----
# Executar a busca a partir de Lugoj, Mehadia e Eforie.

cidades_iniciais = ['Lugoj', 'Mehadia', 'Eforie']

print()
print('--- PARTE 2 ---')

# Percorre cada cidade inicial.
for inicio in cidades_iniciais:

    # Executa a busca utilizando a heurística original.
    caminho, custo, iteracoes = busca_a_estrela(
        inicio,
        'Bucharest',
        mapa_romenia,
        heuristica_bucareste
    )

    # Exibe os resultados.
    print()
    print('Origem:', inicio)
    print('Caminho:', ' -> '.join(caminho))
    print('Custo total:', custo, 'km')
    print('Iterações:', iteracoes)


# ----- PARTE 3 -----
# Contar quantas vezes o laço while é executado.
# A contagem foi implementada na função busca_a_estrela,
# utilizando a variável iteracoes.
