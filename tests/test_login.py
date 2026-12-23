import re

from playwright.sync_api import expect

from pages.inventory_page import InventoryPage
from tests.dados import SENHA, USUARIO_BLOQUEADO, USUARIO_PADRAO


def test_login_valido_abre_o_catalogo(login_page):
    login_page.entrar(USUARIO_PADRAO, SENHA)

    expect(login_page.page).to_have_url(re.compile(r"/inventory\.html$"))
    expect(InventoryPage(login_page.page).titulo).to_have_text("Products")


def test_usuario_bloqueado_ve_mensagem_de_erro(login_page):
    login_page.entrar(USUARIO_BLOQUEADO, SENHA)

    expect(login_page.mensagem_erro).to_contain_text("this user has been locked out")
    expect(login_page.page).to_have_url(login_page.URL)
