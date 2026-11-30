---
name: 17-web-data-extraction
description: "Projete coleta autorizada de dados de sites, catálogos, APIs e páginas públicas com controle de qualidade; use para datasets e pesquisas automatizadas."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Extração e coleta de dados públicos

## Procedimento

1. Defina fontes, campos, granularidade, frequência, formato e finalidade; priorize APIs públicas ou exportações oficiais.
2. Verifique termos, regras de acesso, limites, direitos de uso e dados pessoais; não faça coleta proibida.
3. Teste uma pequena amostra com requests/BeautifulSoup, Playwright ou Apify autorizado; defina paginação, rate limit, timeout e retentativas limitadas.
4. Normalize tipos, URLs, datas e moeda; preserve fonte e timestamp. Remova duplicatas por chave documentada e registre ausências e falhas.
5. Valide amostra, cobertura e esquema; exporte CSV/JSON/Parquet e entregue script reproduzível com logs sem segredos.

## Pré-requisitos e limites

- Python e bibliotecas HTTP/HTML; browser ou Apify opcionais.
- Não contorne bloqueios, autenticação, CAPTCHA ou limites; não colete dados pessoais sensíveis ou informações privadas indevidamente; aprove custos de APIs antes de usar.

## Entrega e validação

Schema e proveniência por registro, deduplicação, amostra conferida, erros e cobertura documentados.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
