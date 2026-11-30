---
name: 19-skill-creator-evals
description: "Crie, teste e refine Agent Skills com casos de avaliação e comparação; use quando uma rotina recorrente merecer virar skill ou uma skill existente tiver falhas."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Criação e avaliação de skills

## Procedimento

1. Defina a tarefa recorrente, gatilhos positivos/negativos, entradas, saídas e critérios objetivos; confirme se uma skill é melhor do que um script ou simples instrução.
2. Escreva SKILL.md com frontmatter name/description, instruções concisas, limites e referências sob demanda. Use scripts apenas para operações determinísticas.
3. Crie pelo menos três casos: normal, adverso e não aplicável; compare respostas com e sem a skill no mesmo ambiente e dados.
4. Avalie sucesso, evidência, tempo e custo quando disponíveis; corrija gatilhos e passos que não ajudaram e repita.
5. Versione, mantenha atribuição e registre resultados reais. Diferencie validação estrutural de avaliação comportamental.

## Pré-requisitos e limites

- Agente compatível, casos de teste e mecanismo de avaliação; Python opcional.
- Não copie skills de terceiros sem verificar licença; não instale scripts desconhecidos sem revisar; não afirme ganho de desempenho sem medir.

## Entrega e validação

Frontmatter válido, casos com critérios verificáveis, benchmark real ou explicitamente pendente, changelog e fontes.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
