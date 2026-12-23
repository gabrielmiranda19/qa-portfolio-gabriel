from jsonschema import validate

from api.contratos import LISTA_DE_PRODUTOS, PRODUTO


def test_lista_de_produtos_segue_o_contrato(api):
    resposta = api.listar_produtos()

    assert resposta.status_code == 200
    validate(resposta.json(), LISTA_DE_PRODUTOS)


def test_administrador_cadastra_produto(api, token_admin, novo_produto):
    criacao = api.criar_produto(novo_produto, token_admin)
    assert criacao.status_code == 201, criacao.text
    id_produto = criacao.json()["_id"]

    try:
        consulta = api.buscar_produto(id_produto)
        assert consulta.status_code == 200
        validate(consulta.json(), PRODUTO)
        assert consulta.json() == {**novo_produto, "_id": id_produto}
    finally:
        api.excluir_produto(id_produto, token_admin)


def test_nao_cadastra_produto_sem_token(api, novo_produto):
    resposta = api.criar_produto(novo_produto)

    assert resposta.status_code == 401


def test_usuario_comum_nao_cadastra_produto(api, token_comum, novo_produto):
    resposta = api.criar_produto(novo_produto, token_comum)

    assert resposta.status_code == 403
    assert resposta.json()["message"] == "Rota exclusiva para administradores"


def test_nao_cadastra_produto_com_preco_negativo(api, token_admin, novo_produto):
    resposta = api.criar_produto({**novo_produto, "preco": -1}, token_admin)

    assert resposta.status_code == 400
    assert resposta.json() == {"preco": "preco deve ser um número positivo"}
