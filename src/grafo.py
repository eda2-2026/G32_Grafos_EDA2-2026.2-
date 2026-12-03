import csv
import os
import pandas as pd


class Grafo:
    def __init__(self):
        # vértice -> lista de (destino, peso, via)
        self.adj = {}

    def adicionar_vertice(self, v):
        v = self._limpar(v)
        if v not in self.adj:
            self.adj[v] = []

    def adicionar_aresta(self, origem, destino, peso=0, via=""):
        origem = self._limpar(origem)
        destino = self._limpar(destino)
        via = (via or "").strip()
        if peso is None or pd.isna(peso):
            peso = 0
        if peso < 0:
            raise ValueError("O peso não pode ser negativo.")

        self.adicionar_vertice(origem)
        self.adicionar_vertice(destino)

        for d, _p, v in self.adj[origem]:
            if d == destino and v == via:
                return False
        self.adj[origem].append((destino, float(peso), via))
        return True

    def vizinhos(self, v):
        if v not in self.adj:
            raise KeyError(f"Vértice '{v}' não existe.")
        return self.adj[v]

    def vertices(self):
        return list(self.adj.keys())

    def tem_vertice(self, v):
        return v in self.adj

    def num_vertices(self):
        return len(self.adj)

    def num_arestas(self):
        return sum(len(lista) for lista in self.adj.values())

    def arestas(self):
        return [
            (o, d, p, v)
            for o, lista in self.adj.items()
            for d, p, v in lista
        ]

    def reverso(self):
        g = Grafo()
        for v in self.adj:
            g.adicionar_vertice(v)
        for o, d, p, v in self.arestas():
            g.adicionar_aresta(d, o, p, v)
        return g

    def trechos_do_caminho(self, caminho):

        trechos = []
        for a, b in zip(caminho, caminho[1:]):
            candidatas = [(p, v) for d, p, v in self.adj[a] if d == b]
            peso, via = min(candidatas)
            trechos.append((a, b, via, peso))
        return trechos

    @staticmethod
    def _limpar(v):
        if v is None or not str(v).strip():
            raise ValueError("O nome do ponto não pode ser vazio.")
        return str(v).strip()

    def __contains__(self, v):
        return v in self.adj

    def __repr__(self):
        return f"Grafo(vertices={self.num_vertices()}, arestas={self.num_arestas()})"


def carregar_csv(caminho):
    df = pd.read_csv(caminho, dtype=str).fillna("")
    faltando = {"origem", "destino"} - set(df.columns)
    if faltando:
        raise ValueError(f"Colunas obrigatórias ausentes no CSV: {sorted(faltando)}")

    g = Grafo()
    for _, linha in df.iterrows():
        peso_txt = linha["peso"] if "peso" in df.columns else ""
        via = linha["via"] if "via" in df.columns else ""
        peso = float(peso_txt) if str(peso_txt).strip() else 0
        g.adicionar_aresta(linha["origem"], linha["destino"], peso, via)
    return g


def salvar_aresta_csv(caminho, origem, destino, peso=0, via=""):
    precisa_quebra = False
    if os.path.exists(caminho) and os.path.getsize(caminho) > 0:
        with open(caminho, "rb") as f:
            f.seek(-1, os.SEEK_END)
            precisa_quebra = f.read(1) not in (b"\n", b"\r")
    with open(caminho, "a", newline="", encoding="utf-8") as f:
        if precisa_quebra:
            f.write("\n")
        csv.writer(f).writerow([origem.strip(), destino.strip(), peso, (via or "").strip()])