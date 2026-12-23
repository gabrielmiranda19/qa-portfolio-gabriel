from playwright.sync_api import expect

from pages.cart_page import CartPage
from tests.dados import LANTERNA, MOCHILA


def test_adicionar_dois_itens_ao_carrinho(catalogo):
    catalogo.adicionar(MOCHILA)
    catalogo.adicionar(LANTERNA)

    expect(catalogo.contador_carrinho).to_have_text("2")
    catalogo.abrir_carrinho()
    expect(CartPage(catalogo.page).nomes_itens).to_have_text([MOCHILA, LANTERNA])


def test_remover_item_do_carrinho(catalogo):
    catalogo.adicionar(MOCHILA)
    catalogo.adicionar(LANTERNA)
    catalogo.abrir_carrinho()

    carrinho = CartPage(catalogo.page)
    carrinho.remover(MOCHILA)

    expect(carrinho.nomes_itens).to_have_text([LANTERNA])
    expect(catalogo.contador_carrinho).to_have_text("1")
