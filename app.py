import inspect
from pathlib import Path

import streamlit as st

if not hasattr(st, "divider"):
    st.divider = lambda: st.markdown("---")
if not hasattr(st.sidebar, "divider"):
    st.sidebar.divider = lambda: st.sidebar.markdown("---")
if not hasattr(st, "rerun") and hasattr(st, "experimental_rerun"):
    st.rerun = st.experimental_rerun


def _patch_compat(alvo, nomes):
    for nome in nomes:
        fn = getattr(alvo, nome, None)
        if not fn or getattr(fn, "_compat_patched", False):
            continue
        params = inspect.signature(fn).parameters
        if any(p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()):
            continue
        permitidos = set(params.keys())

        def _criar_wrapper(orig, allowed):
            def _wrapped(*args, **kwargs):
                filtrados = {k: v for k, v in kwargs.items() if k in allowed}
                return orig(*args, **filtrados)

            _wrapped._compat_patched = True
            return _wrapped

        setattr(alvo, nome, _criar_wrapper(fn, permitidos))


_WIDGETS = ("dataframe", "table", "button", "form_submit_button", "bar_chart", "metric")
_patch_compat(st, _WIDGETS)
_patch_compat(st.sidebar, _WIDGETS)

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
