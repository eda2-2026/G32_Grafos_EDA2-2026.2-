import pandas as pd
import streamlit as st

from src.bfs import bfs_caminho


def mostrar(grafo):
    st.subheader("Menor rota por número de trechos (BFS)")
    st.caption(
        "A BFS minimiza o número de trechos, não o tempo. O tempo total "
        "abaixo é apenas informativo."
    )

    pontos = sorted(grafo.vertices())
    if len(pontos) < 2:
        st.info("Cadastre pelo menos dois pontos para consultar uma rota.")
        return

    col1, col2 = st.columns(2)
    origem = col1.selectbox("Origem", pontos, key="rota_origem")
    destino = col2.selectbox(
        "Destino", pontos, index=min(1, len(pontos) - 1), key="rota_destino"
    )

    trechos, caminho, visitados, operacoes = bfs_caminho(grafo, origem, destino)

    if trechos is None:
        st.warning(f"Não existe caminho de {origem} até {destino}.")
        st.caption(f"Pontos visitados na busca: {len(visitados)} | Operações: {operacoes}")
        return

    detalhe = grafo.trechos_do_caminho(caminho)
    tempo_total = sum(p for _o, _d, _v, p in detalhe)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Trechos", trechos)
    m2.metric("Tempo total (informativo)", f"{tempo_total:g}")
    m3.metric("Pontos visitados", len(visitados))
    m4.metric("Operações", operacoes)

    st.write(" → ".join(caminho))
    if detalhe:
        st.dataframe(
            pd.DataFrame(detalhe, columns=["origem", "destino", "via", "peso"]),
            hide_index=True,
            use_container_width=True,
        )


def mostrar_conexoes(grafo):
    with st.expander("Ver todas as conexões cadastradas"):
        st.dataframe(
            pd.DataFrame(grafo.arestas(), columns=["origem", "destino", "peso", "via"]),
            hide_index=True,
            use_container_width=True,
        )