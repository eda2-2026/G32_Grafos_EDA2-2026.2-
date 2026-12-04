import unittest

from src.bfs import bfs_caminho, bfs_distancias
from src.grafo import Grafo


class TestBFS(unittest.TestCase):
    def setUp(self):
        self.g = Grafo()
        for o, d in [("A", "B"), ("B", "C"), ("C", "D"), ("A", "D"), ("D", "E")]:
            self.g.adicionar_aresta(o, d)
        self.g.adicionar_vertice("X")

    def test_prefere_o_atalho(self):
        paradas, caminho, _, _ = bfs_caminho(self.g, "A", "D")
        self.assertEqual(paradas, 1)
        self.assertEqual(caminho, ["A", "D"])

    def test_caminho_com_dois_trechos(self):
        paradas, caminho, _, _ = bfs_caminho(self.g, "A", "E")
        self.assertEqual(paradas, 2)
        self.assertEqual(caminho, ["A", "D", "E"])

    def test_origem_igual_destino(self):
        paradas, caminho, visitados, _ = bfs_caminho(self.g, "A", "A")
        self.assertEqual(paradas, 0)
        self.assertEqual(caminho, ["A"])
        self.assertEqual(visitados, ["A"])

    def test_sentido_contrario_nao_alcanca(self):
        paradas, caminho, _, _ = bfs_caminho(self.g, "E", "A")
        self.assertIsNone(paradas)
        self.assertEqual(caminho, [])

    def test_ponto_isolado_nao_alcancavel(self):
        paradas, caminho, _, _ = bfs_caminho(self.g, "A", "X")
        self.assertIsNone(paradas)
        self.assertEqual(caminho, [])

    def test_vertice_inexistente(self):
        with self.assertRaises(KeyError):
            bfs_caminho(self.g, "Z", "A")
        with self.assertRaises(KeyError):
            bfs_caminho(self.g, "A", "Z")

    def test_vetor_de_distancias(self):
        dist, anterior, ordem, _ = bfs_distancias(self.g, "A")
        self.assertEqual(
            dist, {"A": 0, "B": 1, "C": 2, "D": 1, "E": 2, "X": None}
        )
        self.assertIsNone(anterior["A"])
        self.assertEqual(ordem[0], "A")
        self.assertNotIn("X", ordem)

    def test_operacoes_seguem_a_convencao(self):
        _, _, ordem, operacoes = bfs_distancias(self.g, "A")
        self.assertEqual(ordem, ["A", "B", "D", "C", "E"])
        self.assertEqual(operacoes, 5 + self.g.num_arestas())

    def test_parada_antecipada_visita_menos(self):
        _, _, visitados, ops_parcial = bfs_caminho(self.g, "A", "B")
        _, _, _, ops_total = bfs_distancias(self.g, "A")
        self.assertLess(ops_parcial, ops_total)
        self.assertEqual(visitados, ["A", "B"])


if __name__ == "__main__":
    unittest.main()