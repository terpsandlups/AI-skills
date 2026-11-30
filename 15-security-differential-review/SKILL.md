---
name: 15-security-differential-review
description: "Revise diffs, PRs, autenticação, permissões, segredos e riscos de segurança em sistemas autorizados; use antes de releases ou ao investigar regressões de segurança."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Auditoria de segurança de mudanças

## Procedimento

1. Confirme escopo autorizado, commit base e alvo; leia o diff e o contexto de arquitetura e privilégios.
2. Identifique superfícies alteradas: entrada de dados, autorização, autenticação, consultas, arquivos, segredos, dependências e logs.
3. Rastreie possíveis impactos aos consumidores e limites de confiança; valide cada suspeita com evidência de código ou teste seguro local.
4. Classifique achados por impacto, condições de exploração e confiança; proponha correções mínimas e testes defensivos.
5. Revise se a correção reduz o risco sem quebrar fluxos; reporte falsos positivos, cobertura e limitações.

## Pré-requisitos e limites

- Git, código autorizado e scanners locais opcionais (por exemplo, análise de dependências e estática).
- Não teste sistemas terceiros sem autorização; não extraia segredos, não execute exploits reais em produção e não envie código sensível para scanners remotos sem permissão.

## Entrega e validação

Achados com arquivo/linha, impacto, evidência, recomendação e teste; nenhum segredo revelado.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
