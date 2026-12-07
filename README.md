# Assistente Virtual Financeiro — IA Aplicada ao Relacionamento Bancário

Desafio final do bootcamp **Accenture — Python para Análise e Automação
de Dados** (DIO): _Construa seu Assistente Virtual com Inteligência Artificial_.

Um assistente conversacional em **Python puro (somente biblioteca padrão)**
para dúvidas de relacionamento financeiro: conta digital, Pix, cartão,
simulação de empréstimo, investimentos simples, tarifas, abertura de conta
e segurança contra golpes — com documentação do agente, base de
conhecimento curada, prompts com regras de segurança, aplicação funcional,
avaliação medida e pitch.

## Etapas do desafio × onde estão no repo

| Etapa | Artefato |
|---|---|
| 1. Documentação do agente | [`docs/AGENTE.md`](docs/AGENTE.md) — persona, escopo, limites de segurança |
| 2. Base de conhecimento | [`knowledge_base.json`](knowledge_base.json) — 12 intenções curadas |
| 3. Prompts do agente | [`prompts/system_prompt.txt`](prompts/system_prompt.txt) |
| 4. Aplicação funcional | [`src/main.py`](src/main.py) (CLI) + [`src/assistente.py`](src/assistente.py) (motor + simulação Price) |
| 5. Avaliação e métricas | [`src/evaluacao.py`](src/evaluacao.py) + [`avaliacao/`](avaliacao/) — **acurácia de 95% (19/20)** no conjunto rotulado |
| 6. Pitch e entrega | [`PITCH.md`](PITCH.md) — roteiro falado de 2 min + demo em 3 comandos |

## Como executar

Sem dependências externas (só Python 3.10+):

```bash
# conversa interativa
python src/main.py

# uma pergunta direta
python src/main.py --pergunta "como bloqueia meu cartão perdido?"
python src/main.py --pergunta "simulacao emprestimo 10000 12 1.5"

# testes e avaliação
python -m unittest discover -s tests -v
python src/evaluacao.py
```

Exemplo de simulação (tabela Price, calculada pelo motor):

```
Simulação demonstrativa (tabela Price): valor R$ 10000.00 em 12x de
R$ 916.80 a 1.5% a.m. Total pago: R$ 11001.60 (juros de R$ 1001.60).
Valores ilustrativos — o CET real depende da instituição.
```

## Avaliação (resultados reais desta execução)

- **Testes automatizados:** 9 testes `unittest` — todos passando
  (intenções, simulação Price com valor conhecido, rejeição de valores
  inválidos, fallback e contexto de sessão).
- **Conjunto rotulado:** 20 perguntas em `avaliacao/perguntas_avaliacao.csv`
  → **19/20 corretas (95%)**, detalhes em `avaliacao/resultados.csv`.
  O único erro é um caso genuinamente ambíguo do conjunto:
  “meu cartão foi clonado” (rotulado como *seguranca*, respondido como
  *cartao* — a resposta de bloqueio imediato é adequada nos dois casos).

## Decisões de design e limitações honestas

- **Sem LLM/API paga:** o motor é de regras (normalização sem acentos +
  pontuação por palavras-chave da base). É auditável, determinístico e roda
  offline — ao custo de não entender paráfrases fora das palavras-gatilho
  (nesses casos, fallback explícito para o canal oficial).
- **Segurança primeiro:** o prompt e a base proíbem pedir credenciais,
  afirmar acesso à conta ou executar transações; simulações são rotuladas
  como demonstrativas com o alerta do CET.
- **Evolução natural:** plugar um LLM (ex.: via API) mantendo prompt,
  base de conhecimento e regras de segurança como camadas de guarda.

## Estrutura

```
knowledge_base.json        base de conhecimento (Etapa 2)
prompts/system_prompt.txt  prompt de sistema (Etapa 3)
docs/AGENTE.md             documentação do agente (Etapa 1)
PITCH.md                   pitch + roteiro de demonstração (Etapa 6)
src/assistente.py          motor de intenções + simulação Price (Etapa 4)
src/main.py                CLI interativa / --pergunta
src/evaluacao.py           avaliação rotulada (Etapa 5)
avaliacao/                 perguntas rotuladas + resultados.csv da execução
tests/test_assistente.py   9 testes unittest
```

Desafio final do bootcamp Accenture — Python para Análise e Automação de
Dados (DIO), 2026.
