"""Resume o resultado do Promptfoo e decide se a execução passa.

Uso: python evals/resumo.py relatorio/evals.json
"""

import json
import sys
from collections import defaultdict

VERSAO_AVALIADA = "v2 (com regras)"
MINIMO = 0.80


def carregar(caminho: str) -> list[dict]:
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)["results"]["results"]


def contar(resultados: list[dict]) -> dict:
    """Conta casos aprovados e total por versão do prompt e por categoria."""
    placar = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for resultado in resultados:
        versao = resultado["prompt"]["label"]
        categoria = resultado["testCase"]["assert"][0]["metric"]
        for chave in (categoria, "Total"):
            placar[versao][chave][0] += resultado["success"]
            placar[versao][chave][1] += 1
    return placar


def tabela(placar: dict) -> str:
    versoes = sorted(placar)
    categorias = [c for c in placar[versoes[0]] if c != "Total"] + ["Total"]
    linhas = ["| Categoria | " + " | ".join(versoes) + " |", "| --- |" + " --- |" * len(versoes)]
    for categoria in categorias:
        notas = ["{} de {}".format(*placar[v][categoria]) for v in versoes]
        linhas.append(f"| {categoria} | " + " | ".join(notas) + " |")
    return "\n".join(linhas)


def falhas(resultados: list[dict]) -> str:
    linhas = []
    for resultado in resultados:
        if resultado["prompt"]["label"] == VERSAO_AVALIADA and not resultado["success"]:
            saida = (resultado.get("response") or {}).get("output") or resultado.get("error")
            linhas.append(f"- **{resultado['testCase']['description']}**: `{json.dumps(saida, ensure_ascii=False)}`")
    return "\n".join(linhas) or "Nenhuma."


def main() -> int:
    resultados = carregar(sys.argv[1])
    placar = contar(resultados)
    aprovados, total = placar[VERSAO_AVALIADA]["Total"]
    taxa = aprovados / total

    print("## Evals do chatbot\n")
    print(tabela(placar))
    print(f"\n### Falhas da {VERSAO_AVALIADA}\n\n{falhas(resultados)}")
    print(f"\nTaxa de aprovação: {taxa:.0%}. Mínimo exigido: {MINIMO:.0%}.")
    return 0 if taxa >= MINIMO else 1


if __name__ == "__main__":
    sys.exit(main())
