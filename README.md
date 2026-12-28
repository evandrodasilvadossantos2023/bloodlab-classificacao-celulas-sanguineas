# BloodLab

**Classificação de células sanguíneas com Random Forest, SVM e rede neural convolucional.**
Desenvolvido por **Evandro Santos**.

![Interface do BloodLab](docs/interface.png)

O BloodLab compara três modelos de aprendizado de máquina na classificação de oito tipos de células do sangue periférico, com um protocolo fixo e reprodutível sobre a base pública [BloodMNIST](https://medmnist.com/v2). Cada execução treina os modelos do zero e grava métricas, gráficos, predições e modelos.

> **Uso exclusivamente acadêmico.** Não há validação clínica; não use para diagnóstico.

## Download

Os instaladores ficam na página de [**Releases**](https://github.com/evandrodasilvadossantos2023/bloodlab-classificacao-celulas-sanguineas/releases/latest).

| Sistema | Arquivo | Como instalar |
|---|---|---|
| Windows 10/11 (64 bits) | `BloodLab-Setup-Windows.exe` | Execute e siga o assistente. Não precisa de administrador. |
| Linux (Ubuntu 22.04 ou mais novo, x86-64) | `bloodlab_amd64.deb` | `sudo apt install ./bloodlab_amd64.deb` |
| macOS (Apple Silicon) | `BloodLab-macOS-AppleSilicon.dmg` | Abra e arraste o BloodLab para *Aplicativos*. |

Os instaladores não têm assinatura digital. No Windows, o SmartScreen pede *Mais informações → Executar assim mesmo*. No macOS, abra uma vez com o botão direito → *Abrir*, ou libere em *Ajustes → Privacidade e Segurança*. Não há versão para Mac Intel, porque o PyTorch deixou de publicar pacotes para essa plataforma.

## Como usar

1. Abra o BloodLab e clique em **Executar experimento completo**.
2. Na primeira vez ele baixa a base (35 MB) do Zenodo e confere o MD5.
3. Acompanhe a aba *Execução*. O SVM é a etapa mais lenta; o total leva alguns minutos.
4. Veja *Comparação*, *Gráficos e matrizes* e *Relatório*.

No programa instalado, a base e os resultados ficam em `BloodLab/` dentro da sua pasta de usuário. Rodando pelo código-fonte, ficam na pasta do projeto. O último resultado é reaberto automaticamente.

## Pelo código-fonte

Requer Python 3.11 ou mais novo.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python main.py                     # interface
python main.py --sem-interface     # só o experimento, no terminal
python -m unittest discover -s tests -v
```

## Protocolo experimental

| Item | Definição |
|---|---|
| Dados | BloodMNIST 28×28 RGB, partições oficiais: 11.959 treino, 1.712 validação, 3.421 teste |
| Classes | basófilo, eosinófilo, eritroblasto, granulócito imaturo, linfócito, monócito, neutrófilo, plaqueta |
| Pré-processamento | pixels divididos por 255; vetorizados para RF e SVM; tensores espaciais para a CNN |
| Random Forest | 150 árvores, profundidade máxima: sem limite ou 25 |
| SVM | kernel RBF, C = 1 ou 10, gamma = scale, um-contra-um |
| CNN | convoluções 3→16→32 (kernel 3, ReLU, max-pooling), densa de 64, dropout 0,25; Adam 0,001; lote 128; sem aumento de dados |
| Seleção | RF e SVM por F1 macro na validação; CNN pela menor perda de validação (paciência 4) |
| Avaliação | teste usado uma única vez, depois da seleção |
| Métricas | acurácia; precisão, sensibilidade e F1 macro; especificidade um-contra-restante |
| Reprodutibilidade | semente 42, CPU, algoritmos determinísticos do PyTorch |

## Resultados de referência

Semente 42, 15 épocas no máximo:

| Modelo | Acurácia | F1 macro |
|---|---|---|
| Random Forest | 83,75% | 0,8101 |
| SVM | 88,57% | 0,8705 |
| CNN | 83 a 84% | 0,80 a 0,81 |

Random Forest e SVM se repetem exatamente; a CNN varia um pouco conforme o processador. Uma única semente, sem validação externa e sem teste de significância: os números não permitem afirmar superioridade estatística entre os modelos.

## Saídas de cada execução

Uma pasta `resultados/AAAAMMDD_HHMMSS/` com `comparacao.csv`, `predicoes.csv`, `resultados.json` (métricas por classe, configurações e ambiente), `relatorio.txt`, gráficos PNG e os modelos (`.joblib`, `.pt`). Os arquivos `.joblib` e `.pt` usam pickle: abra apenas os que você mesmo gerou.

O tempo de treino inclui a seleção e a gravação do modelo. A inferência é o tempo do lote de teste inteiro dividido pelo número de imagens, não a latência de uma imagem isolada.

## Estrutura

```
main.py                    entrada (interface, terminal e autoteste)
src/bloodlab/experimento.py  dados, modelos, métricas e saídas
src/bloodlab/app.py          interface PyQt6
tests/                       testes do protocolo (sem rede)
packaging/                   instaladores
```

## Dados e referências

Dados BloodMNIST sob licença CC BY 4.0. Ao usá-los, cite:

- Yang J. et al. *MedMNIST v2*. Scientific Data, 2023. <https://doi.org/10.1038/s41597-022-01721-8>
- Acevedo A. et al. *A dataset of microscopic peripheral blood cell images*. Data in Brief, 2020. <https://doi.org/10.1016/j.dib.2020.105474>
- Base: <https://zenodo.org/records/10519652>

## Licença

Código sob licença [MIT](LICENSE), © 2026 Evandro Santos. Os instaladores incluem bibliotecas de terceiros com licenças próprias, entre elas o PyQt6 (GPL v3).
