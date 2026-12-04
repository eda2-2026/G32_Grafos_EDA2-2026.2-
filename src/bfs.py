from collections import deque


def _bfs(grafo, origem, destino=None):
    if origem not in grafo:
        raise KeyError(f"Origem '{origem}' não existe.")
    if destino is not None and destino not in grafo:
        raise KeyError(f"Destino '{destino}' não existe.")

    dist = {v: None for v in grafo.vertices()}
    anterior = {v: None for v in grafo.vertices()}
    ordem = []
    operacoes = 0

    dist[origem] = 0
    fila = deque([origem])

    while fila:
        u = fila.popleft()
        operacoes += 1
        ordem.append(u)
        if u == destino:
            break
        for v, _peso, _via in grafo.vizinhos(u):
            operacoes += 1
            if dist[v] is None:
                dist[v] = dist[u] + 1
                anterior[v] = u
                fila.append(v)

    return dist, anterior, ordem, operacoes


def bfs_distancias(grafo, origem):
    return _bfs(grafo, origem)


def reconstruir_caminho(anterior, origem, destino):
    caminho = []
    atual = destino
    while atual is not None:
        caminho.append(atual)
        atual = anterior[atual]
    caminho.reverse()
    return caminho if caminho and caminho[0] == origem else []


def bfs_caminho(grafo, origem, destino):
    dist, anterior, ordem, operacoes = _bfs(grafo, origem, destino)
    if dist[destino] is None:
        return None, [], ordem, operacoes
    caminho = reconstruir_caminho(anterior, origem, destino)
    return dist[destino], caminho, ordem, operacoes