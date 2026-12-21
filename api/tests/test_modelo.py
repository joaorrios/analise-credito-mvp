import os

import pandas as pd

from model import Avaliador, CarregadorModelo
from model.carregador import ATRIBUTOS, PASTA_ML

ACURACIA_MINIMA = 0.72


def test_acuracia_minima_do_modelo():
    dados_teste = pd.read_csv(os.path.join(PASTA_ML, "data", "credito_teste.csv"))
    X = dados_teste[ATRIBUTOS].values
    y = dados_teste["classe"].values

    metricas = Avaliador().avaliar(CarregadorModelo().modelo, X, y)

    assert metricas["acuracia"] >= ACURACIA_MINIMA
