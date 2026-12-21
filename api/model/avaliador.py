from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score


class Avaliador:
    def avaliar(self, modelo, X, y):
        predicoes = modelo.predict(X)
        return {
            "acuracia": accuracy_score(y, predicoes),
            "precisao": precision_score(y, predicoes),
            "recall": recall_score(y, predicoes),
            "f1": f1_score(y, predicoes),
        }
