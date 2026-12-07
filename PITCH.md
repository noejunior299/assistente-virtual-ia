# Pitch — Assistente Virtual Financeiro (Etapa 6)

## Pitch de 2 minutos (roteiro falado)

> "Imagine um cliente que perdeu o cartão às 22h de sábado. Ele não precisa
> esperar a agência abrir: nosso Assistente Virtual Financeiro responde na
> hora, com linguagem simples, e orienta o bloqueio pelo canal oficial.
>
> Ele foi desenhado em camadas auditáveis: primeiro, a documentação do agente
> — persona, escopo e, principalmente, limites de segurança, como nunca pedir
> senha. Depois, uma base de conhecimento curada com doze intenções:
> conta, Pix, cartão, empréstimo, investimentos, tarifas e anti-golpe.
> Os prompts fixam tom e regras; a aplicação roda em Python puro, sem
> depender de API paga, e já faz uma coisa que FAQ estático não faz:
> **simula um empréstimo de verdade**, com tabela Price.
>
> Na avaliação, rodamos vinte perguntas rotuladas e medimos a acurácia por
> intenção — os números estão no repositório, junto com testes automatizados.
> E quando ele não sabe, ele admite e direciona ao canal oficial, em vez de
> inventar. É esse equilíbrio entre utilidade e segurança que entrega uma
> experiência financeira confiável — e pronta para evoluir com um LLM atrás
> da mesma base, sem perder as regras."

## Roteiro de demonstração (3 minutos)

```bash
# 1) Conversa guiada
python src/main.py
#  dentro do chat, digite em sequência:
#   ola
#   como faço um pix usando minha chave?
#   perdi meu cartao, o que devo fazer?
#   simulacao emprestimo 10000 12 1.5
#   recebi uma mensagem pedindo minha senha, é golpe?
#   sair

# 2) Uma pergunta direta (sem entrar no loop)
python src/main.py --pergunta "qual a capital da França?"   # -> fallback honesto

# 3) Testes + avaliação
python -m unittest discover -s tests -v
python src/evaluacao.py
```

## Frase de encerramento

> "Não é um chatbot que decora respostas: é um agente documentado,
> avaliado e limitado por regras de segurança — exatamente o que
> relacionamento financeiro exige."
