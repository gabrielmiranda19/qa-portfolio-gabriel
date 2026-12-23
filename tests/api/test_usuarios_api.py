import pytest
from jsonschema import validate

from api.contratos import USUARIO
from tests.api.conftest import novo_usuario


def test_usuario_cadastrado_pode_ser_consultado(api, usuario_comum):
    resposta = api.buscar_usuario(usuario_comum["_id"])

    assert resposta.status_code == 200
    validate(resposta.json(), USUARIO)
    assert resposta.json() == usuario_comum


def test_nao_cadastra_email_repetido(api, usuario_comum):
    repetido = {**novo_usuario(administrador=False), "email": usuario_comum["email"]}

    resposta = api.criar_usuario(repetido)

    assert resposta.status_code == 400
    assert resposta.json()["message"] == "Este email já está sendo usado"


@pytest.mark.parametrize("campo", ["nome", "email", "password", "administrador"])
def test_campo_obrigatorio_no_cadastro(api, campo):
    usuario = novo_usuario(administrador=False)
    del usuario[campo]

    resposta = api.criar_usuario(usuario)

    assert resposta.status_code == 400
    assert resposta.json() == {campo: f"{campo} é obrigatório"}
