from app import app

cliente = app.test_client()

BOM_PAGADOR = {"conta_corrente": 3, "duracao_meses": 12, "valor_credito": 2000, "poupanca": 4,
               "parcela_renda": 2, "idade": 45, "creditos_existentes": 1, "dependentes": 1}
RISCO = {"conta_corrente": 1, "duracao_meses": 48, "valor_credito": 9000, "poupanca": 1,
         "parcela_renda": 4, "idade": 22, "creditos_existentes": 1, "dependentes": 1}


def test_predicao_bom_pagador():
    resposta = cliente.post("/predicao", json=BOM_PAGADOR)
    assert resposta.status_code == 200
    assert resposta.get_json() == {"classe": 0, "resultado": "bom pagador"}


def test_predicao_mau_pagador():
    resposta = cliente.post("/predicao", json=RISCO)
    assert resposta.status_code == 200
    assert resposta.get_json()["classe"] == 1


def test_idade_invalida_e_recusada():
    resposta = cliente.post("/predicao", json={**BOM_PAGADOR, "idade": -5})
    assert resposta.status_code == 422
