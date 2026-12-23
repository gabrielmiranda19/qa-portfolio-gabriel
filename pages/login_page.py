from playwright.sync_api import Page


class LoginPage:
    URL = "https://www.saucedemo.com/"

    def __init__(self, page: Page):
        self.page = page
        self.usuario = page.locator('[data-test="username"]')
        self.senha = page.locator('[data-test="password"]')
        self.botao_entrar = page.locator('[data-test="login-button"]')
        self.mensagem_erro = page.locator('[data-test="error"]')

    def abrir(self):
        self.page.goto(self.URL)

    def entrar(self, usuario: str, senha: str):
        self.usuario.fill(usuario)
        self.senha.fill(senha)
        self.botao_entrar.click()
