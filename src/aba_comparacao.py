import pandas as pd
import streamlit as st

from src.comparacao import comparar_bfs_dfs, encontrar_rotas_piores_dfs


def mostrar(grafo):
    st.subheader("Comparação: BFS vs. DFS")
    st.info(
        "**Nota importante:** a BFS garante o **menor número de paradas (arestas)**, "
        "não o menor tempo/peso acumulado. A DFS encontra um caminho qualquer sem garantia "
        "de otimalidade."
    )

    vertices = sorted(grafo.vertices())
    if len(vertices) < 2:
        st.info("Cadastre pelo menos dois pontos para comparar os algoritmos.")
        return

    default_o = vertices.index("Terminal Norte") if "Terminal Norte" in vertices else 0
    default_d = vertices.index("Parque") if "Parque" in vertices else min(1, len(vertices) - 1)

    col_o, col_d = st.columns(2)
    origem = col_o.selectbox("Origem", vertices, index=default_o, key="comp_origem")
    destino = col_d.selectbox("Destino", vertices, index=default_d, key="comp_destino")

    res = comparar_bfs_dfs(grafo, origem, destino)

    if not res["alcancavel"]:
        st.error(f"Não existe caminho dirigido de **{origem}** até **{destino}**.")
    else:
        diff = res["diferenca_paradas"]
        if diff > 0:
            st.warning(
                f"Para este trajeto, a **DFS** encontrou uma rota com **{diff} parada(s) a mais** "
                f"que a **BFS** ({res['dfs']['paradas']} vs. {res['bfs']['paradas']})."
            )
        else:
            st.success(
                f"Para este trajeto, BFS e DFS encontraram rotas com o mesmo número de paradas "
                f"({res['bfs']['paradas']})."
            )

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Caminho BFS (mínimo de paradas):**")
            st.write(" -> ".join(res["bfs"]["caminho"]))
        with c2:
            st.markdown("**Caminho DFS (profundidade):**")
            st.write(" -> ".join(res["dfs"]["caminho"]))

    st.markdown("### Tabela Comparativa")
    st.table(pd.DataFrame(res["tabela"]))

    if res["alcancavel"]:
        st.markdown("### Gráfico de Métricas")
        df_grafico = pd.DataFrame(
            {
                "Métrica": ["Paradas", "Vértices visitados", "Operações"],
                "BFS": [
                    res["bfs"]["paradas"],
                    res["bfs"]["visitados"],
                    res["bfs"]["operacoes"],
                ],
                "DFS": [
                    res["dfs"]["paradas"],
                    res["dfs"]["visitados"],
                    res["dfs"]["operacoes"],
                ],
            }
        ).set_index("Métrica")
        st.bar_chart(df_grafico)

    if grafo.num_vertices() <= 50:
        st.markdown("---")
        st.markdown("### Pares da rede onde a DFS devolve mais paradas que a BFS")
        piores = encontrar_rotas_piores_dfs(grafo)
        if piores:
            st.dataframe(pd.DataFrame(piores))
        else:
            st.info("Na rede atual, a DFS coincidiu com a BFS em todos os pares alcançáveis.")
