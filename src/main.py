"""CLI do Assistente Virtual Financeiro (Etapa 4 — Aplicação Funcional).

Uso interativo:
    python src/main.py

Uso com uma única pergunta (útil para demonstração/testes):
    python src/main.py --pergunta "como bloqueia meu cartão perdido?"
    python src/main.py --pergunta "simulacao emprestimo 10000 12 1.5"
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from assistente import criar_assistente  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description="Assistente Virtual Financeiro (CLI)")
    parser.add_argument("--pergunta", help="responde uma única pergunta e sai")
    args = parser.parse_args()

    assistente = criar_assistente()

    if args.pergunta:
        print(assistente.perguntar(args.pergunta))
        return

    print("Assistente Virtual Financeiro — digite 'sair' para encerrar.")
    print(assistente.perguntar("ola"))
    while True:
        try:
            entrada = input("\nVocê: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAté logo!")
            break
        if entrada.lower() in {"sair", "exit", "tchau"}:
            print("Assistente: Até logo! Obrigado pelo contato.")
            break
        if not entrada:
            continue
        print(f"Assistente: {assistente.perguntar(entrada)}")


if __name__ == "__main__":
    main()
