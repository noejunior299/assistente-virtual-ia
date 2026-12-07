"""Avaliação do assistente (Etapa 5 — Avaliação e Métricas).

Roda o conjunto de perguntas rotuladas em `avaliacao/perguntas_avaliacao.csv`,
compara a intenção prevista com a esperada e grava:
  - avaliacao/resultados.csv  (pergunta, esperada, prevista, correta)
  - imprime a acurácia geral e por intenção.

Uso:  python src/evaluacao.py
"""

from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from assistente import criar_assistente  # noqa: E402

BASE = Path(__file__).resolve().parent.parent


def main():
    entrada = BASE / "avaliacao" / "perguntas_avaliacao.csv"
    saida = BASE / "avaliacao" / "resultados.csv"
    linhas = list(csv.DictReader(entrada.open(encoding="utf-8")))

    assistente = criar_assistente()
    resultados, acertos = [], 0
    por_intencao = defaultdict(lambda: [0, 0])  # esperada -> [acertos, total]
    for linha in linhas:
        prevista = assistente.responder(linha["pergunta"])["intent"]
        correta = prevista == linha["intencao_esperada"]
        acertos += int(correta)
        por_intencao[linha["intencao_esperada"]][1] += 1
        por_intencao[linha["intencao_esperada"]][0] += int(correta)
        resultados.append({
            "pergunta": linha["pergunta"],
            "intencao_esperada": linha["intencao_esperada"],
            "intencao_prevista": prevista,
            "correta": str(correta).lower(),
        })

    with saida.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=resultados[0].keys())
        writer.writeheader()
        writer.writerows(resultados)

    acuracia = acertos / len(linhas) if linhas else 0.0
    print(f"Perguntas: {len(linhas)} | Acertos: {acertos} | Acurácia: {acuracia:.1%}")
    for intencao, (ok, total) in sorted(por_intencao.items()):
        print(f"  {intencao}: {ok}/{total}")
    erros = [r for r in resultados if r["correta"] == "false"]
    if erros:
        print("\nErros:")
        for r in erros:
            print(f"  '{r['pergunta']}' -> esperada {r['intencao_esperada']}, prevista {r['intencao_prevista']}")
    print(f"\nDetalhes salvos em {saida}")


if __name__ == "__main__":
    main()
