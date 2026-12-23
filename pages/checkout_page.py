from playwright.sync_api import Page


class CheckoutPage:
    """Cobre as três telas do checkout: dados, resumo e confirmação."""

    def __init__(self, page: Page):
        self.page = page
        self.nome = page.locator('[data-test="firstName"]')
        self.sobrenome = page.locator('[data-test="lastName"]')
        self.cep = page.locator('[data-test="postalCode"]')
        self.botao_continuar = page.locator('[data-test="continue"]')
        self.botao_cancelar = page.locator('[data-test="cancel"]')
        self.mensagem_erro = page.locator('[data-test="error"]')
        self.subtotal = page.locator('[data-test="subtotal-label"]')
        self.botao_finalizar = page.locator('[data-test="finish"]')
        self.confirmacao = page.locator('[data-test="complete-header"]')

    def preencher_dados(self, nome: str, sobrenome: str, cep: str):
        self.nome.fill(nome)
        self.sobrenome.fill(sobrenome)
        self.cep.fill(cep)
        self.botao_continuar.click()

    def cancelar(self):
        self.botao_cancelar.click()

    def finalizar(self):
        self.botao_finalizar.click()
