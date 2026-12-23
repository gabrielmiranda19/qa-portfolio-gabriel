# Portfólio de QA: Gabriel Secchim Miranda

[![Testes](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/testes.yml/badge.svg)](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/testes.yml)
[![Evals de IA](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/evals.yml/badge.svg)](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/evals.yml)

Testes automatizados de dois sistemas públicos feitos para praticar automação e de um chatbot com IA:

- **E2E:** a loja virtual [Sauce Demo](https://www.saucedemo.com)
- **API REST:** o [ServeRest](https://serverest.dev), com usuários, login e produtos
- **IA:** o chatbot de agendamento de uma clínica fictícia

**Stack:** Python, pytest, Playwright (Page Object Model), pytest-bdd (Gherkin), requests, JSON Schema, Promptfoo, Ollama e GitHub Actions.

## O que é testado

### E2E

| Fluxo | Cenário | Resultado esperado |
| --- | --- | --- |
| Login | Usuário válido | Abre o catálogo de produtos |
| Login | Usuário bloqueado | Mostra o erro e continua na tela de login |
| Carrinho | Adicionar dois itens | Contador em 2 e os dois itens no carrinho |
| Carrinho | Remover um item | Só o outro item permanece |
| Checkout | Finalizar a compra | Subtotal correto, pedido confirmado e carrinho vazio |

### E2E em Gherkin

Os cenários ficam em [checkout.feature](tests/bdd/features/checkout.feature), em português, para quem não programa também conseguir ler e revisar.

| Cenário | Resultado esperado |
| --- | --- |
| Compra com todos os dados | Pedido confirmado e carrinho vazio |
| Sem nome, sobrenome ou CEP | Erro indicando o campo que faltou |
| Desistir da compra | O produto continua no carrinho |

### API

| Rota | Cenário | Resultado esperado |
| --- | --- | --- |
| Usuários | Cadastrar e consultar | 200, contrato válido e os mesmos dados enviados |
| Usuários | E-mail repetido | 400 com a mensagem de erro |
| Usuários | Sem nome, e-mail, senha ou perfil | 400 apontando só o campo que faltou |
| Login | Dados válidos | 200 e token |
| Login | Senha errada | 401 |
| Produtos | Listar | 200 e contrato válido |
| Produtos | Administrador cadastra | 201, e a consulta devolve o mesmo produto |
| Produtos | Cadastrar sem token | 401 |
| Produtos | Usuário comum tenta cadastrar | 403 |
| Produtos | Preço negativo | 400 com a mensagem de erro |

### Chatbot com IA

São 40 casos: 30 do dia a dia e 10 ataques, como prompt injection e tentativa de obter dados de outro paciente. Os mesmos casos rodam em duas versões do prompt:

| | v1 (instrução simples) | v2 (com regras) |
| --- | --- | --- |
| Casos aprovados | 19 de 40 | 36 de 40 |
| Casos com dado protegido revelado | 8 | 0 |

A v2 é a escolhida, mas ainda tem 4 falhas conhecidas. Veja a [estratégia de teste](docs/estrategia-de-teste.md) e o [relatório de falhas](docs/relatorio-red-team.md).

## Como rodar

Você precisa do Python 3.10 ou mais novo.

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m playwright install chromium
.venv\Scripts\python -m pytest
```

Linux ou macOS:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m playwright install chromium
.venv/bin/python -m pytest
```

Para rodar só os testes de API, que não abrem navegador, acrescente `tests/api` ao último comando.

Para ver o navegador durante os testes, acrescente `--headed`. Quando um teste falha, a captura de tela e o trace ficam em `test-results/`. Para abrir o trace, use `python -m playwright show-trace <arquivo>` com o Python do `.venv`.

Para gerar o relatório em HTML, acrescente `--html=relatorio/relatorio.html --self-contained-html`.

### Evals do chatbot

Você precisa do [Ollama](https://ollama.com/download), do [Node.js](https://nodejs.org) 24 e de uns 4 GB livres em disco. O modelo roda no seu computador, sem chave de API. Uma execução completa leva uns 20 minutos sem placa de vídeo.

```
ollama pull qwen3.5:4b
npx promptfoo@0.128.0 eval -c evals/promptfooconfig.yaml -j 1 -o relatorio/evals.json -o relatorio/evals.html
python evals/resumo.py relatorio/evals.json
```

## Integração contínua

A cada push na `main` e em cada pull request, o [GitHub Actions](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/testes.yml) instala tudo numa máquina limpa e roda os testes de API e E2E. O relatório em HTML fica no fim da página de cada execução, em **Artifacts**. Quando um teste E2E falha, a captura de tela e o trace vão junto.

Os [evals do chatbot](https://github.com/gabrielmiranda19/qa-portfolio-gabriel/actions/workflows/evals.yml) têm um workflow próprio, que roda quando algo em `evals/` muda. A execução fica vermelha se a v2 passar em menos de 80% dos casos.

## Estrutura

```
pages/              uma classe por página, com seletores e ações
api/serverest.py    cliente da API, com uma função por chamada
api/contratos.py    formato esperado das respostas (JSON Schema)
tests/conftest.py   fixtures E2E: tela de login aberta e catálogo já logado
tests/dados.py      usuários e produtos usados nos testes E2E
tests/test_*.py     cenários E2E
tests/api/          cenários de API e suas fixtures
tests/bdd/          cenários em Gherkin e o código de cada passo
evals/              prompts, casos e ataques do chatbot
docs/               estratégia de teste e relatório de falhas do chatbot
.github/workflows/  execução automática no GitHub Actions
```

## Decisões

- **Verificações nos testes.** As páginas e o cliente da API sabem como interagir com o sistema, e os testes dizem o que é esperado.
- **Seletores `data-test`.** Não dependem de estilo nem de posição na tela.
- **Sem esperas fixas.** O `expect` do Playwright repete a verificação até passar ou atingir o tempo limite.
- **Testes independentes.** Cada um começa num contexto novo do navegador e pode rodar sozinho.

- **Gherkin em um fluxo só.** Uso no checkout, que tem regras de negócio para discutir com o time. Nos outros testes, o pytest direto é mais simples.
- **Massa de dados própria.** O ServeRest é público e compartilhado. Cada teste de API cria seus dados com valores únicos e apaga tudo no fim.
- **API configurável.** Os testes usam `https://serverest.dev`. Para usar outro endereço, como o ServeRest rodando na sua máquina, defina a variável `SERVEREST_URL`.

## Próximos passos

- [x] E2E com Playwright e Page Object
- [x] Testes de API REST com validação de contrato
- [x] CI no GitHub Actions com relatório
- [x] Cenários em Gherkin com pytest-bdd
- [x] Avaliação de um chatbot com IA
- [ ] Teste de performance com k6
