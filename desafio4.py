
# -*- coding: utf-8 -*-
# exercicio4.py — Exercício: expandir até a rodada 6.

from mapa import mapa_romenia, heuristica_bucareste

# ----- PASSO 1: mostrar a fronteira -----
def mostrar_fronteira(fronteira):
    """Imprime cada nó da fronteira como Cidade(f=...)."""
    partes = []

    for f, g, cidade, caminho in fronteira:
        partes.append(f'{cidade}(f={f})')

    print(' fronteira:', ', '.join(partes))


