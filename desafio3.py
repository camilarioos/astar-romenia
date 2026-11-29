
# -*- coding: utf-8 -*-
# desafio3.py — Desafios da busca A*

from mapa import mapa_romenia, heuristica_bucareste


# ----- Exercício 1 -----
# Expandir Sibiu e ordenar a fronteira pelo menor f.

# Fronteira após expandir Arad.
fronteira = [
    (449, 75, 'Zerind', ['Arad', 'Zerind']),
    (393, 140, 'Sibiu', ['Arad', 'Sibiu']),
    (447, 118, 'Timisoara', ['Arad', 'Timisoara'])
]

# Ordena pelo menor f e retira Sibiu.
fronteira.sort(key=lambda no: no[0])
no = fronteira.pop(0)

f_atual, g_atual, cidade_atual, caminho = no

# Expande os vizinhos de Sibiu.
for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
    novo_g = g_atual + custo_estrada
    novo_f = novo_g + heuristica_bucareste[vizinho]

    fronteira.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

# Ordena novamente pelo menor f.
fronteira.sort(key=lambda no: no[0])

print('--- Exercício 1: Ordenação por f ---')

for f, g, cidade, caminho in fronteira:
    print(f'{cidade}({f})')



