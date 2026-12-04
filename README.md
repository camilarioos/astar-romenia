# Busca A* em Python — Mapa da Romênia

**Disciplina:** Engenharia de Software  
**Linguagem:** Python
**Autora**: Camila Rios

## 1. Sobre o projeto

Este projeto apresenta a implementação do algoritmo de busca A* utilizando o mapa da Romênia como exemplo prático.

O desenvolvimento foi dividido em seis fases, com o objetivo de construir o algoritmo gradualmente, começando pela exploração dos dados do mapa e avançando até a implementação completa da busca.

O algoritmo procura encontrar um caminho de menor custo entre uma cidade de origem e uma cidade de destino. Para isso, considera o custo já percorrido e uma estimativa do custo que ainda falta percorrer.

Além das fases principais, o projeto contém seis exercícios complementares que permitem explorar o funcionamento da busca, testar diferentes critérios de ordenação e observar os resultados de alterações no algoritmo.

## 2. Fundamentos do algoritmo A*

O algoritmo A* utiliza três valores principais para avaliar os caminhos:

- **g(n):** custo real acumulado desde a cidade inicial até a cidade atual.
- **h(n):** estimativa do custo restante até o destino. Neste projeto, é utilizada a distância em linha reta até Bucareste.
- **f(n):** custo total estimado do caminho, calculado pela soma de g(n) e h(n).

A fórmula utilizada é:

**f(n) = g(n) + h(n)**

O algoritmo utiliza esses valores para decidir qual cidade deve ser explorada primeiro. A fronteira é organizada pelo menor valor de f(n), priorizando os caminhos com menor custo total estimado.

### Estruturas utilizadas

**Mapa da Romênia:** representa as cidades e suas conexões. Cada cidade possui uma lista de vizinhos e os respectivos custos das estradas.

**Heurística:** armazena a estimativa da distância em linha reta de cada cidade até Bucareste.

**Fronteira:** lista que guarda os nós que ainda podem ser explorados. Cada nó é representado por uma tupla com quatro elementos:

`(f, g, cidade, caminho)`

**Explorados:** conjunto utilizado para armazenar as cidades que já foram expandidas, evitando que sejam processadas novamente.

## 3. Desenvolvimento por fases

### Fase 1 — Exploração dos dados

Arquivo: `Fases/fase1_explorar.py`

A primeira fase apresenta a estrutura dos dados do mapa da Romênia, sem realizar uma busca.

São explorados:
- A quantidade de cidades e valores heurísticos.
- Os vizinhos de uma cidade.
- A estrutura das listas e tuplas.
- O acesso aos elementos de uma tupla.
- A utilização do laço `for` para percorrer as estradas.
- A consulta aos valores da heurística.

O objetivo é compreender como os dados estão organizados antes de utilizá-los no algoritmo.

### Fase 2 — Caminhos e custos

Arquivo: `Fases/fase2_caminhos.py`

Nesta fase são desenvolvidas funções para calcular o custo de uma estrada e o custo total de um caminho.

Também são apresentados os valores g(n), h(n) e f(n) para cada cidade de um percurso.

São comparados dois caminhos diferentes entre Arad e Bucareste, permitindo observar como os custos acumulados e as estimativas influenciam a avaliação de cada rota.

### Fase 3 — Fronteira e estrutura dos nós

Arquivo: `Fases/fase3_fronteira.py`

A terceira fase introduz a estrutura utilizada para representar os nós da busca.

Cada nó armazena:
- O custo estimado total (f).
- O custo real acumulado (g).
- A cidade atual.
- O caminho percorrido.

A fronteira é criada com a cidade inicial, recebe seus vizinhos e é ordenada pelo valor de f(n). Assim, é possível identificar qual nó será selecionado para a próxima expansão.

### Fase 4 — Expansão dos nós

Arquivo: `Fases/fase4_expandir.py`

Nesta etapa, a expansão dos nós é organizada em funções.

A função `expandir()` recebe um nó e o conjunto de cidades exploradas. Em seguida, percorre seus vizinhos, calcula os novos custos e retorna os nós filhos que poderão ser adicionados à fronteira.

Também são realizadas rodadas de expansão manual, permitindo acompanhar as alterações na fronteira e no conjunto de explorados.

### Fase 5 — Implementação da busca com while

Arquivo: `Fases/fase5_busca.py`

A quinta fase reúne as etapas anteriores em um processo de busca automatizado utilizando o laço `while`.

A cada iteração:
1. A fronteira é ordenada pelo menor valor de f(n).
2. O primeiro nó é retirado da fronteira.
3. É verificado se a cidade atual corresponde ao destino.
4. A cidade é adicionada ao conjunto de explorados.
5. Seus vizinhos são percorridos e os novos nós são adicionados à fronteira.

O processo continua até que o destino seja encontrado ou não existam mais nós para explorar.

### Fase 6 — Implementação completa do A*

Arquivo: `Fases/a_estrela.py`

A última fase reúne a implementação completa do algoritmo A*.

A função `busca_a_estrela()` recebe a cidade inicial, o destino, o mapa e a heurística. Também possui um parâmetro que permite controlar a exibição do acompanhamento da busca.

O programa apresenta:
- A cidade que está sendo expandida.
- Os valores de g(n), h(n) e f(n).
- A organização da fronteira.
- O caminho encontrado.
- O custo real total e a quantidade de passos.

Também são realizados testes com outras cidades de origem, mantendo Bucareste como destino.

## 4. Exercícios complementares

Os exercícios estão organizados na pasta `Desafios/` e complementam o desenvolvimento das seis fases.

### Exercício 1 — Análise do mapa

Arquivo: `Desafios/desafio1.py`

Realiza consultas sobre os dados do mapa, identificando:
- Cidades com exatamente uma estrada.
- Cidades com valor heurístico inferior a 200 km.
- A estrada de maior custo do mapa.

### Exercício 2 — Custo dos caminhos

Arquivo: `Desafios/desafio2.py`

Calcula o custo total de um caminho específico e apresenta os valores de g(n), h(n) e f(n) para cada cidade percorrida.

### Exercício 3 — Ordenação da fronteira

Arquivo: `Desafios/desafio3.py`

Realiza a expansão dos vizinhos de Sibiu e compara duas formas de ordenar a fronteira:
- Pelo menor valor de f(n).
- Pelo menor valor de g(n).

O exercício permite observar como diferentes critérios alteram a seleção do próximo nó.

### Exercício 4 — Rodadas de expansão

Arquivo: `Desafios/desafio4.py`

Implementa funções para mostrar a fronteira e expandir os nós. Em seguida, executa seis rodadas de expansão, exibindo as cidades selecionadas e o conjunto de explorados.

### Exercício 5 — Alterações no critério de busca

Arquivo: `Desafios/desafio5.py`

Apresenta duas modificações no funcionamento da busca:

- **Exercício 1:** altera a ordenação da fronteira para considerar somente a heurística h(n), sem somar o custo já percorrido.
- **Exercício 2:** modifica o teste do objetivo para verificar se o destino foi encontrado durante a geração dos vizinhos, em vez de verificar somente quando o nó é retirado da fronteira.

Essas alterações permitem observar como mudanças no critério de seleção e no momento do teste de objetivo podem influenciar o resultado da busca.


### Exercício 6 — Heurística e diferentes origens

Arquivo: `Desafios/desafio6.py`

Realiza experimentos para observar o comportamento da busca A*:

- Executa uma busca com heurística igual a zero para todas as cidades, registrando o caminho, o custo total e a quantidade de iterações.
- Executa novas buscas a partir de Lugoj, Mehadia e Eforie, mantendo Bucareste como destino.
- Apresenta o caminho encontrado, o custo total e a quantidade de iterações de cada execução.

O exercício permite comparar o comportamento da busca em diferentes situações e observar a quantidade de iterações realizadas.

## 5. Estrutura do projeto

```text
astar-romenia/
│
├── Fases/
│   ├── mapa.py
│   ├── fase1_explorar.py
│   ├── fase2_caminhos.py
│   ├── fase3_fronteira.py
│   ├── fase4_expandir.py
│   ├── fase5_busca.py
│   └── a_estrela.py
│
├── Desafios/
│   ├── desafio1.py
│   ├── desafio2.py
│   ├── desafio3.py
│   ├── desafio4.py
│   ├── desafio5.py
│   └── desafio6.py
│
├── .gitignore
└── README.md
```
## 6. Arquitetura e fluxo de funcionamento

O projeto foi organizado em três partes principais, cada uma com uma responsabilidade específica.

### Organização dos componentes

**Arquivo `Fases/mapa.py`**

Armazena os dados utilizados pelo algoritmo, incluindo:
- Cidades e suas conexões.
- Distâncias entre as cidades.
- Valores heurísticos de cada cidade até Bucareste.

**Pasta `Fases/`**

Contém as etapas de desenvolvimento do algoritmo A*, desde a exploração do mapa até a implementação da busca completa.

**Pasta `Desafios/`**

Reúne exercícios complementares que exploram diferentes comportamentos do algoritmo e critérios de seleção dos nós.

### Fluxo de funcionamento do algoritmo A*

A busca pelo melhor caminho segue uma sequência de etapas:

1. **Inicialização:** recebe a cidade de origem e o destino.
2. **Criação da fronteira:** adiciona a cidade inicial à lista de cidades que serão analisadas.
3. **Ordenação:** organiza a fronteira considerando o menor valor de f(n).
4. **Seleção:** seleciona a cidade com o menor custo estimado.
5. **Verificação:** verifica se a cidade selecionada é o destino.
6. **Expansão:** se o destino não foi encontrado, analisa as cidades vizinhas.
7. **Atualização:** calcula os custos e adiciona novos caminhos à fronteira.
8. **Finalização:** quando o destino é encontrado, retorna o caminho percorrido e a distância total.

O processo se repete até encontrar o destino ou até que não existam mais caminhos para explorar.

### Representação do fluxo

```text
Início
  |
  v
Receber origem e destino
  |
  v
Inicializar fronteira
  |
  v
Ordenar pelo menor f(n)
  |
  v
Selecionar uma cidade
  |
  v
Destino encontrado?
  |             |
 Sim            Não
  |             |
  v             v
Retornar       Explorar
caminho        cidades vizinhas
e distância        |
                   v
              Atualizar fronteira
                   |
                   v
              Repetir o processo
```

Essa estrutura permite visualizar como os dados do mapa, a fronteira e as cidades exploradas trabalham em conjunto para encontrar um caminho até o destino.

## 7. Como executar o projeto

### Pré-requisitos

- Python instalado.
- Git (opcional, para clonar o repositório).

### Clonar o repositório

```bash
git clone https://github.com/camilarioos/astar-romenia.git
```

Entre na pasta do projeto:

```bash
cd astar-romenia
```

### Executar o algoritmo principal

Na pasta principal do projeto, execute:

```bash
python -m Fases.a_estrela
```

Para executar os exercícios individualmente, utilize, por exemplo:

```bash
python -m Desafios.desafio1
```

Basta substituir `desafio1` pelo nome do arquivo desejado.

## 8. Resultado da busca

Na execução principal, utilizando Arad como origem e Bucareste como destino, o algoritmo encontrou o seguinte caminho:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

**Custo real total:** 418 km  
**Quantidade de passos:** 4

O resultado corresponde ao apresentado na Figura 3.24 do livro *Inteligência Artificial*, de Stuart Russell e Peter Norvig.

O programa também realiza testes com outras cidades de origem, permitindo verificar o funcionamento da busca em diferentes situações.

## 9. Tecnologias utilizadas

- **Python:** implementação do algoritmo e dos exercícios.
- **Git:** controle de versão do projeto.
- **GitHub:** armazenamento e compartilhamento do repositório.
- **Visual Studio Code:** ambiente utilizado para desenvolvimento.

## 10. Referência bibliográfica

RUSSELL, Stuart; NORVIG, Peter. *Inteligência Artificial*. 3. ed. Rio de Janeiro: Elsevier, 2013.


## 11. Como executar as fases e os exercícios

Todos os comandos devem ser executados no terminal a partir da pasta principal do projeto (`astar-romenia`).

### Execução das fases

Para executar cada fase individualmente, utilize os comandos abaixo:

| Fase | Comando |
|---|---|
| Fase 1 — Exploração dos dados | `python -m Fases.fase1_explorar` |
| Fase 2 — Caminhos e custos | `python -m Fases.fase2_caminhos` |
| Fase 3 — Fronteira | `python -m Fases.fase3_fronteira` |
| Fase 4 — Expansão dos nós | `python -m Fases.fase4_expandir` |
| Fase 5 — Busca com while | `python -m Fases.fase5_busca` |
| Fase 6 — Busca A* completa | `python -m Fases.a_estrela` |

### Execução dos exercícios

Os exercícios complementares também podem ser executados individualmente:

```bash
python -m Desafios.desafio1
```

Para executar outro exercício, substitua o número pelo arquivo desejado, de `desafio1` até `desafio6`.


### Resultados da execução das fases

As seis fases foram executadas individualmente para verificar seu funcionamento.

| Fase | Resultado da verificação |
|---|---|
| Fase 1 | Exploração das 20 cidades e dos valores heurísticos |
| Fase 2 | Comparação de caminhos com custos de 450 km e 418 km |
| Fase 3 | Criação e ordenação da fronteira pelo valor de f(n) |
| Fase 4 | Expansão dos nós e atualização dos explorados |
| Fase 5 | Busca com resultado de 418 km em 4 estradas |
| Fase 6 | Busca A* completa, com resultado de 418 km em 4 estradas |

Os resultados confirmam o funcionamento das etapas implementadas e permitem acompanhar a evolução do algoritmo até sua versão completa.
