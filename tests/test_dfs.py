import unittest

from src.dfs import dfs_caminho, dfs_pre_post, numerar_componentes_dfs
from src.grafo import Grafo


class TestDFS(unittest.TestCase):
    def setUp(self):
        self.g = Grafo()
        self.g.adicionar_aresta("A", "B", 1, "L1")
        self.g.adicionar_aresta("B", "C", 1, "L1")
        self.g.adicionar_aresta("C", "D", 1, "L1")
        self.g.adicionar_aresta("A", "D", 1, "L2")
        self.g.adicionar_aresta("X", "Y", 1, "L9")

    def test_caminho_valido_e_numero_paradas(self):
        paradas, caminho, ordem, ops = dfs_caminho(self.g, "A", "D")
        self.assertEqual(caminho[0], "A")
        self.assertEqual(caminho[-1], "D")
        self.assertEqual(paradas, len(caminho) - 1)
        self.assertGreater(ops, 0)
        self.assertIn("D", ordem)

        for u, v in zip(caminho, caminho[1:]):
            vizinhos_u = [d for d, _, _ in self.g.vizinhos(u)]
            self.assertIn(v, vizinhos_u)

    def test_origem_igual_destino(self):
        paradas, caminho, ordem, ops = dfs_caminho(self.g, "A", "A")
        self.assertEqual(paradas, 0)
        self.assertEqual(caminho, ["A"])
        self.assertEqual(ordem, ["A"])
        self.assertGreaterEqual(ops, 1)

    def test_destino_inalcancavel(self):
        paradas, caminho, ordem, _ops = dfs_caminho(self.g, "A", "Y")
        self.assertIsNone(paradas)
        self.assertEqual(caminho, [])
        self.assertNotIn("Y", ordem)

    def test_vertice_inexistente_gera_erro(self):
        with self.assertRaises(KeyError):
            dfs_caminho(self.g, "Inexistente", "A")
        with self.assertRaises(KeyError):
            dfs_caminho(self.g, "A", "Inexistente")

    def test_dfs_iterativa_nao_estoura_recursao(self):
        g_longo = Grafo()
        for i in range(1500):
            g_longo.adicionar_aresta(f"P{i}", f"P{i + 1}", 1, "L")

        paradas, caminho, _ordem, _ops = dfs_caminho(g_longo, "P0", "P1500")
        self.assertEqual(paradas, 1500)
        self.assertEqual(len(caminho), 1501)

    def test_numerar_componentes_dfs(self):
        comp = numerar_componentes_dfs(self.g)
        self.assertEqual(comp["A"], comp["B"])
        self.assertEqual(comp["B"], comp["D"])
        self.assertEqual(comp["X"], comp["Y"])
        self.assertNotEqual(comp["A"], comp["X"])

    def test_pre_post_consistentes(self):
        pre, post, arvores = dfs_pre_post(self.g)
        self.assertEqual(set(pre.keys()), set(self.g.vertices()))
        self.assertEqual(set(post.keys()), set(self.g.vertices()))
        for v in self.g.vertices():
            self.assertLess(pre[v], post[v])
        self.assertGreaterEqual(len(arvores), 2)


if __name__ == "__main__":
    unittest.main()
