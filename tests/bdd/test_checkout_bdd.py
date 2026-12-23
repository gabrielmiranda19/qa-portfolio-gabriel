"""Liga cada frase de features/checkout.feature a uma ação ou verificação."""

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage

DADOS_DE_ENTREGA = {"nome": "Maria", "sobrenome": "Silva", "cep": "25950-000"}

scenarios("features/checkout.feature")


@pytest.fixture
def carrinho(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@given("que entrei na loja", target_fixture="loja")
def entrar_na_loja(catalogo: InventoryPage) -> InventoryPage:
    return catalogo


@given(parsers.parse('que coloquei "{produto}" no carrinho'))
def colocar_no_carrinho(loja: InventoryPage, produto: str):
    loja.adicionar(produto)


@given("que comecei a finalizar a compra")
def comecar_a_finalizar(loja: InventoryPage, carrinho: CartPage):
    loja.abrir_carrinho()
    carrinho.ir_para_checkout()


@when("informo todos os dados de entrega")
def informar_todos_os_dados(checkout: CheckoutPage):
    checkout.preencher_dados(**DADOS_DE_ENTREGA)


@when(parsers.parse('informo os dados de entrega sem "{campo}"'))
def informar_dados_sem_um_campo(checkout: CheckoutPage, campo: str):
    assert campo in DADOS_DE_ENTREGA, f"Campo desconhecido no cenário: {campo}"
    checkout.preencher_dados(**{**DADOS_DE_ENTREGA, campo: ""})


@when("confirmo o pedido")
def confirmar_pedido(checkout: CheckoutPage):
    checkout.finalizar()


@when("cancelo a compra")
def cancelar_compra(checkout: CheckoutPage):
    checkout.cancelar()


@then(parsers.parse('vejo a mensagem "{mensagem}"'))
def ver_mensagem(checkout: CheckoutPage, mensagem: str):
    expect(checkout.confirmacao).to_have_text(mensagem)


@then("o carrinho fica vazio")
def carrinho_vazio(loja: InventoryPage):
    expect(loja.contador_carrinho).to_have_count(0)


@then(parsers.parse('vejo o erro "{mensagem}"'))
def ver_erro(checkout: CheckoutPage, mensagem: str):
    expect(checkout.mensagem_erro).to_have_text(mensagem)


@then(parsers.parse('o carrinho continua com "{produto}"'))
def carrinho_continua_com(carrinho: CartPage, produto: str):
    expect(carrinho.nomes_itens).to_have_text([produto])
