"""Protocolo experimental do BloodLab sobre a base pública BloodMNIST.

Treina Random Forest, SVM e uma CNN, escolhe cada modelo apenas pela partição de
validação e avalia uma única vez na partição de teste oficial.

Desenvolvido por Evandro Santos. Todos os direitos reservados.
"""

import copy
import csv
import hashlib
import json
import os
import platform
import random
import sys
import time
import urllib.request
from pathlib import Path

import certifi
import joblib
import matplotlib
import numpy as np
import sklearn
import torch
from matplotlib.figure import Figure
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_recall_fscore_support
from sklearn.svm import SVC
from torch import nn

from . import __author__, __version__

matplotlib.use("Agg")

CLASSES = [
    "Basófilo",
    "Eosinófilo",
    "Eritroblasto",
    "Granulócito imaturo",
    "Linfócito",
    "Monócito",
    "Neutrófilo",
    "Plaqueta",
]
MODELOS = ["Random Forest", "SVM", "CNN"]
PARTICOES = ["train", "val", "test"]
URL = "https://zenodo.org/records/10519652/files/bloodmnist.npz?download=1"
MD5 = "7053d0359d879ad8a5505303e11de1dc"


def pasta_de_trabalho():
    """Onde ficam a base e os resultados.

    No programa instalado a pasta de instalação é somente leitura, então usa-se
    ~/BloodLab. Rodando pelo código-fonte, usa-se a raiz do projeto.
    """
    if getattr(sys, "frozen", False):
        return Path.home() / "BloodLab"
    return Path(__file__).resolve().parents[2]


def _md5(caminho):
    resumo = hashlib.md5()
    with caminho.open("rb") as arquivo:
        for bloco in iter(lambda: arquivo.read(1 << 20), b""):
            resumo.update(bloco)
    return resumo.hexdigest()


def carregar_base(log=print):
    """Carrega o BloodMNIST, baixando-o na primeira vez, e confere o MD5."""
    destino = pasta_de_trabalho() / "dados" / "bloodmnist.npz"
    destino.parent.mkdir(parents=True, exist_ok=True)
    if not destino.exists():
        log("Baixando o BloodMNIST oficial (35 MB)...")
        # O Python empacotado nem sempre encontra os certificados do sistema.
        os.environ.setdefault("SSL_CERT_FILE", certifi.where())
        parcial = destino.with_suffix(".part")
        urllib.request.urlretrieve(URL, parcial)
        if _md5(parcial) != MD5:
            raise ValueError("Download com checksum inválido. Tente novamente.")
        parcial.replace(destino)
    if _md5(destino) != MD5:
        raise ValueError(f"Base inválida. Apague o arquivo {destino} e execute de novo.")
    with np.load(destino) as base:
        return {chave: base[chave] for chave in base.files}


class CNN(nn.Module):
    """Duas convoluções (16 e 32 filtros) e uma camada densa, para imagens 28×28 RGB."""

    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Conv2d(3, 16, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Conv2d(16, 32, 3, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(2),
            nn.Flatten(),
            nn.Linear(32 * 7 * 7, 64),
            nn.ReLU(),
            nn.Dropout(0.25),
            nn.Linear(64, len(CLASSES)),
        )

    def forward(self, x):
        return self.net(x)


def _logits(modelo, imagens):
    with torch.no_grad():
        return torch.cat([modelo(lote) for lote in imagens.split(256)])


def _treinar_classico(nome, x, y, semente, log):
    """Treina as configurações candidatas e devolve a de maior F1 macro na validação."""
    if nome == "Random Forest":
        configs = [{"n_estimators": 150, "max_depth": None}, {"n_estimators": 150, "max_depth": 25}]
    else:
        configs = [{"C": 1.0, "kernel": "rbf", "gamma": "scale"}, {"C": 10.0, "kernel": "rbf", "gamma": "scale"}]
    plano = {p: x[p].reshape(len(y[p]), -1) for p in PARTICOES}
    tentativas, melhor = [], -1
    for config in configs:
        if nome == "Random Forest":
            modelo = RandomForestClassifier(**config, random_state=semente, n_jobs=-1)
        else:
            modelo = SVC(**config, cache_size=512, decision_function_shape="ovo")
        modelo.fit(plano["train"], y["train"])
        nota = f1_score(y["val"], modelo.predict(plano["val"]), average="macro", zero_division=0)
        tentativas.append({"config": config, "f1_val": nota})
        log(f"  Validação F1 macro: {nota:.4f}")
        if nota > melhor:
            melhor, escolhido, escolha = nota, modelo, config
    return escolhido, escolha, tentativas, melhor, plano["test"]


def _treinar_cnn(x, y, epocas, semente, log):
    """Treina a CNN com parada antecipada pela perda de validação (paciência 4)."""
    modelo = CNN()
    otimizador = torch.optim.Adam(modelo.parameters(), lr=0.001)
    criterio = nn.CrossEntropyLoss()
    treino = torch.utils.data.TensorDataset(x["train"], torch.from_numpy(y["train"]).long())
    lotes = torch.utils.data.DataLoader(
        treino, batch_size=128, shuffle=True, generator=torch.Generator().manual_seed(semente)
    )
    alvo_val = torch.from_numpy(y["val"]).long()
    historico, menor_perda, melhor_estado, melhor_epoca, paciencia = [], float("inf"), None, 0, 0
    for epoca in range(1, epocas + 1):
        modelo.train()
        total = 0
        for imagens, rotulos in lotes:
            otimizador.zero_grad()
            perda = criterio(modelo(imagens), rotulos)
            perda.backward()
            otimizador.step()
            total += perda.item() * len(rotulos)
        modelo.eval()
        perda_val = criterio(_logits(modelo, x["val"]), alvo_val).item()
        historico.append({"epoch": epoca, "train_loss": total / len(y["train"]), "val_loss": perda_val})
        log(f"Época {epoca}/{epocas} • perda de validação {perda_val:.4f}")
        if perda_val < menor_perda:
            menor_perda, melhor_epoca, paciencia = perda_val, epoca, 0
            melhor_estado = copy.deepcopy(modelo.state_dict())
        else:
            paciencia += 1
        if paciencia >= 4:
            break
    modelo.load_state_dict(melhor_estado)
    modelo.eval()
    predicao_val = _logits(modelo, x["val"]).argmax(1).numpy()
    f1_val = f1_score(y["val"], predicao_val, average="macro", zero_division=0)
    config = {
        "lr": 0.001,
        "batch_size": 128,
        "max_epochs": epocas,
        "best_epoch": melhor_epoca,
        "early_stopping": "val_loss; patience=4",
        "augmentation": False,
    }
    return modelo, config, f1_val, historico


def _metricas(y_real, y_previsto):
    """Métricas macro, por classe e a matriz de confusão. Divisão indefinida vale zero."""
    indices = range(len(CLASSES))
    matriz = confusion_matrix(y_real, y_previsto, labels=indices)
    precisao, sensibilidade, f1, suporte = precision_recall_fscore_support(
        y_real, y_previsto, labels=indices, zero_division=0
    )
    vn = matriz.sum() - matriz.sum(0) - matriz.sum(1) + matriz.diagonal()
    fp = matriz.sum(0) - matriz.diagonal()
    especificidade = vn / (vn + fp)
    geral = {
        "acuracia": accuracy_score(y_real, y_previsto),
        "precisao_macro": float(precisao.mean()),
        "sensibilidade_macro": float(sensibilidade.mean()),
        "f1_macro": float(f1.mean()),
        "especificidade_macro": float(especificidade.mean()),
    }
    por_classe = [
        {
            "classe": nome,
            "precisao": float(precisao[i]),
            "sensibilidade": float(sensibilidade[i]),
            "f1": float(f1[i]),
            "especificidade": float(especificidade[i]),
            "suporte": int(suporte[i]),
        }
        for i, nome in enumerate(CLASSES)
    ]
    return geral, por_classe, matriz


def _figura_matriz(matriz, nome, destino):
    figura = Figure(figsize=(10, 8))
    eixo = figura.subplots()
    eixo.imshow(matriz, cmap="Blues")
    n = range(len(CLASSES))
    eixo.set(
        xticks=n,
        yticks=n,
        xticklabels=CLASSES,
        yticklabels=CLASSES,
        xlabel="Predição",
        ylabel="Classe real",
        title=nome,
    )
    eixo.tick_params(axis="x", rotation=70)
    for i in n:
        for j in n:
            cor = "white" if matriz[i, j] > matriz.max() / 2 else "black"
            eixo.text(j, i, str(matriz[i, j]), ha="center", va="center", color=cor)
    figura.tight_layout()
    figura.savefig(destino, dpi=160)


def _gravar_saidas(pasta, conteudo, y_teste, predicoes):
    linhas = conteudo["resultados"]
    (pasta / "resultados.json").write_text(json.dumps(conteudo, ensure_ascii=False, indent=2), encoding="utf-8")
    with (pasta / "comparacao.csv").open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=linhas[0])
        escritor.writeheader()
        escritor.writerows(linhas)
    with (pasta / "predicoes.csv").open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["indice_teste", "classe_real"] + list(predicoes))
        escritor.writerows(
            [i, int(real)] + [int(predicoes[nome][i]) for nome in predicoes] for i, real in enumerate(y_teste)
        )
    figura = Figure(figsize=(9, 5))
    eixo = figura.subplots()
    eixo.bar([r["modelo"] for r in linhas], [r["f1_macro"] for r in linhas], color=["#06b6d4", "#6366f1", "#10b981"])
    eixo.set(ylim=(0, 1), ylabel="F1 macro no teste", title="Comparação BloodMNIST")
    figura.tight_layout()
    figura.savefig(pasta / "comparacao.png", dpi=160)
    texto = (
        "RESULTADOS EXPERIMENTAIS — BloodMNIST\n"
        f"BloodLab {__version__}, desenvolvido por {__author__}\n\n"
        + "\n".join(
            f"{r['modelo']}: acurácia {r['acuracia']:.2%}; F1 macro {r['f1_macro']:.4f}; "
            f"treinamento e seleção {r['treino_s']:.1f} s."
            for r in linhas
        )
        + "\n\nSeleção tradicional por F1 macro na validação; CNN por menor perda de validação. "
        "Teste oficial usado somente após seleção. Tempos incluem seleção e gravação dos modelos. "
        "Uma semente; sem validação externa ou inferência de superioridade estatística. "
        "Imagens normais em baixa resolução; não constitui diagnóstico clínico.\n"
        "Fontes: https://medmnist.com/v2 ; https://doi.org/10.1038/s41597-022-01721-8 ; "
        "https://doi.org/10.1016/j.dib.2020.105474\n"
    )
    (pasta / "relatorio.txt").write_text(texto, encoding="utf-8")


def executar(epocas=15, semente=42, log=print, base=None, pasta=None):
    """Roda o experimento completo e devolve (pasta_de_saida, resultados).

    `base` e `pasta` servem ao autoteste; no uso normal ficam vazios.
    """
    random.seed(semente)
    np.random.seed(semente)
    torch.manual_seed(semente)
    torch.set_num_threads(max(1, min(4, torch.get_num_threads())))
    torch.use_deterministic_algorithms(True)

    base = base or carregar_base(log)
    pasta = pasta or pasta_de_trabalho() / "resultados" / time.strftime("%Y%m%d_%H%M%S")
    pasta.mkdir(parents=True, exist_ok=True)
    x = {p: base[p + "_images"].astype("float32") / 255 for p in PARTICOES}
    y = {p: base[p + "_labels"].ravel() for p in PARTICOES}
    tensores = {p: torch.from_numpy(x[p].transpose(0, 3, 1, 2).copy()) for p in PARTICOES}

    linhas, detalhes, predicoes, historico = [], {}, {}, []
    for nome in MODELOS:
        log(f"Treinando {nome}...")
        inicio = time.perf_counter()
        if nome == "CNN":
            modelo, config, f1_val, historico = _treinar_cnn(tensores, y, epocas, semente, log)
            torch.save(modelo.state_dict(), pasta / "CNN.pt")
            tentativas = []
            complexidade = {"parameters": sum(p.numel() for p in modelo.parameters())}
        else:
            modelo, config, tentativas, f1_val, teste_plano = _treinar_classico(nome, x, y, semente, log)
            joblib.dump(modelo, pasta / (nome.replace(" ", "_") + ".joblib"))
            complexidade = (
                {"trees": len(modelo.estimators_)}
                if nome == "Random Forest"
                else {"support_vectors": int(modelo.n_support_.sum())}
            )
        treino = time.perf_counter() - inicio

        inicio = time.perf_counter()
        if nome == "CNN":
            previsto = _logits(modelo, tensores["test"]).argmax(1).numpy()
        else:
            previsto = modelo.predict(teste_plano)
        inferencia = time.perf_counter() - inicio

        geral, por_classe, matriz = _metricas(y["test"], previsto)
        linhas.append(
            {
                "modelo": nome,
                **geral,
                "treino_s": treino,
                "inferencia_ms_imagem": inferencia / len(previsto) * 1000,
                "f1_validacao": float(f1_val),
            }
        )
        detalhes[nome] = {
            "config": config,
            "candidatos": tentativas,
            "complexidade": complexidade,
            "matriz": matriz.tolist(),
            "classes": por_classe,
        }
        predicoes[nome] = previsto
        _figura_matriz(matriz, nome, pasta / (nome.replace(" ", "_") + "_matriz.png"))
        log(f"{nome}: acurácia {geral['acuracia']:.2%}; F1 macro {geral['f1_macro']:.4f}")

    conteudo = {
        "software": {"nome": "BloodLab", "versao": __version__, "autor": __author__},
        "resultados": linhas,
        "detalhes": detalhes,
        "historico_cnn": historico,
        "ambiente": {
            "python": sys.version,
            "sistema": platform.platform(),
            "processador": platform.processor(),
            "numpy": np.__version__,
            "torch": torch.__version__,
            "sklearn": sklearn.__version__,
            "matplotlib": matplotlib.__version__,
            "semente": semente,
            "dispositivo": "CPU",
        },
        "dados": {
            "url": URL,
            "md5": MD5,
            "licenca": "CC BY 4.0",
            "particoes": {p: len(y[p]) for p in PARTICOES},
            "resolucao": "28x28 RGB",
            "obtencao": time.strftime("%Y-%m-%d"),
        },
    }
    _gravar_saidas(pasta, conteudo, y["test"], predicoes)
    log(f"Concluído: {pasta}")
    return pasta, conteudo


def base_sintetica():
    """Base minúscula e aleatória, só para verificar que o programa funciona."""
    sorteio = np.random.default_rng(0)
    base = {}
    for particao, n in zip(PARTICOES, [160, 40, 40]):
        base[particao + "_images"] = sorteio.integers(0, 256, (n, 28, 28, 3), dtype=np.uint8)
        base[particao + "_labels"] = (np.arange(n) % len(CLASSES)).reshape(-1, 1)
    return base
