# Análise de crédito - MVP

MVP da sprint Qualidade de Software, Segurança e Sistemas Inteligentes, da pós-graduação em Engenharia de Software da PUC-Rio.

Um modelo de machine learning prevê se um pedido de empréstimo é de bom ou mau pagador. Ele usa 8 dados do cliente: saldo em conta, poupança, valor, prazo, peso da parcela na renda, idade, créditos existentes e dependentes. O modelo é treinado em um notebook no Google Colab e usado por uma aplicação web com API em Flask e tela em HTML, CSS e JavaScript.

- Dataset: [Statlog German Credit Data (UCI)](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data), com 1.000 clientes
- Modelo escolhido: KNN com 21 vizinhos e dados padronizados
- Resultado no teste (200 clientes): 77% de acurácia. O modelo encontra 35% dos maus pagadores.
- Vídeo de apresentação: _link a incluir_

## Notebook

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/joaorrios/analise-credito-mvp/blob/main/notebook/MVP_Analise_Credito.ipynb)

Abra `notebook/MVP_Analise_Credito.ipynb` no Google Colab e execute tudo. O dataset é lido direto da URL do UCI, sem precisar de upload.

## Como rodar a aplicação

```bash
cd api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

No Windows, ative o ambiente com `.venv\Scripts\activate`.

Acesse http://127.0.0.1:5000 para a tela ou http://127.0.0.1:5000/openapi para a documentação da API.

## Testes

```bash
cd api
pytest -v
```

O teste `tests/test_modelo.py` carrega o modelo salvo, mede a acurácia nos dados de teste e falha se ela ficar abaixo de 72%. Um modelo que chutasse sempre "bom pagador" já acertaria 70%, então abaixo de 72% o modelo não tem utilidade.

## Segurança

- Anonimização: o dataset não tem nome, CPF nem endereço. Com dados reais, o CPF seria trocado por um código e a idade agrupada em faixas antes do treino (LGPD).
- Minimização: só os 8 dados necessários são usados, e a aplicação não guarda o que é digitado.
- Validação de entrada: a API recusa valores fora das faixas, como idade negativa.
- Integridade do modelo: o arquivo `.pkl` vem do próprio repositório. Arquivos pickle podem executar código ao serem abertos, então a API não carrega modelos de fora.
