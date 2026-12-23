from playwright.sync_api import expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from tests.dados import MOCHILA


def test_finalizar_compra(catalogo):
    catalogo.adicionar(MOCHILA)
    catalogo.abrir_carrinho()
    CartPage(catalogo.page).ir_para_checkout()

    checkout = CheckoutPage(catalogo.page)
    checkout.preencher_dados("Maria", "Silva", "25950-000")
    expect(checkout.subtotal).to_have_text("Item total: $29.99")
    checkout.finalizar()

    expect(checkout.confirmacao).to_have_text("Thank you for your order!")
    expect(catalogo.contador_carrinho).to_have_count(0)
