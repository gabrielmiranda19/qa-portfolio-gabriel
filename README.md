# Portfólio de QA: Gabriel Secchim Miranda

Testes automatizados de ponta a ponta (E2E) do [Sauce Demo](https://www.saucedemo.com), uma loja virtual pública feita para praticar automação.

**Stack:** Python, pytest, Playwright e Page Object Model.

## O que é testado

| Fluxo | Cenário | Resultado esperado |
| --- | --- | --- |
| Login | Usuário válido | Abre o catálogo de produtos |
| Login | Usuário bloqueado | Mostra o erro e continua na tela de login |
| Carrinho | Adicionar dois itens | Contador em 2 e os dois itens no carrinho |
| Carrinho | Remover um item | Só o outro item permanece |
| Checkout | Finalizar a compra | Subtotal correto, pedido confirmado e carrinho vazio |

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

Para ver o navegador durante os testes, acrescente `--headed`. Quando um teste falha, a captura de tela e o trace ficam em `test-results/`. Para abrir o trace, use `python -m playwright show-trace <arquivo>` com o Python do `.venv`.

## Estrutura

```
pages/              uma classe por página, com seletores e ações
tests/conftest.py   fixtures: tela de login aberta e catálogo já logado
tests/dados.py      usuários e produtos usados nos testes
tests/test_*.py     cenários e verificações
```

## Decisões

- **Verificações só nos testes.** As páginas sabem como interagir com a tela, e os testes dizem o que é esperado.
- **Seletores `data-test`.** Não dependem de estilo nem de posição na tela.
- **Sem esperas fixas.** O `expect` do Playwright repete a verificação até passar ou atingir o tempo limite.
- **Testes independentes.** Cada um começa num contexto novo do navegador e pode rodar sozinho.

## Próximos passos

- [x] E2E com Playwright e Page Object
- [ ] Testes de API REST com validação de contrato
- [ ] CI no GitHub Actions com relatório
- [ ] Cenários em Gherkin com pytest-bdd
- [ ] Avaliação de um chatbot com IA
- [ ] Teste de performance com k6
