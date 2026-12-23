import pytest
from playwright.sync_api import Page

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from tests.dados import SENHA, USUARIO_PADRAO


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    login = LoginPage(page)
    login.abrir()
    return login


@pytest.fixture
def catalogo(login_page: LoginPage) -> InventoryPage:
    """Entrega o catálogo com o usuário padrão já logado."""
    login_page.entrar(USUARIO_PADRAO, SENHA)
    return InventoryPage(login_page.page)
