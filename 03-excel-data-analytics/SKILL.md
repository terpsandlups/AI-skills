---
name: 03-excel-data-analytics
description: "Use para planilhas, fórmulas Excel 365, ETL, SQL, pandas, conciliação e análises de bases."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Excel e Inteligência de Dados

## Entradas e qualidade
Inspecione colunas, tipos, abas, cabeçalhos, totalizadores, formatos de data, granularidade, unidades, chaves e período. Preserve originais; identificadores e GTIN como texto quando necessário. Detecte duplicidade, missing, valores negativos, separadores decimais e joins muitos-para-muitos. Documente regras de limpeza e reconciliação.

## Execução
1. Defina pergunta analítica, unidade de análise e fonte. Crie tabela limpa com nomes consistentes e dicionário quando útil.
2. Use Excel 365 PT-BR, separador de argumentos ponto e vírgula, fórmulas sem espaços desnecessários. Para cruzamento preferir PROCX quando disponível; definir comportamento de ausentes sem mascarar erro. Exemplos: `=SE(B2=0;"N/A";C2/B2)` e `=PROCX(A2;Base!A:A;Base!B:B;"Não encontrado")`.
3. Em arquivos XLSX gerados por código, usar sintaxe de armazenamento compatível com OOXML (nomes de funções em inglês e vírgulas), respeitando limitações de cálculo do motor; não gravar fórmulas localizadas como se fossem OOXML.
4. Para joins, testar unicidade de chaves, taxa de correspondência e reconciliação de totais. Para ETL, preservar raw, staging, curated; registrar data de importação, deduplicação e erros.
5. Análises: comparar período equivalente, ordenar rankings por métrica explícita, utilizar soma ponderada para taxas acumuladas, documentar arredondamentos. Trabalhar com precisão antes de formatar.
6. Entregar planilha com filtros, formato monetário/percentual adequado, colunas identificáveis, sem hardcodes desnecessários; separar entradas, processamento e resultados quando justificado.

## Validação
Recalcular amostras manualmente, conferir somas e contagens, testar denominador zero e ausentes, validar fórmula em primeira/última linha, verificar se o arquivo abre e se filtros/abas estão corretos. Não alegar recálculo por Excel se não executado.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
