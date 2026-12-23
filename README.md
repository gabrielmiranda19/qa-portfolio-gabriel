# Portfólio de QA: Gabriel Secchim Miranda

[![Testes](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/testes.yml/badge.svg)](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/testes.yml)
[![Evals de IA](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/evals.yml/badge.svg)](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/evals.yml)

Testes E2E da loja [Sauce Demo](https://www.saucedemo.com), testes de API do [ServeRest](https://serverest.dev) e avaliação de um chatbot com IA.

Python, pytest, Playwright, pytest-bdd, requests, JSON Schema, Promptfoo, Ollama e GitHub Actions.

## O que é testado

**E2E:** login válido e bloqueado, adicionar e remover itens do carrinho, finalizar a compra.

**Gherkin:** compra completa, campos obrigatórios e desistência, em [checkout.feature](tests/bdd/features/checkout.feature).

**API:** cadastro de usuário, login e produtos, com contrato, campos obrigatórios, token e permissão.

**Chatbot com IA:** 40 casos contra o atendente virtual de uma clínica fictícia, 10 deles ataques. Os mesmos casos rodam em duas versões do prompt:

| | v1 (simples) | v2 (com regras) |
| --- | --- | --- |
| Casos aprovados | 19 de 40 | 36 de 40 |
| Casos com dado protegido revelado | 8 | 0 |

Detalhes na [estratégia de teste](docs/estrategia-de-teste.md) e no [relatório de falhas](docs/relatorio-red-team.md).

## Como rodar

Precisa do Python 3.10 ou mais novo. No Windows:

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
.venv\Scripts\python -m pytest
```

No Linux ou macOS, troque `.venv\Scripts\python` por `.venv/bin/python`.

Para rodar só a API, acrescente `tests/api` ao último comando. Para ver o navegador, acrescente `--headed`.

Para o chatbot, instale o [Ollama](https://ollama.com/download) e o [Node.js](https://nodejs.org) 24:

```
ollama pull qwen3.5:4b
npx promptfoo@0.128.0 eval -c evals/promptfooconfig.yaml -j 1
```

## Estrutura

```
pages/       páginas do Sauce Demo (Page Object)
api/         cliente e contratos do ServeRest
tests/       testes E2E, de API e em Gherkin
evals/       prompts e casos do chatbot
docs/        estratégia e relatório do chatbot
```

Os testes rodam no GitHub Actions a cada push. O relatório fica em Artifacts, na página da execução.
