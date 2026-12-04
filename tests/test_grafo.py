import os
import tempfile
import unittest

from src.grafo import Grafo, carregar_csv, salvar_aresta_csv

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_REAL = os.path.join(RAIZ, "dados", "rotas.csv")


class TestGrafo(unittest.TestCase):
    def setUp(self):
        self.g = Grafo()
        self.g.adicionar_aresta("A", "B", 5, "Linha 1")
        self.g.adicionar_aresta("B", "C", 3, "Linha 2")

    def test_adicionar_aresta_cria_vertices(self):
        self.assertEqual(sorted(self.g.vertices()), ["A", "B", "C"])
        self.assertEqual(self.g.num_arestas(), 2)

    def test_aresta_e_direcionada(self):
        self.assertEqual(self.g.vizinhos("A"), [("B", 5.0, "Linha 1")])
        self.assertEqual(self.g.vizinhos("C"), [])

    def test_peso_negativo_levanta_erro(self):
        with self.assertRaises(ValueError):
            self.g.adicionar_aresta("A", "C", -1)

    def test_nome_vazio_levanta_erro(self):
        with self.assertRaises(ValueError):
            self.g.adicionar_aresta("", "C", 1)
        with self.assertRaises(ValueError):
            self.g.adicionar_vertice("   ")

    def test_conexao_duplicada_e_ignorada(self):
        self.assertFalse(self.g.adicionar_aresta("A", "B", 9, "Linha 1"))
        self.assertEqual(self.g.num_arestas(), 2)

    def test_mesma_origem_destino_via_diferente_e_aceita(self):
        self.assertTrue(self.g.adicionar_aresta("A", "B", 2, "Linha 9"))
        self.assertEqual(self.g.num_arestas(), 3)

    def test_vizinhos_de_vertice_inexistente(self):
        with self.assertRaises(KeyError):
            self.g.vizinhos("Z")

    def test_reverso_inverte_as_arestas(self):
        r = self.g.reverso()
        self.assertEqual(r.vizinhos("B"), [("A", 5.0, "Linha 1")])
        self.assertEqual(r.vizinhos("A"), [])
        self.assertEqual(sorted(r.vertices()), ["A", "B", "C"])
        self.assertEqual(r.num_arestas(), self.g.num_arestas())

    def test_trechos_do_caminho_usa_menor_peso_entre_paralelas(self):
        self.g.adicionar_aresta("A", "B", 2, "Linha 9")
        trechos = self.g.trechos_do_caminho(["A", "B", "C"])
        self.assertEqual(trechos[0], ("A", "B", "Linha 9", 2.0))
        self.assertEqual(trechos[1], ("B", "C", "Linha 2", 3.0))


class TestCsv(unittest.TestCase):
    def test_carregar_csv_temporario(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "r.csv")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("origem,destino,peso,via\nA,B,4,L1\nB,C,,L2\n")
            g = carregar_csv(caminho)
            self.assertEqual(g.num_vertices(), 3)
            self.assertEqual(g.vizinhos("B"), [("C", 0.0, "L2")])

    def test_csv_sem_colunas_obrigatorias(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "r.csv")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("a,b\n1,2\n")
            with self.assertRaises(ValueError):
                carregar_csv(caminho)

    def test_salvar_aresta_csv_e_recarregar(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "r.csv")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("origem,destino,peso,via\nA,B,4,L1\n") 
            salvar_aresta_csv(caminho, "B", "C", 7, "L2")
            g = carregar_csv(caminho)
            self.assertEqual(g.num_arestas(), 2)
            self.assertEqual(g.vizinhos("B"), [("C", 7.0, "L2")])

    def test_csv_real_do_projeto_carrega(self):
        g = carregar_csv(CSV_REAL)
        self.assertGreater(g.num_vertices(), 1)
        self.assertGreater(g.num_arestas(), 1)


if __name__ == "__main__":
    unittest.main()