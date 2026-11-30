
# -*- coding: utf-8 -*-
# exercicio4.py — Exercício: expandir até a rodada 6.

from Fases.mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 1: mostrar a fronteira -----
def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')

    print(' fronteira:', ', '.join(partes))


# ----- PASSO 2: expandir um nó -----
def expandir(no, explorados):
    f_atual, g_atual, cidade_atual, caminho = no
    filhos = []

    for vizinho, custo_estrada in mapa_romenia[cidade_atual]:
        if vizinho in explorados:
            continue

        novo_g = g_atual + custo_estrada
        novo_f = novo_g + heuristica_bucareste[vizinho]

        filhos.append((novo_f, novo_g, vizinho, caminho + [vizinho]))

    return filhos


# ----- PASSO 3: preparar a fronteira -----
inicio = 'Arad'
fronteira = [(heuristica_bucareste[inicio], 0, inicio, [inicio])]
explorados = set()


# ----- PASSO 4: repetir seis rodadas -----
for rodada in range(1, 7):
    fronteira.sort(key=lambda no: no[0])
    no = fronteira.pop(0)
    cidade = no[2]
    explorados.add(cidade)

    print(f'Rodada {rodada}: expandindo {cidade} (f={no[0]}, g={no[1]})')

    fronteira = fronteira + expandir(no, explorados)

    mostrar_fronteira(fronteira)
    print(' explorados:', sorted(explorados))
    print()
