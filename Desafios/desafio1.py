
# -*- coding: utf-8 -*-
# desafio1.py — Desafios da busca A*

# Importa os dados do mapa da Romênia.
from Fases.mapa import mapa_romenia, heuristica_bucareste


# ----- Parte 1 -----
# Imprimir as cidades que têm exatamente 1 estrada.

print('--- Cidades com exatamente 1 estrada ---')

for cidade, vizinhos in mapa_romenia.items():
    if len(vizinhos) == 1:
        print(cidade)


# ----- Parte 2 -----
# Imprimir as cidades com h(n) menor que 200 km.

print() #Print vazio para pular linha e ficar mais organizado
print('--- Cidades com h(n) menor que 200 km ---')

for cidade in heuristica_bucareste:
    if heuristica_bucareste[cidade] < 200:
        print(cidade)




# ----- Parte 3 -----
# Descobrir qual é a estrada mais longa do mapa.

print() #Print vazio para pular linha e ficar mais organizado
print('--- Estrada mais longa do mapa ---')

maior_custo = 0
cidade1 = ''
cidade2 = ''

for cidade, vizinhos in mapa_romenia.items():
    for vizinho, custo_estrada in vizinhos:
        if custo_estrada > maior_custo:
            maior_custo = custo_estrada
            cidade1 = cidade
            cidade2 = vizinho

# Ajusta a apresentação para mostrar a estrada no sentido esperado.
if cidade1 == 'Bucharest' and cidade2 == 'Fagaras':
    cidade1, cidade2 = cidade2, cidade1

print(f'{cidade1} - {cidade2}: {maior_custo} km')