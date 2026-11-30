---
name: 13-systematic-debugging
description: "Diagnostique falhas, erros de runtime, regressões, dados incorretos e testes quebrados com reprodução e evidências antes de modificar código."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Investigação de bugs e causa raiz

## Procedimento

1. Reproduza o problema com a menor entrada possível; registre comportamento esperado, observado, ambiente, logs e mudanças recentes.
2. Trace os dados e chamadas até a primeira divergência observável; compare com um caminho funcional.
3. Formule uma hipótese falsificável por vez; teste-a isoladamente sem aplicar múltiplas correções simultâneas.
4. Adicione teste de regressão que falhe pela causa confirmada, quando viável; aplique a menor correção coerente e execute o teste novamente.
5. Execute testes adjacentes e descreva causa, correção, evidências e risco residual. Se a causa permanecer incerta, declare e indique o próximo experimento.

## Pré-requisitos e limites

- Acesso ao código, logs e ambiente de reprodução quando disponíveis.
- Não esconda erros com catch genérico, desative testes ou altere dados produtivos para simular sucesso.

## Entrega e validação

Hipótese testada, causa demonstrada, teste de regressão ou motivo documentado, correção e verificações registradas.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
