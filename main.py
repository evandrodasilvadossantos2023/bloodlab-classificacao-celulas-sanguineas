"""Ponto de entrada do BloodLab. Desenvolvido por Evandro Santos.

python main.py                     abre a interface
python main.py --sem-interface     roda o experimento no terminal
python main.py --selftest          verifica o programa com dados aleatórios
"""

import argparse
import sys
import tempfile
from multiprocessing import freeze_support
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))


def autoteste():
    """Percorre o experimento e a interface inteiros, sem rede e sem tocar nos resultados do usuário."""
    from PySide6.QtWidgets import QApplication

    from bloodlab.app import Janela
    from bloodlab.experimento import base_sintetica, executar

    app = QApplication.instance() or QApplication(sys.argv[:1])
    with tempfile.TemporaryDirectory() as pasta:
        resultado = executar(epocas=1, base=base_sintetica(), pasta=Path(pasta))
        janela = Janela()
        janela.mostrar(resultado)
        assert janela.tabela.rowCount() == 3 and janela.graficos.count() == 4
        janela.close()
    app.processEvents()
    print("Autoteste OK")
    return 0


def main():
    argumentos = argparse.ArgumentParser(description="BloodLab - desenvolvido por Evandro Santos")
    argumentos.add_argument("--sem-interface", action="store_true", help="roda o experimento no terminal")
    argumentos.add_argument("--epochs", type=int, default=15, help="máximo de épocas da CNN")
    argumentos.add_argument("--selftest", action="store_true", help="verifica a instalação")
    opcoes = argumentos.parse_args()
    if opcoes.epochs < 1:
        argumentos.error("--epochs deve ser 1 ou mais")
    if opcoes.selftest:
        return autoteste()
    if opcoes.sem_interface:
        from bloodlab.experimento import executar

        executar(opcoes.epochs)
        return 0
    from bloodlab.app import abrir_janela

    return abrir_janela()


if __name__ == "__main__":
    freeze_support()
    sys.exit(main())
