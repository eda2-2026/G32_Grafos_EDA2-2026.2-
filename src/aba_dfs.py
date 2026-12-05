import pandas as pd
import streamlit as st

from src.dfs import dfs_caminho


def mostrar(grafo):
    st.subheader("Rota Alternativa (Busca em Profundidade — DFS)")
    st.caption(
        "A DFS explora um ramo até o fim antes de retroceder. Ela encontra uma rota válida "
        "quando existe caminho, mas não garante o menor número de paradas."
    )

    vertices = sorted(grafo.vertices())
    if len(vertices) < 2:
        st.info("Cadastre pelo menos dois pontos para buscar rotas.")
        return

    col_o, col_d = st.columns(2)
    origem = col_o.selectbox("Origem", vertices, index=0, key="dfs_origem")
    destino = col_d.selectbox(
        "Destino", vertices, index=min(1, len(vertices) - 1), key="dfs_destino"
    )

    paradas, caminho, ordem, operacoes = dfs_caminho(grafo, origem, destino)

    m1, m2, m3 = st.columns(3)
    m1.metric("Paradas (DFS)", paradas if paradas is not None else "-")
    m2.metric("Vértices visitados", len(ordem))
    m3.metric("Operações", operacoes)

    if not caminho:
        st.error(f"Não existe caminho dirigido de **{origem}** até **{destino}**.")
    else:
        st.success(" -> ".join(caminho))
        trechos = grafo.trechos_do_caminho(caminho)
        if trechos:
            df_trechos = pd.DataFrame(
                trechos, columns=["Origem", "Destino", "Via", "Peso (info)"]
            )
            st.table(df_trechos)

    with st.expander("Ordem de visitação da DFS"):
        st.write(" -> ".join(ordem))
