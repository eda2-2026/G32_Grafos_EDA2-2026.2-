from src.bfs import reconstruir_caminho


def dfs_caminho(grafo, origem, destino):
    """
    Busca em profundidade iterativa no grafo dirigido entre origem e destino.
    Mantém o mesmo contrato de retorno da BFS: (paradas, caminho, ordem, operacoes).
    """
    if origem not in grafo:
        raise KeyError(f"Origem '{origem}' não existe.")
    if destino not in grafo:
        raise KeyError(f"Destino '{destino}' não existe.")

    visitados = {origem}
    anterior = {v: None for v in grafo.vertices()}
    ordem = [origem]
    operacoes = 1

    if origem == destino:
        return 0, [origem], ordem, operacoes

    pilha = [(origem, 0)]
    encontrou = False

    while pilha and not encontrou:
        u, idx = pilha[-1]
        vizs = grafo.vizinhos(u)

        if idx < len(vizs):
            pilha[-1] = (u, idx + 1)
            v, _peso, _via = vizs[idx]
            operacoes += 1
            if v not in visitados:
                visitados.add(v)
                anterior[v] = u
                ordem.append(v)
                operacoes += 1
                if v == destino:
                    encontrou = True
                    break
                pilha.append((v, 0))
        else:
            pilha.pop()

    if not encontrou:
        return None, [], ordem, operacoes

    caminho = reconstruir_caminho(anterior, origem, destino)
    return len(caminho) - 1, caminho, ordem, operacoes


def numerar_componentes_dfs(grafo):
    """
    Atribui um número inteiro (1, 2, ...) a cada vértice de modo que vértices
    da mesma componente conexa recebam o mesmo número e de componentes diferentes
    recebam números diferentes (desconsiderando a direção das arestas).
    """
    adj_nao_dir = {v: [] for v in grafo.vertices()}
    for u, v, _peso, _via in grafo.arestas():
        adj_nao_dir[u].append(v)
        adj_nao_dir[v].append(u)

    componente = {}
    comp_id = 0

    for inicio in grafo.vertices():
        if inicio in componente:
            continue

        comp_id += 1
        componente[inicio] = comp_id
        pilha = [(inicio, 0)]

        while pilha:
            u, idx = pilha[-1]
            vizs = adj_nao_dir[u]
            if idx < len(vizs):
                pilha[-1] = (u, idx + 1)
                v = vizs[idx]
                if v not in componente:
                    componente[v] = comp_id
                    pilha.append((v, 0))
            else:
                pilha.pop()

    return componente


def dfs_pre_post(grafo, ordem_vertices=None):
    """
    Executa DFS iterativa completa no grafo dirigido calculando os tempos pre e post
    de cada vértice e devolvendo (pre, post, arvores).
    """
    vertices = list(ordem_vertices) if ordem_vertices is not None else grafo.vertices()
    visitados = set()
    pre = {}
    post = {}
    arvores = []
    tempo = 1

    for inicio in vertices:
        if inicio in visitados:
            continue

        arvore = []
        visitados.add(inicio)
        pre[inicio] = tempo
        tempo += 1
        arvore.append(inicio)
        pilha = [(inicio, 0)]

        while pilha:
            u, idx = pilha[-1]
            vizs = grafo.vizinhos(u)
            if idx < len(vizs):
                pilha[-1] = (u, idx + 1)
                v, _peso, _via = vizs[idx]
                if v not in visitados:
                    visitados.add(v)
                    pre[v] = tempo
                    tempo += 1
                    arvore.append(v)
                    pilha.append((v, 0))
            else:
                pilha.pop()
                post[u] = tempo
                tempo += 1

        arvores.append(arvore)

    return pre, post, arvores
