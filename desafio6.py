
# -*- coding: utf-8 -*-
# exercicio6.py — Exercícios da busca A*

from mapa import mapa_romenia, heuristica_bucareste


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


