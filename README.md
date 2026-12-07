# Rota em Ordem — Planejador de Rotas e Análise de Conectividade

## Integrantes

| Matrícula | Nome |
| ----- | ----- |
| 231027005 | Maria Samara |
| 231039140 | Marjorie Mitzi |

> [!NOTE]
> **Vídeo da Apresentação:** [Clique aqui para assistir no YouTube](https://www.youtube.com/watch?v=9yWfyxJ-xJM&feature=youtu.be)

---

## 1. Sobre o projeto

O **Rota em Ordem** é uma aplicação em Python desenvolvida para a disciplina de **Estruturas de Dados 2 (EDA2 — 2026.2)** que modela uma rede urbana de pontos e linhas de transporte como um **grafo dirigido**, representado por **lista de adjacência** e carregado a partir de um arquivo CSV (`dados/rotas.csv`).

O sistema responde a três perguntas centrais sobre a rede:

1. **Qual é a rota com o menor número de paradas entre dois pontos?** (Busca em Largura — BFS)
2. **Que rotas alternativas existem e como elas se comparam à menor rota?** (Busca em Profundidade — DFS iterativa comparada à BFS)
3. **A rede é conectada? É possível ir e voltar entre quaisquer pontos ou há regiões isoladas?** (Componentes conexos, conexidade forte via grafo reverso $G^R$ e Componentes Fortemente Conexas com Kosaraju)

> [!IMPORTANT]
> **Escopo e limitação:** a BFS minimiza o **número de paradas (arestas)**, e não o tempo ou peso acumulado das vias. O campo `peso` presente no CSV é exibido apenas de forma informativa — a otimização por pesos (como no algoritmo de Dijkstra) ficou fora do escopo para focar na comparação entre BFS, DFS e conectividade.

## 2. Funcionalidades

* **Cadastro de Conexões:** barra lateral para inserir novos trechos dirigidos (`origem`, `destino`, `via` e `peso` informativo), com validação contra campos vazios, pesos negativos e conexões duplicadas, salvando diretamente no CSV.
* **Menor Rota (BFS):** calcula o caminho com o mínimo de paradas em tempo $O(n + m)$ usando fila (`deque`) e lista todos os trechos percorridos.
* **Alternativas (DFS Iterativa):** encontra uma rota válida usando pilha explícita (evitando estouro de recursão em grafos profundos), mantendo o mesmo formato de retorno da BFS e exibindo a ordem de visitação.
* **Análise de Conectividade:**
  * Verifica **conexidade forte** em $O(n + m)$ rodando BFS a partir de um vértice em $G$ e no grafo reverso $G^R$, apontando pontos sem ida ou sem volta.
  * Numera os **componentes conexos** da rede via DFS para evidenciar regiões isoladas.
  * Calcula todas as **Componentes Fortemente Conexas (CFCs)** com o algoritmo de **Kosaraju** (duas DFS usando tempos `pre`/`post` em ordem decrescente).
* **Comparação BFS vs. DFS:** executa ambos os algoritmos no mesmo par origem-destino, exibe tabela e gráfico comparativo (paradas, vértices visitados, operações, peso informativo e tempo em ms) e lista todos os pares da rede em que a DFS devolve mais paradas do que a BFS.
* **Testes Automatizados:** suíte com **37 testes unitários** validando grafo, persistência em CSV, BFS, DFS iterativa, conectividade, Kosaraju e comparação.

## 3. Tecnologias utilizadas

* **Python 3** (Linguagem principal)
* **Streamlit** (Interface Web interativa)
* **Pandas** (Leitura do CSV e exibição de tabelas/gráficos)
* **Unittest** (Testes automatizados de unidade)

## 4. Estrutura do projeto

```text
G32_Grafos_EDA2-2026.2-/
├── app.py                     # Interface web principal e integração das abas
├── requirements.txt           # Dependências do sistema (streamlit, pandas)
├── README.md                  # Documentação do projeto
├── dados/
│   └── rotas.csv              # Base de pontos, vias dirigidas e pesos informativos
├── src/
│   ├── __init__.py
│   ├── grafo.py               # Grafo dirigido em lista de adjacência, reverso G^R e CSV
│   ├── bfs.py                 # Busca em Largura (distâncias e menor número de paradas)
│   ├── dfs.py                 # Busca em Profundidade iterativa, componentes e pre/post
│   ├── conectividade.py       # Componentes conexos, conexidade forte e CFC (Kosaraju)
│   ├── comparacao.py          # Comparativo BFS vs. DFS e busca de pares com rotas piores
│   ├── cadastro.py            # Barra lateral para cadastro e persistência de conexões
│   ├── rota.py                # Aba de menor rota (BFS) e visualização das conexões
│   ├── aba_dfs.py             # Aba de rotas alternativas (DFS)
│   ├── aba_conectividade.py   # Aba de conectividade, conexidade forte e CFCs
│   └── aba_comparacao.py      # Aba de comparação gráfica e tabular BFS vs. DFS
└── tests/
    ├── __init__.py
    ├── test_grafo.py          # Testes do grafo e da leitura/escrita em CSV
    ├── test_bfs.py            # Testes da Busca em Largura
    ├── test_dfs.py            # Testes da Busca em Profundidade iterativa e componentes
    ├── test_conectividade.py  # Testes de conexidade forte, componentes e Kosaraju
    └── test_comparacao.py     # Testes da comparação BFS vs. DFS
```

## 5. Como executar o sistema

### Passo 1 — Crie e ative o ambiente virtual

No Linux/macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

> [!TIP]
> **Execução no Windows (PowerShell):** utilize `python -m venv .venv` e ative o ambiente virtual executando `.\.venv\Scripts\Activate.ps1`.

### Passo 2 — Instale as dependências

```bash
python3 -m pip install -r requirements.txt
```

### Passo 3 — Execute a bateria de testes

```bash
python3 -m unittest discover -s tests -v
```

> [!IMPORTANT]
> **Qualidade verificada:** a suíte executa 37 testes cobrindo validação do grafo, menor número de paradas na BFS, segurança contra estouro de recursão na DFS iterativa, conexidade forte, CFCs de Kosaraju e consistência da comparação BFS vs. DFS.

### Passo 4 — Inicie a aplicação Web

```bash
python3 -m streamlit run app.py
```

A aplicação abrirá no seu navegador padrão (`http://localhost:8501`).