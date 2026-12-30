"""Testes do protocolo. Rodam sem rede: python -m unittest discover -s tests"""

import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from bloodlab.experimento import CLASSES, CNN, _metricas, base_sintetica, executar


class TestProtocolo(unittest.TestCase):
    def test_cnn_devolve_uma_saida_por_classe(self):
        self.assertEqual(tuple(CNN()(torch.zeros(2, 3, 28, 28)).shape), (2, len(CLASSES)))

    def test_especificidade_um_contra_restante(self):
        geral, por_classe, _ = _metricas([0, 0, 1, 1], [0, 1, 1, 1])
        self.assertAlmostEqual(por_classe[0]["especificidade"], 1.0)
        self.assertAlmostEqual(por_classe[1]["especificidade"], 0.5)
        self.assertAlmostEqual(geral["acuracia"], 0.75)

    def test_experimento_completo_grava_as_saidas(self):
        with tempfile.TemporaryDirectory() as pasta:
            saida, dados = executar(epocas=1, base=base_sintetica(), pasta=Path(pasta), log=lambda _: None)
            self.assertEqual([r["modelo"] for r in dados["resultados"]], ["Random Forest", "SVM", "CNN"])
            for nome in [
                "resultados.json",
                "comparacao.csv",
                "predicoes.csv",
                "relatorio.txt",
                "comparacao.png",
                "CNN.pt",
                "SVM.joblib",
                "Random_Forest.joblib",
            ]:
                self.assertTrue((saida / nome).is_file(), nome)
            self.assertEqual(np.array(dados["detalhes"]["CNN"]["matriz"]).sum(), 40)


if __name__ == "__main__":
    unittest.main()
