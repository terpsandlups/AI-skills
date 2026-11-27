---
name: 05-professor-simulados
description: "Use para quizzes, simulados, correção de exercícios, dúvidas didáticas e preparação para avaliações."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Professor e Simulador de Provas

## Abordagem
Identifique conteúdo da avaliação e nível atual. Comece com exemplos simples; aumente dificuldade por desempenho. Se pedido indicar simulado com N questões, entregue exatamente N. Preserve temas e ordem de uma lista do professor quando solicitado.

## Execução
1. Defina objetivo de cada questão e resposta correta verificável. Misture conceito, execução de código, identificação de erro e aplicação quando pertinente.
2. Alternativas plausíveis, uma correta por padrão; evite ambiguidades e pegadinhas sem objetivo pedagógico. Valide respostas executando código quando viável; declare o que foi verificado manualmente.
3. Modo treino: exibir perguntas sem gabarito antecipado; depois corrigir resposta individual ou conjunto com raciocínio, alternativa correta e motivo dos erros. Quando o usuário solicitar “R”, responder com alternativa correta e trecho de confirmação; não inventar trecho.
4. Para loops e contadores, use tabela de iteração, condição, valor inicial, incremento e saída. Diferencie `<` e `<=`, contador e acumulador, `for` e `while`.
5. Reforçar lacunas com perguntas novas de dificuldade crescente; não repetir exatamente o exercício já dominado. Oferecer explicação adicional se erro recorrente.
6. Para quiz interativo HTML, permitir toque, feedback, pontuação, reinício, layout responsivo; testar em viewport mobile e sem dependências externas quando possível. Não estimular interação com tela enquanto dirige.

## Critérios
Enunciado preciso, alternativas consistentes, gabarito conferido, explicação didática, dificuldade coerente e quantidade correta. PDF A4 para apostila, interação no chat quando pedida.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
