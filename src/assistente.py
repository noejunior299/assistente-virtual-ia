"""
Assistente Virtual Financeiro — mecanismo de intenções (Etapas 2–4 do desafio).

Arquitetura propositalmente simples e auditável (somente biblioteca padrão):
  entrada -> normalização (sem acentos/caixa) -> casamento de intenções por
  palavras-chave da base de conhecimento -> resposta.
  Perguntas de simulação de empréstimo são tratadas por um cálculo real
  (tabela Price) executado localmente, não por texto fixo.

A sessão mantém o último tópico (`ultimo_topico`) para responder perguntas
de acompanhamento curtas (ex.: "e a taxa?" depois de falar de empréstimo
retorna para o contexto de tarifas/empréstimo, conforme a palavra-chave).
"""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
KB_PATH = BASE / "knowledge_base.json"


def _sem_acentos(texto: str) -> str:
    return "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    ).lower()


class AssistenteVirtual:
    def __init__(self, kb_path: Path = KB_PATH):
        dados = json.loads(Path(kb_path).read_text(encoding="utf-8"))
        self.intents = dados["intents"]
        self.fallback = dados["fallback"]
        self.ultimo_topico: str | None = None

    # ---------- simulações (cálculo real, demonstrativo) ----------
    @staticmethod
    def simular_emprestimo(valor: float, meses: int, taxa_mensal_percent: float) -> dict:
        """Tabela Price: parcela constante com juros compostos mensais."""
        if valor <= 0 or meses <= 0 or taxa_mensal_percent < 0:
            raise ValueError("valor e meses devem ser positivos e a taxa não pode ser negativa")
        i = taxa_mensal_percent / 100.0
        if i == 0:
            parcela = valor / meses
        else:
            parcela = valor * i / (1 - (1 + i) ** (-meses))
        total = parcela * meses
        return {
            "valor": round(float(valor), 2),
            "meses": int(meses),
            "taxa_mensal_percent": float(taxa_mensal_percent),
            "parcela": round(float(parcela), 2),
            "total_pago": round(float(total), 2),
            "juros_totais": round(float(total - valor), 2),
        }

    def _tentar_simulacao(self, texto_norm: str):
        """Reconhece 'simulacao emprestimo <valor> <meses> <taxa%>'."""
        m = re.search(
            r"simula\w*\s+emprestimo\s+([\d.,]+)\s+(\d+)\s+([\d.,]+)",
            texto_norm,
        )
        if not m:
            return None
        valor = float(m.group(1).replace(".", "").replace(",", ".") if m.group(1).count(".") == 1 and "," in m.group(1) else m.group(1).replace(",", "."))
        meses = int(m.group(2))
        taxa = float(m.group(3).replace(",", "."))
        try:
            sim = self.simular_emprestimo(valor, meses, taxa)
        except ValueError as e:
            return str(e)
        return (
            f"Simulação demonstrativa (tabela Price): valor R$ {sim['valor']:.2f} em "
            f"{sim['meses']}x de R$ {sim['parcela']:.2f} a {sim['taxa_mensal_percent']}% a.m. "
            f"Total pago: R$ {sim['total_pago']:.2f} (juros de R$ {sim['juros_totais']:.2f}). "
            "Valores ilustrativos — o CET real depende da instituição."
        )

    # ---------- roteamento ----------
    def responder(self, pergunta: str) -> dict:
        texto = _sem_acentos(pergunta or "")

        simulacao = self._tentar_simulacao(texto)
        if simulacao is not None:
            self.ultimo_topico = "emprestimo"
            return {"intent": "simulacao_emprestimo", "response": simulacao}

        melhor_intent, melhor_score = None, 0
        for intent in self.intents:
            score = 0
            for kw in intent["keywords"]:
                kw_norm = _sem_acentos(kw)
                if kw_norm in texto:
                    # palavras/frases mais longas valem mais (ex.: "bloquear cartao",
                    # "cartao clonado"); desempata casos como "obrigado pela ajuda"
                    # (despedida) e "meu cartao foi clonado" (seguranca).
                    score += len(kw_norm)
            if score > melhor_score:
                melhor_intent, melhor_score = intent, score

        if melhor_intent is None:
            # acompanhamento curto sem palavra-chave própria: mantém o tópico
            if self.ultimo_topico and len(texto.split()) <= 6:
                for intent in self.intents:
                    if intent["id"] == self.ultimo_topico:
                        return {"intent": intent["id"], "response": intent["response"]}
            return {"intent": "fallback", "response": self.fallback}

        self.ultimo_topico = melhor_intent["id"]
        return {"intent": melhor_intent["id"], "response": melhor_intent["response"]}

    def perguntar(self, pergunta: str) -> str:
        return self.responder(pergunta)["response"]


def criar_assistente() -> AssistenteVirtual:
    return AssistenteVirtual()
