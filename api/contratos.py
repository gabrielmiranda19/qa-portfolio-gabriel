"""Contratos (JSON Schema) das respostas usadas nos testes."""

USUARIO = {
    "type": "object",
    "required": ["nome", "email", "password", "administrador", "_id"],
    "properties": {
        "nome": {"type": "string"},
        "email": {"type": "string"},
        "password": {"type": "string"},
        "administrador": {"enum": ["true", "false"]},
        "_id": {"type": "string", "minLength": 1},
    },
}

PRODUTO = {
    "type": "object",
    "required": ["nome", "preco", "descricao", "quantidade", "_id"],
    "properties": {
        "nome": {"type": "string"},
        "preco": {"type": "integer"},
        "descricao": {"type": "string"},
        "quantidade": {"type": "integer"},
        "_id": {"type": "string", "minLength": 1},
    },
}

LISTA_DE_PRODUTOS = {
    "type": "object",
    "required": ["quantidade", "produtos"],
    "properties": {
        "quantidade": {"type": "integer", "minimum": 0},
        "produtos": {"type": "array", "items": PRODUTO},
    },
}
