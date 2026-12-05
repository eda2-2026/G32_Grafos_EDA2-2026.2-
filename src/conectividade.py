from src.bfs import bfs_distancias
from src.dfs import dfs_pre_post, numerar_componentes_dfs


def componentes_conexos(grafo):
    """
    Retorna (mapa_componentes, grupos) usando DFS para numerar os componentes
    conexos da rede (desconsiderando a direção das vias).
    """
    mapa = numerar_componentes_dfs(grafo)
    grupos_por_id = {}
    for vertice, comp_id in mapa.items():
        grupos_por_id.setdefault(comp_id, []).append(vertice)

    grupos = [grupos_por_id[k] for k in sorted(grupos_por_id.keys())]
    return mapa, grupos


def analisar_conexidade_forte(grafo):
    """
    Decide se o grafo dirigido é fortemente conectado em O(n + m):
    roda BFS a partir de um vértice s em G e outra BFS a partir de s em G^R.
    """
    vertices = grafo.vertices()
    if len(vertices) <= 1:
        return {
            "fortemente_conectado": True,
            "origem_teste": vertices[0] if vertices else None,
            "alcancados_ida": list(vertices),
            "alcancados_volta": list(vertices),
            "sem_ida": [],
            "sem_volta": [],
        }

    origem = vertices[0]
    dist_ida, _ant_ida, ordem_ida, _ops_ida = bfs_distancias(grafo, origem)
    grafo_rev = grafo.reverso()
    dist_volta, _ant_volta, ordem_volta, _ops_volta = bfs_distancias(grafo_rev, origem)

    sem_ida = [v for v in vertices if dist_ida[v] is None]
    sem_volta = [v for v in vertices if dist_volta[v] is None]

    return {
        "fortemente_conectado": (len(sem_ida) == 0 and len(sem_volta) == 0),
        "origem_teste": origem,
        "alcancados_ida": ordem_ida,
        "alcancados_volta": ordem_volta,
        "sem_ida": sem_ida,
        "sem_volta": sem_volta,
    }


def eh_fortemente_conectado(grafo):
    """Retorna True se todo par de vértices do grafo for mutuamente alcançável."""
    return analisar_conexidade_forte(grafo)["fortemente_conectado"]


def componentes_fortemente_conexos(grafo):
    """
    Algoritmo de Kosaraju em O(n + m):
    1. Executa DFS em G calculando post[v] para todo vértice v.
    2. Constrói o grafo reverso G^R.
    3. Executa DFS em G^R na ordem decrescente de post[v].
    4. Cada árvore da segunda DFS é uma Componente Fortemente Conectada (CFC).
    """
    if grafo.num_vertices() == 0:
        return []

    _pre, post, _arvores = dfs_pre_post(grafo)
    ordem_decrescente = sorted(grafo.vertices(), key=lambda v: post[v], reverse=True)
    grafo_rev = grafo.reverso()
    _pre_rev, _post_rev, cfcs = dfs_pre_post(grafo_rev, ordem_vertices=ordem_decrescente)
    return cfcs
