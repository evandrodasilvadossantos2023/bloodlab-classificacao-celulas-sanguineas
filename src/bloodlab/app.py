"""Interface gráfica do BloodLab (PySide6).

Desenvolvido por Evandro Santos. Todos os direitos reservados.
"""

import json
import sys
import traceback

from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from matplotlib.image import imread
from PySide6.QtCore import QThread, QUrl, Signal
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from . import __author__, __version__
from .experimento import executar, pasta_de_trabalho

COLUNAS = {
    "modelo": "Modelo",
    "acuracia": "Acurácia",
    "precisao_macro": "Precisão (macro)",
    "sensibilidade_macro": "Sensibilidade (macro)",
    "f1_macro": "F1 (macro)",
    "especificidade_macro": "Especificidade (macro)",
    "treino_s": "Treino (s)",
    "inferencia_ms_imagem": "Inferência (ms/imagem)",
    "f1_validacao": "F1 na validação",
}


def relatorio_por_classe(detalhes):
    linhas = ["MÉTRICAS POR CLASSE"]
    for modelo, dados in detalhes.items():
        linhas += [
            "",
            modelo,
            f"{'Classe':<22}{'Precisão':>10}{'Sensib.':>10}{'F1':>10}{'Especif.':>10}{'Suporte':>10}",
        ]
        linhas += [
            f"{c['classe']:<22}{c['precisao']:>10.4f}{c['sensibilidade']:>10.4f}{c['f1']:>10.4f}"
            f"{c['especificidade']:>10.4f}{c['suporte']:>10}"
            for c in dados["classes"]
        ]
    return "\n".join(linhas)


class Trabalhador(QThread):
    """Executa o experimento fora da thread da interface."""

    mensagem = Signal(str)
    concluido = Signal(object)
    falhou = Signal(str)

    def __init__(self, epocas):
        super().__init__()
        self.epocas = epocas

    def run(self):
        try:
            self.concluido.emit(executar(self.epocas, log=self.mensagem.emit))
        except Exception:
            self.falhou.emit(traceback.format_exc())


class Janela(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"BloodLab {__version__} • {__author__}")
        self.resize(1200, 800)
        self.saida = None
        self.trabalhador = None

        raiz = QWidget()
        self.setCentralWidget(raiz)
        layout = QVBoxLayout(raiz)
        titulo = QLabel("BloodLab  |  Classificação de células sanguíneas")
        titulo.setStyleSheet("font-size:25px;font-weight:700;color:#0891b2")
        layout.addWidget(titulo)
        layout.addWidget(
            QLabel(
                f"Desenvolvido por {__author__} • UNIBF • Biomedicina • "
                "Random Forest × SVM × CNN • BloodMNIST 28×28 RGB"
            )
        )

        barra = QHBoxLayout()
        self.iniciar = QPushButton("Executar experimento completo")
        self.iniciar.clicked.connect(self.executar)
        barra.addWidget(self.iniciar)
        barra.addWidget(QLabel("Máximo de épocas da CNN:"))
        self.epocas = QSpinBox()
        self.epocas.setRange(1, 100)
        self.epocas.setValue(15)
        barra.addWidget(self.epocas)
        self.abrir = QPushButton("Abrir pasta dos resultados")
        self.abrir.setEnabled(False)
        self.abrir.clicked.connect(lambda: QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.saida))))
        barra.addWidget(self.abrir)
        barra.addStretch()
        layout.addLayout(barra)

        self.status = QLabel("Pronto. O experimento pode levar vários minutos, principalmente o SVM.")
        layout.addWidget(self.status)
        self.abas = QTabWidget()
        layout.addWidget(self.abas)
        self.tabela = QTableWidget()
        self.graficos = QTabWidget()
        self.relatorio = QPlainTextEdit(readOnly=True)
        self.relatorio.setStyleSheet("font-family:Consolas,Menlo,monospace")
        self.registro = QPlainTextEdit(readOnly=True)
        for widget, nome in [
            (self.tabela, "Comparação"),
            (self.graficos, "Gráficos e matrizes"),
            (self.relatorio, "Relatório"),
            (self.registro, "Execução"),
        ]:
            self.abas.addTab(widget, nome)
        layout.addWidget(
            QLabel(
                "Pesquisa acadêmica com células normais. Os resultados não representam validação diagnóstica clínica."
            )
        )
        self.setStyleSheet("QWidget{font-size:13px;} QPushButton{padding:10px;}")
        self._carregar_ultimo_resultado()

    def _carregar_ultimo_resultado(self):
        anteriores = sorted((pasta_de_trabalho() / "resultados").glob("*/resultados.json"))
        if not anteriores:
            return
        try:
            self.mostrar((anteriores[-1].parent, json.loads(anteriores[-1].read_text(encoding="utf-8"))))
        except (OSError, ValueError, KeyError) as erro:
            self.registro.appendPlainText(f"Não foi possível abrir o resultado anterior: {erro}")

    def _ocupado(self, ocupado):
        self.iniciar.setEnabled(not ocupado)
        self.epocas.setEnabled(not ocupado)

    def executar(self):
        self._ocupado(True)
        self.status.setText("Executando • acompanhe a aba Execução")
        self.abas.setCurrentWidget(self.registro)
        self.trabalhador = Trabalhador(self.epocas.value())
        self.trabalhador.mensagem.connect(self.registro.appendPlainText)
        self.trabalhador.concluido.connect(self.mostrar)
        self.trabalhador.falhou.connect(self.erro)
        self.trabalhador.start()

    def erro(self, detalhes):
        self.registro.appendPlainText(detalhes)
        self._ocupado(False)
        self.status.setText("Execução interrompida. Consulte os detalhes na aba Execução.")
        QMessageBox.warning(self, "Falha no experimento", detalhes[-1500:])

    def mostrar(self, resultado):
        self.saida, dados = resultado
        linhas = dados["resultados"]
        chaves = list(linhas[0])
        self.tabela.setColumnCount(len(chaves))
        self.tabela.setRowCount(len(linhas))
        self.tabela.setHorizontalHeaderLabels([COLUNAS.get(c, c) for c in chaves])
        for i, linha in enumerate(linhas):
            for j, chave in enumerate(chaves):
                valor = linha[chave]
                texto = f"{valor:.4f}" if isinstance(valor, float) else str(valor)
                self.tabela.setItem(i, j, QTableWidgetItem(texto))
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.ResizeToContents)

        self.graficos.clear()
        for caminho in [self.saida / "comparacao.png"] + sorted(self.saida.glob("*_matriz.png")):
            figura = Figure()
            eixo = figura.subplots()
            eixo.imshow(imread(caminho))
            eixo.axis("off")
            figura.tight_layout()
            self.graficos.addTab(FigureCanvasQTAgg(figura), caminho.stem)
        texto = (self.saida / "relatorio.txt").read_text(encoding="utf-8")
        self.relatorio.setPlainText(texto + "\n\n" + relatorio_por_classe(dados["detalhes"]))
        self._ocupado(False)
        self.abrir.setEnabled(True)
        self.status.setText(f"Resultados carregados de {self.saida}")
        self.abas.setCurrentWidget(self.tabela)

    def closeEvent(self, evento):
        if self.trabalhador and self.trabalhador.isRunning():
            QMessageBox.information(self, "Experimento em execução", "Aguarde a conclusão para fechar o programa.")
            evento.ignore()
        else:
            evento.accept()


def abrir_janela():
    app = QApplication(sys.argv)
    janela = Janela()
    janela.show()
    return app.exec()
