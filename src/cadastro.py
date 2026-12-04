import streamlit as st

from src.grafo import salvar_aresta_csv


def barra_lateral(grafo, caminho_csv):
    with st.sidebar:
        st.header("Cadastrar conexão")
        origem = st.text_input("Origem", key="cad_origem")
        destino = st.text_input("Destino", key="cad_destino")
        peso = st.number_input(
            "Peso (tempo ou distância, informativo)",
            min_value=0.0, step=1.0, key="cad_peso",
        )
        via = st.text_input("Via (linha ou rua)", key="cad_via")
        mao_dupla = st.checkbox("Via de mão dupla (cria também o sentido contrário)")
        salvar = st.checkbox("Salvar também no arquivo CSV")

        if st.button("Adicionar conexão"):
            try:
                novas = [grafo.adicionar_aresta(origem, destino, peso, via)]
                pares = [(origem, destino)]
                if mao_dupla:
                    novas.append(grafo.adicionar_aresta(destino, origem, peso, via))
                    pares.append((destino, origem))
            except ValueError as erro:
                st.error(str(erro))
                return

            if not any(novas):
                st.warning("Essa conexão já existe.")
                return

            if salvar:
                for (o, d), nova in zip(pares, novas):
                    if nova:
                        salvar_aresta_csv(caminho_csv, o, d, peso, via)
            st.success("Conexão adicionada.")

        st.divider()
        st.caption(
            f"Rede atual: {grafo.num_vertices()} pontos e "
            f"{grafo.num_arestas()} conexões."
        )