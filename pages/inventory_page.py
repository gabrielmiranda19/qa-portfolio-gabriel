from playwright.sync_api import Page


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.locator('[data-test="title"]')
        self.itens = page.locator('[data-test="inventory-item"]')
        self.link_carrinho = page.locator('[data-test="shopping-cart-link"]')
        self.contador_carrinho = page.locator('[data-test="shopping-cart-badge"]')

    def adicionar(self, produto: str):
        item = self.itens.filter(has_text=produto)
        item.get_by_role("button", name="Add to cart").click()

    def abrir_carrinho(self):
        self.link_carrinho.click()
