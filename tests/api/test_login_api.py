def test_login_valido_devolve_token(api, usuario_comum):
    resposta = api.login(usuario_comum["email"], usuario_comum["password"])

    assert resposta.status_code == 200
    assert resposta.json()["message"] == "Login realizado com sucesso"
    assert resposta.json()["authorization"].startswith("Bearer ")


def test_login_com_senha_errada_e_recusado(api, usuario_comum):
    resposta = api.login(usuario_comum["email"], "senha-errada")

    assert resposta.status_code == 401
    assert resposta.json() == {"message": "Email e/ou senha inválidos"}
