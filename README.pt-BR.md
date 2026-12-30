<div align="justify">

# BloodLab

[English](README.md) | **Português**

[![Compilação](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/release.yml?label=compila%C3%A7%C3%A3o)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/actions/workflows/release.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25730755-1682D4)](https://doi.org/10.5281/zenodo.25730755)
[![Downloads](https://img.shields.io/github/downloads/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/total?label=downloads&color=2ea44f)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases)
[![Finalidade acadêmica](https://img.shields.io/badge/finalidade-acad%C3%AAmica-6e7781)](#limitações)
[![Inno Setup](https://img.shields.io/badge/Inno%20Setup-264B99)](https://jrsoftware.org/isinfo.php)
[![Licença: direitos reservados](https://img.shields.io/badge/licen%C3%A7a-direitos%20reservados-lightgrey)](LICENSE)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?logo=python&logoColor=white)](https://matplotlib.org)
[![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)](https://numpy.org)
[![PySide6](https://img.shields.io/badge/PySide6-41CD52?logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Python](https://img.shields.io/badge/Python%203.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org)
[![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?logo=pytorch&logoColor=white)](https://pytorch.org)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org)
[![Shell](https://img.shields.io/badge/Shell-4EAA25?logo=gnubash&logoColor=white)](https://www.gnu.org/software/bash/)
[![Testes](https://img.shields.io/github/actions/workflow/status/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/tests.yml?label=testes)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/actions/workflows/tests.yml)
[![Última atualização](https://img.shields.io/github/last-commit/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas?label=atualizado)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/commits/main)
[![Versão](https://img.shields.io/github/v/release/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas?label=vers%C3%A3o&color=d5333b)](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases/latest)

**Classificação de células sanguíneas com Random Forest, SVM e rede neural convolucional.**

![Interface do BloodLab](docs/interface.png)

> **Uso exclusivamente acadêmico.** O programa não tem validação clínica e não deve ser usado para diagnóstico.

## Sumário

- [O que o programa faz](#o-que-o-programa-faz)
- [Download e instalação](#download-e-instalação)
- [Guia de uso](#guia-de-uso)
- [Os dados](#os-dados)
- [Como o experimento funciona](#como-o-experimento-funciona)
- [Os três modelos](#os-três-modelos)
- [Métricas](#métricas)
- [Resultados de referência](#resultados-de-referência)
- [Arquivos gerados](#arquivos-gerados)
- [Para desenvolvedores](#para-desenvolvedores)
- [Limitações](#limitações)
- [Como citar](#como-citar)

## O que o programa faz

O BloodLab responde a uma pergunta: **com o mesmo conjunto de imagens e as mesmas regras, qual de três métodos de aprendizado de máquina reconhece melhor os tipos de células do sangue periférico?**

Ao clicar em um botão, ele:

1. obtém a base pública BloodMNIST e confere se o arquivo está íntegro;
2. treina um Random Forest, uma SVM e uma rede neural convolucional (CNN) do zero;
3. escolhe a melhor versão de cada um usando só as imagens de validação;
4. avalia cada modelo escolhido em imagens de teste que não participaram do treino nem da escolha;
5. mostra e grava as métricas, as matrizes de confusão, as predições e os modelos treinados.

Os modelos não vêm prontos: cada execução refaz todo o processo, para que qualquer pessoa possa conferir os números.

O programa **não** analisa fotos ou lâminas enviadas pelo usuário. Ele é um experimento comparativo sobre uma base fixa.

## Download e instalação

Os instaladores ficam na página de [**Releases**](https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas/releases/latest). Não é preciso instalar Python.

| Sistema | Arquivo | Como instalar |
|---|---|---|
| Windows 10/11 (64 bits) | `BloodLab-Setup-Windows.exe` | Execute e siga o assistente. Não precisa de administrador. |
| Linux (Ubuntu 22.04 ou mais novo, x86-64) | `bloodlab_amd64.deb` | `sudo apt install ./bloodlab_amd64.deb` |
| macOS (Apple Silicon) | `BloodLab-macOS-AppleSilicon.dmg` | Abra e arraste o BloodLab para *Aplicativos*. |

Os instaladores não têm assinatura digital. No Windows, o SmartScreen pede *Mais informações → Executar assim mesmo*. No macOS, abra uma vez com o botão direito → *Abrir*, ou libere em *Ajustes → Privacidade e Segurança*. Não há versão para Mac Intel, porque o PyTorch deixou de publicar pacotes para essa plataforma.

## Guia de uso

1. Abra o BloodLab.
2. Se quiser, ajuste **Máximo de épocas da CNN** (de 1 a 100; o padrão é 15). Uma época é uma passagem completa pelas imagens de treino.
3. Clique em **Executar experimento completo**.
4. Na primeira vez, o programa baixa a base (35 MB) do Zenodo, por isso precisa de internet. Depois funciona sem rede.
5. Acompanhe o andamento na aba *Execução*. A SVM é a etapa mais lenta; o total leva alguns minutos, conforme o computador.

| Aba | O que mostra |
|---|---|
| **Comparação** | Uma linha por modelo, com todas as métricas, o tempo de treino e o tempo de inferência |
| **Gráficos e matrizes** | Gráfico de F1 macro e a matriz de confusão de cada modelo |
| **Relatório** | Resumo em texto e as métricas de cada uma das oito classes |
| **Execução** | Mensagens do treino, época por época, e detalhes de eventuais erros |

**Abrir pasta dos resultados** abre os arquivos da execução mostrada. Ao reabrir o programa, o último resultado é carregado automaticamente. Enquanto o experimento roda, a janela não fecha, para não perder o treino.

No programa instalado, a base e os resultados ficam na pasta `BloodLab/` dentro da sua pasta de usuário.

## Os dados

O [BloodMNIST](https://medmnist.com/v2) faz parte da coleção MedMNIST. São imagens coloridas de **28 × 28 pixels** de células normais do sangue periférico, em oito classes, derivadas do conjunto de Acevedo *et al.*

| Partição | Imagens | Para que serve |
|---|---|---|
| Treino | 11.959 | o modelo aprende com elas |
| Validação | 1.712 | escolher configurações e decidir quando parar |
| Teste | 3.421 | medir o desempenho final |

As partições são as oficiais da base; o programa não sorteia nem mistura. O arquivo é conferido pelo código MD5 antes de cada uso: se estiver incompleto ou alterado, o programa para e avisa.

Classes: basófilo, eosinófilo, eritroblasto, granulócito imaturo, linfócito, monócito, neutrófilo e plaqueta.

## Como o experimento funciona

```mermaid
flowchart TD
    A[BloodMNIST<br>confere MD5] --> B[Pixels divididos por 255]
    B --> C[Treino<br>11.959 imagens]
    C --> D[Random Forest<br>2 configurações]
    C --> E[SVM<br>2 configurações]
    C --> F[CNN<br>época a época]
    V[Validação<br>1.712 imagens] -.escolhe.-> D
    V -.escolhe.-> E
    V -.decide quando parar.-> F
    D --> T[Teste<br>3.421 imagens, uma única vez]
    E --> T
    F --> T
    T --> R[Métricas, matrizes, predições e modelos]
```

A separação entre validação e teste é o ponto central do protocolo. Se a escolha fosse feita olhando o teste, o resultado pareceria melhor do que o modelo realmente é.

## Os três modelos

O Random Forest e a SVM recebem cada imagem como uma lista de 2.352 números (28 × 28 pixels × 3 cores). Assim eles não sabem quais pixels são vizinhos. A CNN recebe a imagem com sua forma e pode aprender padrões locais, como bordas, granulações e o contorno do núcleo.

### Random Forest

Um conjunto de árvores de decisão: cada uma faz perguntas sobre os valores dos pixels e a classe é decidida em conjunto. São testadas 150 árvores sem limite de profundidade e 150 árvores com profundidade máxima 25. Vence a de maior F1 macro na validação.

### SVM (máquina de vetores de suporte)

Procura as fronteiras que melhor separam as classes. O kernel RBF permite fronteiras curvas, e as oito classes são resolvidas comparando-as duas a duas. São testados dois valores de `C` (1 e 10), que controla o quanto erros no treino são penalizados; `gamma` usa o ajuste `scale`. Vence o de maior F1 macro na validação.

### CNN (rede neural convolucional)

| Camada | Saída |
|---|---|
| Entrada RGB | 3 × 28 × 28 |
| Convolução 3×3 (16 filtros) + ReLU + max-pooling | 16 × 14 × 14 |
| Convolução 3×3 (32 filtros) + ReLU + max-pooling | 32 × 7 × 7 |
| Camada densa + ReLU + dropout 0,25 | 64 |
| Camada de saída | 8 classes |

São 106.024 parâmetros. O treino usa o otimizador Adam (taxa 0,001), lotes de 128 imagens e a perda de entropia cruzada, sem aumento de dados. Ao fim de cada época a rede é medida na validação. Se a perda não melhora por 4 épocas seguidas, o treino para (*parada antecipada*), e são recuperados os pesos da melhor época.

## Métricas

| Métrica | Pergunta que responde |
|---|---|
| Acurácia | Que fração de todas as células foi classificada corretamente? |
| Precisão | Das células que o modelo chamou de X, quantas eram X? |
| Sensibilidade | Das células que eram X, quantas o modelo encontrou? |
| F1 | Equilíbrio entre precisão e sensibilidade (média harmônica) |
| Especificidade | Das células que não eram X, quantas o modelo não chamou de X? |

**Macro** significa a média simples entre as oito classes: uma classe com poucas imagens pesa tanto quanto uma com muitas. Por isso o F1 macro é a principal métrica de comparação. Uma divisão sem definição (por exemplo, a precisão de uma classe que nunca foi prevista) conta como zero.

Na **matriz de confusão**, as linhas são a classe real e as colunas a classe prevista. A diagonal são os acertos; fora dela se vê qual célula foi confundida com qual.

## Resultados de referência

Semente 42, no máximo 15 épocas, execução em CPU.

| Modelo | Acurácia | Precisão | Sensibilidade | F1 macro | Especificidade |
|---|---|---|---|---|---|
| Random Forest | 83,75% | 0,8420 | 0,7945 | 0,8101 | 0,9760 |
| **SVM** | **88,57%** | **0,8781** | **0,8643** | **0,8705** | **0,9834** |
| CNN | 83,46% | 0,8183 | 0,8038 | 0,8038 | 0,9761 |

F1 por classe:

| Classe | Imagens de teste | Random Forest | SVM | CNN |
|---|---|---|---|---|
| Basófilo | 244 | 0,620 | 0,755 | 0,718 |
| Eosinófilo | 624 | 0,918 | 0,958 | 0,949 |
| Eritroblasto | 311 | 0,858 | 0,895 | 0,839 |
| Granulócito imaturo | 579 | 0,704 | 0,786 | 0,655 |
| Linfócito | 243 | 0,837 | 0,860 | 0,816 |
| Monócito | 284 | 0,647 | 0,794 | 0,528 |
| Neutrófilo | 666 | 0,904 | 0,921 | 0,947 |
| Plaqueta | 470 | 0,995 | 0,995 | 0,978 |

O que se observa nesta execução:

- a plaqueta é a classe mais fácil para os três modelos;
- monócito, basófilo e granulócito imaturo concentram as dificuldades;
- o erro mais comum da SVM foi classificar monócito como granulócito imaturo (55 casos), seguido de basófilo como granulócito imaturo (46 casos);
- a CNN superou a SVM em neutrófilos, mas ficou atrás no geral.

Random Forest e SVM se repetem exatamente entre execuções; a CNN varia um pouco conforme o processador (em outra máquina, acurácia de 84,13% e F1 macro de 0,8144). Esses números descrevem estes modelos pequenos sobre imagens de 28 × 28 e não permitem concluir que SVM é melhor que CNN em geral.

## Arquivos gerados

Cada execução cria uma pasta `resultados/AAAAMMDD_HHMMSS/`:

| Arquivo | Conteúdo |
|---|---|
| `comparacao.csv` | métricas e tempos dos três modelos |
| `predicoes.csv` | classe real e prevista de cada imagem de teste, com as classes numeradas de 0 a 7 na ordem listada em [Os dados](#os-dados) |
| `resultados.json` | tudo: métricas por classe, matrizes, configurações testadas, histórico da CNN, versões das bibliotecas |
| `relatorio.txt` | resumo em texto com o protocolo e as fontes |
| `comparacao.png`, `*_matriz.png` | gráficos |
| `Random_Forest.joblib`, `SVM.joblib`, `CNN.pt` | modelos treinados |

Os modelos somam mais de 150 MB por execução; apague pastas antigas se precisar de espaço. Arquivos `.joblib` e `.pt` usam o formato pickle: abra apenas os que você mesmo gerou.

O tempo de treino inclui a busca de configurações e a gravação do modelo. O tempo de inferência é o do lote de teste inteiro dividido pelo número de imagens.

## Para desenvolvedores

Requer Python 3.11 ou mais novo.

```bash
git clone https://github.com/evandrosantos-codes/bloodlab-classificacao-celulas-sanguineas.git
cd bloodlab-classificacao-celulas-sanguineas
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

| Comando | O que faz |
|---|---|
| `python main.py` | abre a interface |
| `python main.py --sem-interface` | roda o experimento no terminal |
| `python main.py --sem-interface --epochs 30` | o mesmo, com outro limite de épocas |
| `python main.py --selftest` | verifica o programa com imagens aleatórias, sem rede |
| `python -m unittest discover -s tests -v` | roda os testes |

Rodando pelo código-fonte, `dados/` e `resultados/` ficam na pasta do projeto.

### Estrutura do código

| Caminho | Responsabilidade |
|---|---|
| `main.py` | ponto de entrada: interface, terminal ou autoteste |
| `src/bloodlab/experimento.py` | download e conferência da base, modelos, métricas e arquivos de saída |
| `src/bloodlab/app.py` | interface PySide6; o experimento roda em uma thread separada para a janela não travar |
| `tests/test_protocolo.py` | formato da CNN, cálculo da especificidade e experimento completo em base sintética |
| `packaging/` | instaladores de Windows (Inno Setup) e Linux (`.deb`) |
| `.github/workflows/release.yml` | gera, instala, testa e publica os três instaladores |

Tecnologias: Python, PyTorch, scikit-learn, NumPy, Matplotlib e PySide6.

### Reprodutibilidade

A semente 42 é fixada para Python, NumPy e PyTorch, o PyTorch usa algoritmos determinísticos e tudo roda em CPU. As versões das bibliotecas estão fixadas em `requirements.txt` e são registradas em cada `resultados.json`.

## Limitações

- Imagens muito pequenas (28 × 28), que perdem detalhes importantes da morfologia.
- Apenas células normais: nada se pode concluir sobre células patológicas.
- Uma única semente, sem intervalos de confiança nem teste de significância.
- Sem validação externa com imagens de outro laboratório ou equipamento.
- Poucas configurações testadas por modelo e sem aumento de dados.

## Como citar

> Santos, E. (2026). *BloodLab - Classificação de Células Sanguíneas (Random Forest, SVM e CNN)* (Version v1.0.0) [Computer software]. Zenodo. <https://doi.org/10.5281/zenodo.25730756>

Ao usar os dados (licença CC BY 4.0), cite também:

- Yang J. et al. *MedMNIST v2*. Scientific Data, 2023. <https://doi.org/10.1038/s41597-022-01721-8>
- Acevedo A. et al. *A dataset of microscopic peripheral blood cell images*. Data in Brief, 2020. <https://doi.org/10.1016/j.dib.2020.105474>
- Base: <https://zenodo.org/records/10519652>

## Licença

Copyright (c) 2026 Evandro Santos. Todos os direitos reservados. Veja as condições em [LICENSE](LICENSE).

Os instaladores gerados a partir desta versão incluem o Qt for Python (PySide6), distribuído sob a LGPL v3. Os publicados antes foram feitos com PyQt6 e seguem a GPL v3.

</div>
