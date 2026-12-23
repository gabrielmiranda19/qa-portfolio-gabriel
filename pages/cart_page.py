from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.itens = page.locator('[data-test="inventory-item"]')
        self.nomes_itens = page.locator('[data-test="inventory-item-name"]')
        self.botao_checkout = page.locator('[data-test="checkout"]')

    def remover(self, produto: str):
        item = self.itens.filter(has_text=produto)
        item.get_by_role("button", name="Remove").click()

    def ir_para_checkout(self):
        self.botao_checkout.click()
