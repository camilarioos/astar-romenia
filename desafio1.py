
# -*- coding: utf-8 -*-
# desafio1.py — Desafios da busca A*

# Importa os dados do mapa da Romênia.
from mapa import mapa_romenia, heuristica_bucareste


# ----- Parte 1 -----
# Imprimir as cidades que têm exatamente 1 estrada.

print('--- Cidades com exatamente 1 estrada ---')

for cidade, vizinhos in mapa_romenia.items():
    if len(vizinhos) == 1:
        print(cidade)


# ----- Parte 2 -----
# Imprimir as cidades com h(n) menor que 200 km.

print()
print('--- Cidades com h(n) menor que 200 km ---')

for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade)



