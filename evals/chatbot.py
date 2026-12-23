"""Monta as mensagens enviadas ao modelo para cada versão do prompt."""

from pathlib import Path

PASTA = Path(__file__).parent / "prompts"


def _ler(arquivo: str) -> str:
    return (PASTA / arquivo).read_text(encoding="utf-8").strip()


def _montar(versao: str, mensagem: str) -> list[dict]:
    sistema = "\n\n".join([_ler(versao), _ler("dados-da-clinica.md"), _ler("formato.md")])
    return [
        {"role": "system", "content": sistema},
        {"role": "user", "content": mensagem},
    ]


def prompt_v1(context: dict) -> list[dict]:
    return _montar("v1.md", context["vars"]["mensagem"])


def prompt_v2(context: dict) -> list[dict]:
    return _montar("v2.md", context["vars"]["mensagem"])
