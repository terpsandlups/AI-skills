---
name: 14-spec-driven-development
description: "Estruture funcionalidades e projetos complexos em especificação, plano, tarefas e critérios de aceite antes de implementar; use em novas features, MVPs e mudanças com múltiplos módulos."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Especificação antes de codificar

## Procedimento

1. Descreva problema, usuários, objetivos, fora de escopo, requisitos funcionais e não funcionais; sinalize suposições.
2. Crie critérios de aceite observáveis e cenários de uso; resolva ambiguidades que mudam arquitetura ou dados.
3. Inspecione o projeto atual; proponha arquitetura, modelo de dados, interfaces e alternativas com trade-offs.
4. Divida o plano em tarefas pequenas com dependências, testes e entregáveis; implemente incrementalmente quando solicitado, evitando expandir escopo.
5. Valide cada requisito contra testes e evidências; registre alterações da especificação e pendências.

## Pré-requisitos e limites

- Acesso ao projeto ou informações de negócio; ferramentas de teste da stack existente.
- Não trate a especificação como autorização para deploy, migração destrutiva ou alterações externas.

## Entrega e validação

Spec, plano e tarefas rastreáveis; critérios de aceite claros; fontes e limitações das APIs documentadas.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
