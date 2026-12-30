<div align="justify">

# BloodLab

**English** | [Português](README.pt-BR.md)

[![Academic use](https://img.shields.io/badge/use-academic-6e7781)](#limitations)
[![Build](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/release.yml?label=build)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/actions/workflows/release.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25730755-1682D4)](https://doi.org/10.5281/zenodo.25730755)
[![Downloads](https://img.shields.io/github/downloads/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/total?label=downloads&color=2ea44f)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases)
[![Inno Setup](https://img.shields.io/badge/Inno%20Setup-264B99)](https://jrsoftware.org/isinfo.php)
[![Last commit](https://img.shields.io/github/last-commit/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas?label=updated)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/commits/main)
[![License: all rights reserved](https://img.shields.io/badge/license-all%20rights%20reserved-lightgrey)](LICENSE)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?logo=python&logoColor=white)](https://matplotlib.org)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org)
[![PySide6](https://img.shields.io/badge/PySide6-41CD52?logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Python](https://img.shields.io/badge/Python%203.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org)
[![Release](https://img.shields.io/github/v/release/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas?label=release&color=d5333b)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases/latest)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org)
[![Shell](https://img.shields.io/badge/Shell-4EAA25?logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![Tests](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/tests.yml?label=tests)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/actions/workflows/tests.yml)
**Blood cell classification with Random Forest, SVM and a convolutional neural network.**

![BloodLab interface](docs/interface.png)

> **Academic use only.** The program has no clinical validation and must not be used for diagnosis. Its interface is in Portuguese.

## Contents

- [What it does](#what-it-does)
- [Download and installation](#download-and-installation)
- [User guide](#user-guide)
- [The data](#the-data)
- [How the experiment works](#how-the-experiment-works)
- [The three models](#the-three-models)
- [Metrics](#metrics)
- [Reference results](#reference-results)
- [Output files](#output-files)
- [For developers](#for-developers)
- [Limitations](#limitations)
- [How to cite](#how-to-cite)

## What it does

BloodLab answers one question: **with the same images and the same rules, which of three machine learning methods best recognizes the types of peripheral blood cells?**

At the click of a button it:

1. downloads the public BloodMNIST dataset and checks the file integrity;
2. trains a Random Forest, an SVM and a convolutional neural network (CNN) from scratch;
3. picks the best version of each using only the validation images;
4. evaluates each chosen model on test images used neither for training nor for selection;
5. shows and saves the metrics, confusion matrices, predictions and trained models.

No pre-trained models are shipped: every run redoes the whole process, so anyone can check the numbers.

The program does **not** analyze photos or slides supplied by the user. It is a comparative experiment on a fixed dataset.

## Download and installation

Installers are on the [**Releases**](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases/latest) page. Python is not required.

| System | File | How to install |
|---|---|---|
| Windows 10/11 (64-bit) | `BloodLab-Setup-Windows.exe` | Run it and follow the wizard. No administrator rights needed. |
| Linux (Ubuntu 22.04 or newer, x86-64) | `bloodlab_amd64.deb` | `sudo apt install ./bloodlab_amd64.deb` |
| macOS (Apple Silicon) | `BloodLab-macOS-AppleSilicon.dmg` | Open it and drag BloodLab to *Applications*. |

The installers are not digitally signed. On Windows, SmartScreen asks for *More info → Run anyway*. On macOS, open it once with right click → *Open*, or allow it in *Settings → Privacy & Security*. There is no Intel Mac version because PyTorch stopped publishing packages for that platform.

## User guide

1. Open BloodLab.
2. Optionally set **Máximo de épocas da CNN** (maximum CNN epochs, 1 to 100; default 15). An epoch is one full pass over the training images.
3. Click **Executar experimento completo** (run full experiment).
4. The first run downloads the dataset (35 MB) from Zenodo, so it needs internet. Afterwards it works offline.
5. Follow the progress in the *Execução* tab. The SVM is the slowest stage; the total takes a few minutes, depending on the computer.

| Tab | What it shows |
|---|---|
| **Comparação** (comparison) | One row per model, with all metrics, training time and inference time |
| **Gráficos e matrizes** (charts and matrices) | Macro F1 chart and each model's confusion matrix |
| **Relatório** (report) | Text summary and the metrics for each of the eight classes |
| **Execução** (run log) | Training messages, epoch by epoch, and details of any errors |

**Abrir pasta dos resultados** opens the files of the run on screen. When you reopen the program, the last result is loaded automatically. The window does not close while the experiment is running, so training is not lost.

In the installed program, data and results are kept in the `BloodLab/` folder inside your user folder.

## The data

[BloodMNIST](https://medmnist.com/v2) is part of the MedMNIST collection. It contains **28 × 28 pixel** color images of normal peripheral blood cells, in eight classes, derived from the dataset by Acevedo *et al.*

| Split | Images | Purpose |
|---|---|---|
| Training | 11,959 | the model learns from them |
| Validation | 1,712 | choosing settings and deciding when to stop |
| Test | 3,421 | measuring final performance |

These are the official splits; the program does not shuffle or mix them. The file is checked against its MD5 hash before each use: if it is incomplete or altered, the program stops and says so.

Classes: basophil, eosinophil, erythroblast, immature granulocyte, lymphocyte, monocyte, neutrophil and platelet.

## How the experiment works

```mermaid
flowchart TD
    A[BloodMNIST<br>MD5 check] --> B[Pixels divided by 255]
    B --> C[Training<br>11,959 images]
    C --> D[Random Forest<br>2 settings]
    C --> E[SVM<br>2 settings]
    C --> F[CNN<br>epoch by epoch]
    V[Validation<br>1,712 images] -.selects.-> D
    V -.selects.-> E
    V -.decides when to stop.-> F
    D --> T[Test<br>3,421 images, only once]
    E --> T
    F --> T
    T --> R[Metrics, matrices, predictions and models]
```

Keeping validation and test separate is the core of the protocol. If models were chosen by looking at the test set, they would seem better than they really are.

## The three models

Random Forest and SVM receive each image as a list of 2,352 numbers (28 × 28 pixels × 3 colors), so they do not know which pixels are neighbors. The CNN receives the image with its shape and can learn local patterns such as edges, granules and the outline of the nucleus.

### Random Forest

A set of decision trees: each one asks questions about pixel values and the class is decided jointly. Two settings are tried: 150 trees with unlimited depth and 150 trees with maximum depth 25. The one with the highest validation macro F1 wins.

### SVM (support vector machine)

Looks for the boundaries that best separate the classes. The RBF kernel allows curved boundaries, and the eight classes are solved by comparing them in pairs. Two values of `C` are tried (1 and 10), which controls how much training errors are penalized; `gamma` uses the `scale` setting. The one with the highest validation macro F1 wins.

### CNN (convolutional neural network)

| Layer | Output |
|---|---|
| RGB input | 3 × 28 × 28 |
| 3×3 convolution (16 filters) + ReLU + max-pooling | 16 × 14 × 14 |
| 3×3 convolution (32 filters) + ReLU + max-pooling | 32 × 7 × 7 |
| Dense layer + ReLU + dropout 0.25 | 64 |
| Output layer | 8 classes |

It has 106,024 parameters. Training uses the Adam optimizer (learning rate 0.001), batches of 128 images and cross-entropy loss, with no data augmentation. The network is measured on validation after each epoch. If the loss does not improve for 4 epochs in a row, training stops (*early stopping*) and the weights of the best epoch are restored.

## Metrics

| Metric | Question it answers |
|---|---|
| Accuracy | What fraction of all cells was classified correctly? |
| Precision | Of the cells the model called X, how many were X? |
| Sensitivity | Of the cells that were X, how many did the model find? |
| F1 | Balance between precision and sensitivity (harmonic mean) |
| Specificity | Of the cells that were not X, how many did the model not call X? |

**Macro** means the plain average over the eight classes: a class with few images weighs as much as one with many. That is why macro F1 is the main comparison metric. An undefined division (for example, the precision of a class that was never predicted) counts as zero.

In the **confusion matrix**, rows are the true class and columns the predicted class. The diagonal holds the correct answers; outside it you can see which cell was mistaken for which.

## Reference results

Seed 42, at most 15 epochs, running on CPU.

| Model | Accuracy | Precision | Sensitivity | Macro F1 | Specificity |
|---|---|---|---|---|---|
| Random Forest | 83.75% | 0.8420 | 0.7945 | 0.8101 | 0.9760 |
| **SVM** | **88.57%** | **0.8781** | **0.8643** | **0.8705** | **0.9834** |
| CNN | 83.46% | 0.8183 | 0.8038 | 0.8038 | 0.9761 |

F1 per class:

| Class | Test images | Random Forest | SVM | CNN |
|---|---|---|---|---|
| Basophil | 244 | 0.620 | 0.755 | 0.718 |
| Eosinophil | 624 | 0.918 | 0.958 | 0.949 |
| Erythroblast | 311 | 0.858 | 0.895 | 0.839 |
| Immature granulocyte | 579 | 0.704 | 0.786 | 0.655 |
| Lymphocyte | 243 | 0.837 | 0.860 | 0.816 |
| Monocyte | 284 | 0.647 | 0.794 | 0.528 |
| Neutrophil | 666 | 0.904 | 0.921 | 0.947 |
| Platelet | 470 | 0.995 | 0.995 | 0.978 |

What this run shows:

- platelets are the easiest class for all three models;
- monocytes, basophils and immature granulocytes concentrate the difficulties;
- the SVM's most common error was classifying monocytes as immature granulocytes (55 cases), followed by basophils as immature granulocytes (46 cases);
- the CNN beat the SVM on neutrophils but was behind overall.

Random Forest and SVM repeat exactly between runs; the CNN varies slightly with the processor (on another machine, 84.13% accuracy and 0.8144 macro F1). These numbers describe these small models on 28 × 28 images and do not support the conclusion that SVM is better than CNN in general.

## Output files

Each run creates a `resultados/YYYYMMDD_HHMMSS/` folder:

| File | Contents |
|---|---|
| `comparacao.csv` | metrics and times of the three models |
| `predicoes.csv` | true and predicted class of each test image, numbered 0 to 7 in the order listed in [The data](#the-data) |
| `resultados.json` | everything: per-class metrics, matrices, settings tried, CNN history, library versions |
| `relatorio.txt` | text summary with the protocol and sources |
| `comparacao.png`, `*_matriz.png` | charts |
| `Random_Forest.joblib`, `SVM.joblib`, `CNN.pt` | trained models |

The models take more than 150 MB per run; delete old folders if you need space. `.joblib` and `.pt` files use the pickle format: only open ones you generated yourself.

Training time includes the search over settings and saving the model. Inference time is the time for the whole test batch divided by the number of images.

## For developers

Requires Python 3.11 or newer.

```bash
git clone https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas.git
cd bloodlab-classificacao-celulas-sanguineas
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

| Command | What it does |
|---|---|
| `python main.py` | opens the interface |
| `python main.py --sem-interface` | runs the experiment in the terminal |
| `python main.py --sem-interface --epochs 30` | same, with a different epoch limit |
| `python main.py --selftest` | checks the program with random images, offline |
| `python -m unittest discover -s tests -v` | runs the tests |

When running from source, `dados/` and `resultados/` are in the project folder.

### Code structure

| Path | Responsibility |
|---|---|
| `main.py` | entry point: interface, terminal or self-test |
| `src/bloodlab/experimento.py` | dataset download and check, models, metrics and output files |
| `src/bloodlab/app.py` | PySide6 interface; the experiment runs in a separate thread so the window does not freeze |
| `tests/test_protocolo.py` | CNN shape, specificity calculation and a full experiment on synthetic data |
| `packaging/` | Windows (Inno Setup) and Linux (`.deb`) installers |
| `.github/workflows/release.yml` | builds, installs, tests and publishes the three installers |

Built with Python, PyTorch, scikit-learn, NumPy, Matplotlib and PySide6.

### Reproducibility

Seed 42 is fixed for Python, NumPy and PyTorch, PyTorch uses deterministic algorithms and everything runs on CPU. Library versions are pinned in `requirements.txt` and recorded in each `resultados.json`.

## Limitations

- Very small images (28 × 28), which lose important morphological detail.
- Normal cells only: nothing can be concluded about pathological cells.
- A single seed, with no confidence intervals or significance testing.
- No external validation with images from another laboratory or device.
- Few settings tried per model and no data augmentation.

## How to cite

> Santos, E. (2026). *BloodLab - Classificação de Células Sanguíneas (Random Forest, SVM e CNN)* (Version v1.0.0) [Computer software]. Zenodo. <https://doi.org/10.5281/zenodo.25730756>

When using the data (CC BY 4.0 license), also cite:

- Yang J. et al. *MedMNIST v2*. Scientific Data, 2023. <https://doi.org/10.1038/s41597-022-01721-8>
- Acevedo A. et al. *A dataset of microscopic peripheral blood cell images*. Data in Brief, 2020. <https://doi.org/10.1016/j.dib.2020.105474>
- Dataset: <https://zenodo.org/records/10519652>

## License

Copyright (c) 2026 Evandro Santos. All rights reserved. See the terms in [LICENSE](LICENSE).

Installers built from this version on include Qt for Python (PySide6), distributed under the LGPL v3. Those published earlier were built with PyQt6 and follow the GPL v3.

</div>
