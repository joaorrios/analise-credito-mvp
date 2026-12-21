import pickle
import os

PASTA_ML = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "MachineLearning")
CAMINHO_MODELO = os.path.join(PASTA_ML, "models", "credito_pipeline.pkl")

ATRIBUTOS = ["conta_corrente", "duracao_meses", "valor_credito", "poupanca",
             "parcela_renda", "idade", "creditos_existentes", "dependentes"]

ROTULOS = {0: "bom pagador", 1: "mau pagador"}


class CarregadorModelo:

    def __init__(self, caminho=CAMINHO_MODELO):
        with open(caminho, "rb") as arquivo:
            self.modelo = pickle.load(arquivo)

    def prever(self, dados):
        entrada = [[dados[atributo] for atributo in ATRIBUTOS]]
        return int(self.modelo.predict(entrada)[0])
