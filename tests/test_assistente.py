"""Testes automatizados do Assistente Virtual Financeiro (unittest, stdlib)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from assistente import AssistenteVirtual  # noqa: E402


class TestAssistenteVirtual(unittest.TestCase):
    def setUp(self):
        self.assistente = AssistenteVirtual()

    def test_saudacao(self):
        r = self.assistente.responder("Olá, bom dia!")
        self.assertEqual(r["intent"], "saudacao")

    def test_pix(self):
        r = self.assistente.responder("Como faço um Pix usando minha chave?")
        self.assertEqual(r["intent"], "pix")

    def test_cartao_perdido_bloquear(self):
        r = self.assistente.responder("Perdi meu cartão, preciso bloquear")
        self.assertEqual(r["intent"], "cartao")
        self.assertIn("Bloquear", r["response"])

    def test_simulacao_emprestimo_price(self):
        # Tabela Price: 10000 em 12x a 1,5% a.m. -> parcela ~916,80
        r = self.assistente.responder("simulacao emprestimo 10000 12 1.5")
        self.assertEqual(r["intent"], "simulacao_emprestimo")
        self.assertIn("916", r["response"])

    def test_simulacao_direta_valores_conhecidos(self):
        sim = AssistenteVirtual.simular_emprestimo(10000, 12, 1.5)
        self.assertAlmostEqual(sim["parcela"], 916.80, places=2)

    def test_simulacao_rejeita_valores_invalidos(self):
        with self.assertRaises(ValueError):
            AssistenteVirtual.simular_emprestimo(0, 12, 1.5)
        with self.assertRaises(ValueError):
            AssistenteVirtual.simular_emprestimo(1000, 0, 1.5)

    def test_seguranca_golpe(self):
        r = self.assistente.responder("Recebi mensagem pedindo minha senha, é golpe?")
        self.assertEqual(r["intent"], "seguranca")

    def test_fallback_para_fora_de_escopo(self):
        r = self.assistente.responder("Qual é a capital da França?")
        self.assertEqual(r["intent"], "fallback")

    def test_contexto_mantem_topico(self):
        self.assistente.responder("quero um emprestimo pessoal")
        # pergunta curta de acompanhamento, sem palavra-chave própria
        r = self.assistente.responder("e a taxa?")
        self.assertIn(r["intent"], {"emprestimo", "tarifas"})


if __name__ == "__main__":
    unittest.main()
