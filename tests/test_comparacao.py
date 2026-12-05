import unittest
from pathlib import Path

from src.comparacao import comparar_bfs_dfs, encontrar_rotas_piores_dfs
from src.grafo import Grafo, carregar_csv


class TestComparacao(unittest.TestCase):
    def setUp(self):
        self.g = Grafo()
        self.g.adicionar_aresta("A", "B", 2, "L1")
        self.g.adicionar_aresta("B", "C", 2, "L1")
        self.g.adicionar_aresta("C", "D", 2, "L1")
        self.g.adicionar_aresta("A", "D", 20, "L2")
        self.g.adicionar_vertice("Isolado")

    def test_bfs_nunca_tem_mais_paradas_que_dfs(self):
        res = comparar_bfs_dfs(self.g, "A", "D")
        self.assertTrue(res["alcancavel"])
        self.assertEqual(res["bfs"]["paradas"], 1)
        self.assertEqual(res["dfs"]["paradas"], 3)
        self.assertEqual(res["diferenca_paradas"], 2)
        self.assertLessEqual(res["bfs"]["paradas"], res["dfs"]["paradas"])
        self.assertEqual(len(res["tabela"]), 2)

    def test_par_inalcancavel(self):
        res = comparar_bfs_dfs(self.g, "A", "Isolado")
        self.assertFalse(res["alcancavel"])
        self.assertIsNone(res["bfs"]["paradas"])
        self.assertIsNone(res["dfs"]["paradas"])
        self.assertIsNone(res["diferenca_paradas"])

    def test_diferencas_no_csv_padrao(self):
        caminho = Path(__file__).resolve().parent.parent / "dados" / "rotas.csv"
        g = carregar_csv(caminho)

        for u in g.vertices():
            for v in g.vertices():
                res = comparar_bfs_dfs(g, u, v)
                if res["alcancavel"]:
                    self.assertLessEqual(res["bfs"]["paradas"], res["dfs"]["paradas"])

        piores = encontrar_rotas_piores_dfs(g)
        self.assertGreater(len(piores), 0)


if __name__ == "__main__":
    unittest.main()
