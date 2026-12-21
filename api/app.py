from flask import redirect
from flask_cors import CORS
from flask_openapi3 import Info, OpenAPI, Tag

from model import CarregadorModelo
from model.carregador import ROTULOS
from schemas import ClienteSchema, ErroSchema, PredicaoSchema

info = Info(title="API Análise de Crédito", version="1.0.0")
app = OpenAPI(__name__, info=info, static_folder="../front", static_url_path="/front")
CORS(app)

tag_docs = Tag(name="Documentação", description="Swagger, Redoc ou RapiDoc")
tag_predicao = Tag(name="Predição", description="Análise de crédito com o modelo embarcado")

carregador = CarregadorModelo()


@app.get("/", tags=[tag_docs])
def home():
    return redirect("/front/index.html")


@app.get("/docs", tags=[tag_docs])
def docs():
    return redirect("/openapi")


@app.post("/predicao", tags=[tag_predicao], responses={200: PredicaoSchema, 422: ErroSchema})
def predicao(body: ClienteSchema):
    classe = carregador.prever(body.model_dump())
    return PredicaoSchema(classe=classe, resultado=ROTULOS[classe]).model_dump(), 200


if __name__ == "__main__":
    app.run(debug=False, port=5000)
