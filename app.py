from pathlib import Path

import streamlit as st

from src import aba_comparacao, aba_conectividade, aba_dfs, cadastro, rota
from src.grafo import carregar_csv

CAMINHO_CSV = Path(__file__).parent / "dados" / "rotas.csv"

st.set_page_config(page_title="Rota em Ordem", layout="wide")
st.title("Rota em Ordem")

if "grafo" not in st.session_state:
    st.session_state.grafo = carregar_csv(CAMINHO_CSV)
grafo = st.session_state.grafo

cadastro.barra_lateral(grafo, CAMINHO_CSV)

titulos = ["Menor rota (BFS)", "Alternativas (DFS)", "Conectividade", "Comparação"]

if hasattr(st, "tabs"):
    aba_bfs, tab_dfs, tab_conect, tab_comp = st.tabs(titulos)
    with aba_bfs:
        rota.mostrar(grafo)
        rota.mostrar_conexoes(grafo)
    with tab_dfs:
        aba_dfs.mostrar(grafo)
    with tab_conect:
        aba_conectividade.mostrar(grafo)
    with tab_comp:
        aba_comparacao.mostrar(grafo)
else:
    aba_escolhida = st.radio("Navegação", titulos)
    if aba_escolhida == titulos[0]:
        rota.mostrar(grafo)
        rota.mostrar_conexoes(grafo)
    elif aba_escolhida == titulos[1]:
        aba_dfs.mostrar(grafo)
    elif aba_escolhida == titulos[2]:
        aba_conectividade.mostrar(grafo)
    else:
        aba_comparacao.mostrar(grafo)
