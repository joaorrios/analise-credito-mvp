const API_URL = "http://127.0.0.1:5000";

const campos = ["conta_corrente", "poupanca", "valor_credito", "duracao_meses",
                "parcela_renda", "idade", "creditos_existentes", "dependentes"];

const exemplos = {
  bom: { conta_corrente: 3, duracao_meses: 12, valor_credito: 2000, poupanca: 4,
         parcela_renda: 2, idade: 45, creditos_existentes: 1, dependentes: 1 },
  risco: { conta_corrente: 1, duracao_meses: 48, valor_credito: 9000, poupanca: 1,
           parcela_renda: 4, idade: 22, creditos_existentes: 1, dependentes: 1 }
};

document.addEventListener("DOMContentLoaded", function () {
  document.getElementById("form-cliente").addEventListener("submit", analisar);

  document.getElementById("exemplo-bom").addEventListener("click", function () {
    preencher(exemplos.bom);
  });

  document.getElementById("exemplo-risco").addEventListener("click", function () {
    preencher(exemplos.risco);
  });
});

function formatarNumero(valor) {
  return Number(valor).toLocaleString("pt-BR");
}

function preencher(valores) {
  for (let i = 0; i < campos.length; i++) {
    const entrada = document.getElementById(campos[i]);
    entrada.value = valores[campos[i]];
    entrada.classList.remove("invalido");
  }
}

function nomeDoCampo(entrada) {
  return entrada.parentElement.firstChild.textContent.trim();
}

function problemaDoCampo(entrada) {
  if (entrada.value === "") {
    return "está vazio.";
  }

  if (entrada.tagName === "SELECT") {
    return "";
  }

  const valor = Number(entrada.value);
  const faixa = "use um valor de " + formatarNumero(entrada.min) + " a " + formatarNumero(entrada.max);

  if (!Number.isInteger(valor)) {
    return faixa + ", sem casas decimais.";
  }

  if (valor < Number(entrada.min) || valor > Number(entrada.max)) {
    return faixa + " (você digitou " + formatarNumero(valor) + ").";
  }

  return "";
}

function lerFormulario() {
  const dados = {};
  const problemas = [];

  for (let i = 0; i < campos.length; i++) {
    const entrada = document.getElementById(campos[i]);
    const problema = problemaDoCampo(entrada);

    if (problema) {
      entrada.classList.add("invalido");
      problemas.push(nomeDoCampo(entrada) + ": " + problema);
    } else {
      entrada.classList.remove("invalido");
      dados[campos[i]] = Number(entrada.value);
    }
  }

  return { dados: dados, problemas: problemas };
}

function mostrarErros(titulo, problemas) {
  const caixa = document.getElementById("resultado");
  caixa.innerHTML = "";

  const paragrafo = document.createElement("p");
  paragrafo.textContent = titulo;
  caixa.appendChild(paragrafo);

  const lista = document.createElement("ul");
  for (let i = 0; i < problemas.length; i++) {
    const item = document.createElement("li");
    item.textContent = problemas[i];
    lista.appendChild(item);
  }
  caixa.appendChild(lista);
  caixa.className = "erro";

  const primeiroInvalido = document.querySelector(".invalido");
  if (primeiroInvalido) {
    primeiroInvalido.focus();
  }
}

function mostrarResultado(texto, classeCss) {
  const caixa = document.getElementById("resultado");
  caixa.textContent = texto;
  caixa.className = classeCss;
}

function adicionarHistorico(dados, resultado) {
  const linha = document.createElement("tr");
  const valores = [dados.valor_credito, dados.duracao_meses + " meses", dados.idade, resultado];

  for (let i = 0; i < valores.length; i++) {
    const celula = document.createElement("td");
    celula.textContent = valores[i];
    linha.appendChild(celula);
  }

  document.querySelector("#historico tbody").prepend(linha);
}

async function analisar(evento) {
  evento.preventDefault();

  const formulario = lerFormulario();
  if (formulario.problemas.length > 0) {
    mostrarErros("Erro ao analisar. Corrija os campos em vermelho:", formulario.problemas);
    return;
  }

  try {
    const resposta = await fetch(API_URL + "/predicao", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formulario.dados)
    });

    if (resposta.status === 422) {
      mostrarErros("Erro ao analisar.", ["A API recusou os dados. Algum valor está fora das faixas aceitas."]);
      return;
    }

    if (!resposta.ok) {
      mostrarErros("Erro ao analisar.", ["A API recusou os dados (código " + resposta.status + ")."]);
      return;
    }

    const json = await resposta.json();

    if (json.classe === 1) {
      mostrarResultado("Mau pagador", "risco");
    } else {
      mostrarResultado("Bom pagador", "bom");
    }

    adicionarHistorico(formulario.dados, json.resultado);
  } catch (erro) {
    mostrarErros("Erro ao analisar.", ["Não foi possível falar com a API. Confira se ela está rodando e tente de novo."]);
  }
}
