# Etapa 1 — Documentação do Agente

**Nome:** Assistente Virtual Financeiro
**Tipo:** assistente conversacional de relacionamento financeiro (banco digital),
implementado em Python puro (biblioteca padrão), sem chamadas a APIs externas.

## Persona e tom

Cordial, objetivo e didático, em português brasileiro. Explica termos
financeiros sem jargão desnecessário e nunca se apresenta como humano.
O prompt de sistema completo está em `prompts/system_prompt.txt`.

## Objetivos

1. Tirar dúvidas frequentes de clientes (conta, Pix, cartão, tarifas,
   investimentos simples, segurança) com respostas padronizadas e seguras.
2. Fazer **simulações demonstrativas** de empréstimo (tabela Price) com os
   números informados pelo usuário.
3. Reduzir atendimento repetitivo e orientar para os canais oficiais quando
   o tema exige dados pessoais ou ação transacional.

## Escopo

| Dentro do escopo | Fora do escopo |
|---|---|
| Como consultar saldo/extrato (explicação do passo a passo) | Acessar a conta real do usuário |
| Como usar o Pix e conferir dados antes de confirmar | Executar Pix/transferências/pagamentos |
| Bloqueio de cartão perdido/roubado, fatura e limite (conceitos) | Pedir senha, código ou número completo do cartão |
| Simulação de empréstimo com cálculo local transparente | Recomendar produto específico ou garantir rentabilidade |
| Conceitos de renda fixa e reserva de emergência | Análise de perfil de investidor personalizada |
| Sinais de golpe e como agir | Resolver fraudes/estornos reais |

## Base de conhecimento (Etapa 2)

`knowledge_base.json` — 12 intenções com palavras-gatilho e respostas
curadas (saudação, saldo, Pix, cartão, empréstimo, investimento, tarifas,
segurança, abertura de conta, atendimento, ajuda, despedida), revisadas
para não induzir nenhuma ação perigosa nem prometer resultados financeiros.

## Prompts (Etapa 3)

`prompts/system_prompt.txt` define identidade, escopo permitido, limites de
segurança (nunca pedir credenciais, nunca afirmar acesso à conta) e formato
(respostas curtas, admitir quando não souber). O motor em
`src/assistente.py` espelha essas regras: fallback explícito para fora de
escopo e simulações apenas demonstrativas.

## Aplicação funcional (Etapa 4)

`src/main.py` (CLI interativa e modo `--pergunta`) + `src/assistente.py`
(normalização sem acentos, casamento de intenções com pontuação por
palavras-chave, contexto de tópico da sessão e cálculo Price real).

## Avaliação (Etapa 5)

`avaliacao/perguntas_avaliacao.csv` (20 perguntas rotuladas) +
`src/evaluacao.py` → `avaliacao/resultados.csv` com acurácia geral e por
intenção. Testes automatizados em `tests/test_assistente.py` (`unittest`).

## Riscos e cuidados

- **Alucinação/invenção:** mitigado pelo fallback (“não sei, procure o canal
  oficial”) em vez de respostas improvisadas.
- **Segurança:** nenhuma credencial é solicitada; temas de golpe priorizam
  a orientação de bloqueio imediato.
- **Limitação do motor por regras:** sinônimos não previstos caem no
  fallback — evolução natural é plugar um LLM atrás da mesma base/prompt,
  mantendo as regras de segurança.
