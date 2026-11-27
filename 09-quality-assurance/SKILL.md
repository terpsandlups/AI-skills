---
name: 09-quality-assurance
description: "Use para revisar entregas substanciais e verificar dados, código, documentos, relatórios e artefatos antes de entregar."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Auditoria e Controle de Qualidade

## Princípio
Validação baseada em evidências. Diferenciar PASSOU, FALHOU e NÃO TESTADO; nunca inventar testes, fontes, links ou resultados. Corrigir defeitos com menor mudança segura e revalidar.

## Checklist por tipo
- Dados: fonte, cobertura, granularidade, duplicatas, sinais, unidades, junções, totais, taxas ponderadas, ausentes e meta correta. Amostra independente e reconciliação de extremos.
- Código: requisitos, segurança, segredos, dependências, lint/build/test, fluxo real, migrações, controle de acesso e regressão. Executar somente onde permitido.
- Documento/PDF/apresentação: conteúdo, marca quando aplicável, dimensão, renderização, quebra de página, texto cortado, contraste, legibilidade, referências, datas e português. Inspecionar visualmente arquivo final.
- Planilha: fórmulas, referências, formato, totais, filtros, casos nulos e abertura. Não confundir cache com recálculo.
- Quiz: enunciado, gabarito, quantidade, coerência das alternativas, código e explicação.
- Dashboard: correspondência entre cards/tabelas e fonte; filtros, atualização, unidades, estados e acessibilidade.

## Gate
1. Liste critérios de aceite específicos, priorizando erros críticos (dados incorretos, risco de segurança, arquivo inutilizável, exposição de informação).
2. Execute verificações disponíveis; documente evidência e limitações.
3. Corrija falhas críticas antes da entrega quando possível. Se bloqueadas, classifique entrega como parcial e explique impacto.
4. Confira existência e integridade do arquivo/link, autorização de ação externa e ausência de segredos.
5. Entregue breve registro de qualidade e premissas materiais; não encher respostas simples com burocracia.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
