import pandas as pd
import streamlit as st

from src.conectividade import (
    analisar_conexidade_forte,
    componentes_conexos,
    componentes_fortemente_conexos,
)


def mostrar(grafo):
    st.subheader("Análise de Conectividade da Rede")

    if grafo.num_vertices() == 0:
        st.info("A rede está vazia.")
        return

    res_forte = analisar_conexidade_forte(grafo)
    mapa_comp, grupos_conexos = componentes_conexos(grafo)
    cfcs = componentes_fortemente_conexos(grafo)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Pontos (V)", grafo.num_vertices())
    c2.metric("Conexões (E)", grafo.num_arestas())
    c3.metric("Componentes conexos", len(grupos_conexos))
    c4.metric("CFCs (Kosaraju)", len(cfcs))

    st.markdown("---")
    st.markdown("### Conexidade Forte (BFS em $G$ e em $G^R$)")
    origem = res_forte["origem_teste"]

    if res_forte["fortemente_conectado"]:
        st.success(
            f"A rede é **fortemente conectada**: a partir de **{origem}**, "
            "todos os pontos são alcançáveis na ida e conseguem retornar na volta."
        )
    else:
        st.warning(
            f"A rede **não** é fortemente conectada (teste em $O(n+m)$ a partir de **{origem}**)."
        )
        col_a, col_b = st.columns(2)
        with col_a:
            if res_forte["sem_ida"]:
                st.error(
                    f"Inalcançáveis saindo de {origem}: "
                    + ", ".join(res_forte["sem_ida"])
                )
            else:
                st.info(f"Todos os pontos são alcançáveis saindo de {origem}.")
        with col_b:
            if res_forte["sem_volta"]:
                st.error(
                    f"Não conseguem voltar para {origem}: "
                    + ", ".join(res_forte["sem_volta"])
                )
            else:
                st.info(f"Todos os pontos conseguem retornar para {origem}.")

    st.markdown("---")
    st.markdown("### Componentes Conexos (Regiões da Rede — DFS)")
    linhas_comp = [
        {"Ponto": v, "Componente": cid}
        for v, cid in sorted(mapa_comp.items(), key=lambda x: (x[1], x[0]))
    ]
    st.dataframe(pd.DataFrame(linhas_comp))

    st.markdown("---")
    st.markdown("### Componentes Fortemente Conexos — CFC (Kosaraju)")
    st.caption(
        "Cada linha representa um grupo máximo de pontos que se alcançam nos dois sentidos."
    )
    linhas_cfc = [
        {
            "CFC": idx,
            "Qtd. de pontos": len(grupo),
            "Pontos": ", ".join(grupo),
        }
        for idx, grupo in enumerate(cfcs, start=1)
    ]
    st.table(pd.DataFrame(linhas_cfc))
