import time

from src.bfs import bfs_caminho
from src.dfs import dfs_caminho


def _peso_total_caminho(grafo, caminho):
    if not caminho:
        return None
    trechos = grafo.trechos_do_caminho(caminho)
    return sum(peso for _a, _b, _via, peso in trechos)


def comparar_bfs_dfs(grafo, origem, destino):
    """
    Executa BFS e DFS no mesmo par (origem, destino) e devolve um dicionário
    com as métricas individuais e uma tabela pronta para exibição.
    """
    t0 = time.perf_counter()
    bfs_paradas, bfs_cam, bfs_ordem, bfs_ops = bfs_caminho(grafo, origem, destino)
    bfs_ms = (time.perf_counter() - t0) * 1000.0

    t1 = time.perf_counter()
    dfs_paradas, dfs_cam, dfs_ordem, dfs_ops = dfs_caminho(grafo, origem, destino)
    dfs_ms = (time.perf_counter() - t1) * 1000.0

    bfs_peso = _peso_total_caminho(grafo, bfs_cam)
    dfs_peso = _peso_total_caminho(grafo, dfs_cam)

    diferenca_paradas = None
    if bfs_paradas is not None and dfs_paradas is not None:
        diferenca_paradas = dfs_paradas - bfs_paradas

    bfs_info = {
        "algoritmo": "BFS",
        "paradas": bfs_paradas,
        "caminho": bfs_cam,
        "visitados": len(bfs_ordem),
        "ordem": bfs_ordem,
        "operacoes": bfs_ops,
        "peso_total": bfs_peso,
        "tempo_ms": bfs_ms,
    }

    dfs_info = {
        "algoritmo": "DFS",
        "paradas": dfs_paradas,
        "caminho": dfs_cam,
        "visitados": len(dfs_ordem),
        "ordem": dfs_ordem,
        "operacoes": dfs_ops,
        "peso_total": dfs_peso,
        "tempo_ms": dfs_ms,
    }

    tabela = [
        {
            "Algoritmo": "BFS (Menor nº de paradas)",
            "Paradas": bfs_paradas if bfs_paradas is not None else "Sem rota",
            "Vértices visitados": bfs_info["visitados"],
            "Operações": bfs_ops,
            "Peso total (info)": bfs_peso if bfs_peso is not None else "-",
            "Tempo (ms)": round(bfs_ms, 4),
        },
        {
            "Algoritmo": "DFS (Alternativa em profundidade)",
            "Paradas": dfs_paradas if dfs_paradas is not None else "Sem rota",
            "Vértices visitados": dfs_info["visitados"],
            "Operações": dfs_ops,
            "Peso total (info)": dfs_peso if dfs_peso is not None else "-",
            "Tempo (ms)": round(dfs_ms, 4),
        },
    ]

    return {
        "origem": origem,
        "destino": destino,
        "alcancavel": bfs_paradas is not None,
        "diferenca_paradas": diferenca_paradas,
        "bfs": bfs_info,
        "dfs": dfs_info,
        "tabela": tabela,
    }


def encontrar_rotas_piores_dfs(grafo):
    """
    Varre os pares alcançáveis do grafo e lista aqueles em que a DFS
    devolve mais paradas do que o mínimo garantido pela BFS.
    """
    vertices = grafo.vertices()
    casos = []

    for origem in vertices:
        for destino in vertices:
            if origem == destino:
                continue
            res = comparar_bfs_dfs(grafo, origem, destino)
            if res["alcancavel"] and res["diferenca_paradas"] > 0:
                casos.append(
                    {
                        "Origem": origem,
                        "Destino": destino,
                        "Paradas BFS": res["bfs"]["paradas"],
                        "Paradas DFS": res["dfs"]["paradas"],
                        "Diferença": res["diferenca_paradas"],
                    }
                )

    casos.sort(key=lambda item: (-item["Diferença"], item["Origem"], item["Destino"]))
    return casos
