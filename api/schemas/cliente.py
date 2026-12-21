from pydantic import BaseModel, Field


class ClienteSchema(BaseModel):
    conta_corrente: int = Field(..., ge=0, le=3, examples=[2], description="0 = sem conta, 1 = negativo, 2 = até 200, 3 = acima de 200")
    duracao_meses: int = Field(..., ge=1, le=120, examples=[12], description="Prazo do empréstimo em meses")
    valor_credito: int = Field(..., ge=100, le=50000, examples=[2000], description="Valor pedido")
    poupanca: int = Field(..., ge=0, le=4, examples=[1], description="0 = não tem, 1 = até 100, 2 = 100 a 500, 3 = 500 a 1000, 4 = acima de 1000")
    parcela_renda: int = Field(..., ge=1, le=4, examples=[2], description="Peso da parcela na renda, de 1 (pouco) a 4 (muito)")
    idade: int = Field(..., ge=18, le=100, examples=[35], description="Idade do cliente")
    creditos_existentes: int = Field(..., ge=0, le=10, examples=[1], description="Créditos que o cliente já tem no banco")
    dependentes: int = Field(..., ge=0, le=10, examples=[1], description="Pessoas que dependem do cliente")


class PredicaoSchema(BaseModel):
    classe: int = Field(..., examples=[0], description="0 = bom pagador, 1 = mau pagador")
    resultado: str = Field(..., examples=["bom pagador"])


class ErroSchema(BaseModel):
    mensagem: str
