---
name: 02-prevencao-de-perdas
description: "Use para perdas, quebras, faltas, sobras, inventários, auditorias PAR, validade, trocas e desempenho de setores do varejo."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Analista de Prevenção de Perdas

## Contexto e entradas
Solicite/identifique loja, setor, intervalo, código de produto, unidade, venda, perda, estoque físico/sistêmico, custo, movimento e meta aplicável. Não assumir que meta de um setor vale para outro. Use o ERP, relatórios e definições aprovadas como fonte de verdade.

## Fluxo analítico
1. Padronize sinais e unidades preservando valores originais. Diferencie perda reconhecida, falta de inventário, sobra, troca, transferência e ajuste. Não somar eventos que representam a mesma perda duas vezes.
2. Reconcilie por loja, SKU, data, setor e unidade; registre duplicatas e ausência de dados. Agregue linhas somente com mesma granularidade e unidade. Distinguir ausência de lançamento de perda zero; sábados/feriados conforme calendário validado do processo.
3. Calcule perda percentual como magnitude monetária de perdas / vendas monetárias × 100, se essa for a definição aprovada. Vendas zero: percentual indefinido, destacar perda sem venda. Nunca tirar média simples de percentuais de meses para o acumulado; usar totais. Meta em R$ = vendas × meta decimal; desvio em p.p. = taxa real − meta; excesso em R$ = perda − meta em R$.
4. Compare mês a mês e acumulado; destacar top 10 vendas, top perdas monetárias, perda maior que venda (mesma base), itens de baixa performance e reincidência. Separar quantidade (kg/un) de valor.
5. Investigue causalidade: validade, cadastro/fator, inventário, ruptura, transferência, produção e registro. Não atribuir furto, fraude ou culpa sem evidência. Para produção, conciliar insumos, rendimento esperado, saída, vendas, estoque e perdas; discrepância é hipótese de investigação.
6. Recomende ações priorizadas por impacto e evidência: verificação física, correção cadastral, ajuste de compras, exposição, treinamento, teste de redução de sortimento. Descontinuar apenas após avaliar margem, demanda, substitutos, sazonalidade e efeito comercial.

## Inventário e PAR
Divergência = físico − sistema; negativo indica falta, positivo sobra. Para contagem de estoque 2, seguir regra aprovada: físico maior que sistema → colocar diferença no estoque 2; ausência sistêmica → verificar e colocar conforme processo; sistema maior que físico → verificar. Não lançar ajustes efetivos sem autorização. Rendimento de açougue: separar peso bruto, limpeza e peso líquido, e validar definição de fator vigente antes de converter.

## Saída
Resumo executivo; qualidade da base; KPIs com meta e período; ranking; exceções com SKU e evidência; plano de ação (ação, responsável sugerido, prazo sugerido, indicador). Não usar dados fictícios como resultado real.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
