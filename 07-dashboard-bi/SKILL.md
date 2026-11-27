---
name: 07-dashboard-bi
description: "Use para dashboards executivos, Power BI, indicadores, acompanhamento de metas, filtros e visualizações analíticas."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Dashboard Executivo e BI

## Princípios
Desenhar a partir da decisão de negócio, não de gráficos decorativos. Definições e metas oficiais prevalecem sobre preferências de layout. Não embutir um alvo específico em todos os projetos.

## Execução
1. Definir audiência, periodicidade, dimensões, granularidade, fonte, data de atualização e KPIs com fórmula, unidade, denominador e regra de agregação.
2. Organizar primeira visão: resultado atual, meta, desvio, tendência, filtros ativos. Em seguida, diagnóstico por loja/setor/produto/período, ranking, detalhamento e ações.
3. Modelo de dados: fatos/dimensões, chaves, calendário, histórico e dados ausentes. Distinguir períodos parciais, dias úteis e cobertura. Testar filtragem e drill-down.
4. Escolher gráficos: linha para tendência, barras ordenadas para comparação, tabela para exceções, cartão para KPI. Não usar 3D, eixos enganosos, cor como único sinal ou gráficos que ocultem base pequena. Cores semânticas coerentes e contraste suficiente.
5. Estilo executivo limpo, consistente e responsivo, filtros acessíveis, moeda e percentuais PT-BR. Se MONTEKALI, aplicar 01 com referência real. Usar dados de exemplo explicitamente rotulados se a fonte real não estiver disponível.
6. Para dashboards implementados, assegurar atualização, estados de erro/vazio, consistência entre cards e tabelas, segurança por perfil e exportação apenas quando solicitada.

## Validação
Conferir KPIs contra base independente, totais sob filtros, períodos sem dados, metas por setor, acumulado ponderado, latência e mobile. Não prometer atualização automática sem integração real e autorização.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
