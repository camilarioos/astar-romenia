
# -*- coding: utf-8 -*-
# desafio2.py — Desafios da busca A*

from Fases.mapa import mapa_romenia, heuristica_bucareste


# ----- Exercício 1 -----
# Calcular o custo total de um caminho específico.

caminho = [
    'Arad',
    'Timisoara',
    'Lugoj',
    'Mehadia',
    'Drobeta',
    'Craiova',
    'Pitesti',
    'Bucharest'
]

custo_total = 0

# Percorre cada par de cidades consecutivas do caminho.
for i in range(len(caminho) - 1):
    cidade_atual = caminho[i]
    proxima_cidade = caminho[i + 1]

    # Procura o custo da estrada entre as duas cidades.
    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho == proxima_cidade:
            custo_total += custo_estrada
            break

print('--- Exercício 1 ---')
print('Caminho:', ' -> '.join(caminho))
print('Custo total:', custo_total, 'km')


# ----- Exercício 2 -----
# Mostrar os valores de g, h e f para cada cidade do caminho.

def mostrar_g_h_f(caminho):

    g = 0

    print()
    print('--- Exercício 2 ---')

    for i, cidade in enumerate(caminho):

        # Calcula o custo acumulado até a cidade atual.
        if i > 0:
            cidade_anterior = caminho[i - 1]

            for vizinho, custo_estrada in mapa_romenia[cidade_anterior]:
                if vizinho == cidade:
                    g += custo_estrada
                    break

        h = heuristica_bucareste[cidade]
        f = g + h

        print(f'{cidade}: g={g}, h={h}, f={f}')


# Chama a função para mostrar os valores do caminho.
mostrar_g_h_f(caminho)
