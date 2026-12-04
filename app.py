from pathlib import Path

import streamlit as st

from src import cadastro, rota
from src.grafo import carregar_csv

CAMINHO_CSV = Path(__file__).parent / "dados" / "rotas.csv"

st.set_page_config(page_title="Rota em Ordem", layout="wide")
st.title("Rota em Ordem")

if "grafo" not in st.session_state:
    st.session_state.grafo = carregar_csv(CAMINHO_CSV)
grafo = st.session_state.grafo

cadastro.barra_lateral(grafo, CAMINHO_CSV)

aba_bfs, aba_dfs, aba_conect, aba_comp = st.tabs(
    ["Menor rota (BFS)", "Alternativas (DFS)", "Conectividade", "Comparação"]
)

with aba_bfs:
    rota.mostrar(grafo)
    rota.mostrar_conexoes(grafo)
with aba_dfs:
    st.info("Em desenvolvimento.")
with aba_conect:
    st.info("Em desenvolvimento.")
with aba_comp:
    st.info("Em desenvolvimento.")