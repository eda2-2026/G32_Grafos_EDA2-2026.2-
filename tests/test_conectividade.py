import unittest
from pathlib import Path

from src.conectividade import (
    analisar_conexidade_forte,
    componentes_conexos,
    componentes_fortemente_conexos,
    eh_fortemente_conectado,
)
from src.grafo import Grafo, carregar_csv


class TestConectividade(unittest.TestCase):
    def test_grafo_fortemente_conectado(self):
        g = Grafo()
        g.adicionar_aresta("A", "B")
        g.adicionar_aresta("B", "C")
        g.adicionar_aresta("C", "A")

        self.assertTrue(eh_fortemente_conectado(g))
        cfcs = componentes_fortemente_conexos(g)
        self.assertEqual(len(cfcs), 1)
        self.assertEqual(set(cfcs[0]), {"A", "B", "C"})

    def test_grafo_nao_fortemente_conectado_mao_unica(self):
        g = Grafo()
        g.adicionar_aresta("A", "B")
        g.adicionar_aresta("B", "C")
        g.adicionar_aresta("C", "B")

        self.assertFalse(eh_fortemente_conectado(g))
        res = analisar_conexidade_forte(g)
        self.assertFalse(res["fortemente_conectado"])

        cfcs = [set(c) for c in componentes_fortemente_conexos(g)]
        self.assertEqual(len(cfcs), 2)
        self.assertIn({"A"}, cfcs)
        self.assertIn({"B", "C"}, cfcs)

    def test_componentes_conexos_regioes_isoladas(self):
        g = Grafo()
        g.adicionar_aresta("A", "B")
        g.adicionar_aresta("B", "C")
        g.adicionar_aresta("D", "E")

        mapa, grupos = componentes_conexos(g)
        self.assertEqual(len(grupos), 2)
        self.assertEqual(mapa["A"], mapa["C"])
        self.assertNotEqual(mapa["A"], mapa["D"])

    def test_grafo_vazio_e_unitario(self):
        g_vazio = Grafo()
        self.assertTrue(eh_fortemente_conectado(g_vazio))
        self.assertEqual(componentes_fortemente_conexos(g_vazio), [])

        g_um = Grafo()
        g_um.adicionar_vertice("Unico")
        self.assertTrue(eh_fortemente_conectado(g_um))
        self.assertEqual(componentes_fortemente_conexos(g_um), [["Unico"]])

    def test_csv_padrao_rotas(self):
        caminho = Path(__file__).resolve().parent.parent / "dados" / "rotas.csv"
        g = carregar_csv(caminho)

        self.assertFalse(eh_fortemente_conectado(g))

        _mapa, grupos = componentes_conexos(g)
        self.assertEqual(len(grupos), 2)

        cfcs = [set(c) for c in componentes_fortemente_conexos(g)]
        self.assertEqual(len(cfcs), 3)
        self.assertIn({"Aeroporto"}, cfcs)
        self.assertIn({"Vila Alta", "Bairro Novo"}, cfcs)


if __name__ == "__main__":
    unittest.main()
