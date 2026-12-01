# Busca A* em Python — Mapa da Romênia

**Aluno:** Camila Rios
**Disciplina:** Engenharia de Software

## Sobre o projeto

Este projeto implementa o algoritmo de busca A* utilizando o mapa da Romênia como exemplo. O desenvolvimento foi realizado em seis fases, acompanhando passo a passo a construção do algoritmo.

O objetivo é encontrar o caminho de menor custo entre duas cidades, utilizando o custo percorrido e a heurística até o destino.

## Estrutura do projeto

O repositório está organizado em duas pastas principais:

### Fases

Contém os arquivos desenvolvidos durante as seis fases do projeto.

| Arquivo | Conteúdo |
|---|---|
| `mapa.py` | Dados do mapa da Romênia e heurísticas |
| `fase1_explorar.py` | Exploração dos dados do mapa |
| `fase2_caminhos.py` | Cálculo de caminhos e custos |
| `fase3_fronteira.py` | Estrutura dos nós e da fronteira |
| `fase4_expandir.py` | Expansão dos nós e conjunto de explorados |
| `fase5_busca.py` | Implementação da busca com laço `while` |
| `a_estrela.py` | Implementação completa do algoritmo A* |

### Desafios

Contém os exercícios complementares propostos durante o desenvolvimento.

| Arquivo | Conteúdo |
|---|---|
| `desafio1.py` | Análise das cidades, heurísticas e estradas |
| `desafio2.py` | Cálculo de custos de caminhos e valores g, h e f |
| `desafio3.py` | Expansão manual de nós e ordenação da fronteira |
| `desafio4.py` | Análise das rodadas de expansão |
| `desafio5.py` | Alterações na ordenação e no teste do objetivo |
| `desafio6.py` | Heurística zero, diferentes cidades de origem e iterações |

## Como executar

É necessário ter o Python instalado.

Na pasta principal do projeto, execute:

```bash
python -m Fases.a_estrela
```

## Resultado

O algoritmo encontrou o seguinte caminho de Arad até Bucharest:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

**Custo real total:** 418 km  
**Quantidade de passos:** 4

O resultado corresponde ao apresentado na Figura 3.24 do livro *Inteligência Artificial*, de Russell e Norvig.

## Tecnologias utilizadas

- Python
- Git
- GitHub
- Visual Studio Code

## Referência

RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013.