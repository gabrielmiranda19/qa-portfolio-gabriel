import os

import requests


class ServeRest:
    """Cliente da API ServeRest. Só faz as chamadas; quem verifica é o teste."""

    TEMPO_LIMITE = 15

    def __init__(self):
        self.url = os.getenv("SERVEREST_URL", "https://serverest.dev").rstrip("/")
        self.sessao = requests.Session()

    def _chamar(self, metodo: str, rota: str, dados=None, token=None) -> requests.Response:
        cabecalhos = {"Authorization": token} if token else {}
        return self.sessao.request(
            metodo,
            f"{self.url}{rota}",
            json=dados,
            headers=cabecalhos,
            timeout=self.TEMPO_LIMITE,
        )

    def login(self, email: str, senha: str):
        return self._chamar("POST", "/login", {"email": email, "password": senha})

    def criar_usuario(self, usuario: dict):
        return self._chamar("POST", "/usuarios", usuario)

    def buscar_usuario(self, id_usuario: str):
        return self._chamar("GET", f"/usuarios/{id_usuario}")

    def excluir_usuario(self, id_usuario: str):
        return self._chamar("DELETE", f"/usuarios/{id_usuario}")

    def listar_produtos(self):
        return self._chamar("GET", "/produtos")

    def buscar_produto(self, id_produto: str):
        return self._chamar("GET", f"/produtos/{id_produto}")

    def criar_produto(self, produto: dict, token=None):
        return self._chamar("POST", "/produtos", produto, token)

    def excluir_produto(self, id_produto: str, token: str):
        return self._chamar("DELETE", f"/produtos/{id_produto}", token=token)
