from uuid import uuid4

import pytest

from api.serverest import ServeRest


def novo_usuario(administrador: bool) -> dict:
    """Dados únicos, para um teste não colidir com outro na API pública."""
    return {
        "nome": "Pessoa de Teste",
        "email": f"qa-{uuid4().hex}@example.com",
        "password": "senha-de-teste",
        "administrador": "true" if administrador else "false",
    }


@pytest.fixture(scope="session")
def api() -> ServeRest:
    return ServeRest()


def _cadastrar(api: ServeRest, administrador: bool):
    usuario = novo_usuario(administrador)
    resposta = api.criar_usuario(usuario)
    assert resposta.status_code == 201, resposta.text
    return {**usuario, "_id": resposta.json()["_id"]}


@pytest.fixture
def usuario_admin(api):
    usuario = _cadastrar(api, administrador=True)
    yield usuario
    api.excluir_usuario(usuario["_id"])


@pytest.fixture
def usuario_comum(api):
    usuario = _cadastrar(api, administrador=False)
    yield usuario
    api.excluir_usuario(usuario["_id"])


@pytest.fixture
def token_admin(api, usuario_admin) -> str:
    return api.login(usuario_admin["email"], usuario_admin["password"]).json()["authorization"]


@pytest.fixture
def token_comum(api, usuario_comum) -> str:
    return api.login(usuario_comum["email"], usuario_comum["password"]).json()["authorization"]


@pytest.fixture
def novo_produto() -> dict:
    return {
        "nome": f"Produto de teste {uuid4().hex}",
        "preco": 150,
        "descricao": "Criado por teste automatizado",
        "quantidade": 3,
    }
