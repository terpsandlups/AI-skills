---
name: 18-mcp-server-builder
description: "Desenvolva servidores MCP para conectar agentes a APIs, bancos e sistemas autorizados; use para criar ferramentas reutilizáveis em Python ou TypeScript."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Criação de ferramentas e servidores MCP

## Procedimento

1. Identifique caso de uso, operações, escopo de acesso, autenticação e permissões; prefira consultas somente leitura por padrão.
2. Leia a especificação MCP e SDK da versão escolhida; defina ferramentas com nomes claros, schemas de entrada e saída, erros e limites.
3. Implemente integração com SDK oficial, validação de parâmetros, timeout, paginação, logs redigidos e credenciais por variáveis de ambiente.
4. Separe operações mutáveis das consultas; adicione autorização adequada e confirmação para ações de alto impacto.
5. Teste ferramentas com mocks e MCP Inspector ou cliente compatível; documente instalação local, transportes, exemplos, testes e limitações.

## Pré-requisitos e limites

- Python/FastMCP ou Node/TypeScript e SDK MCP, acesso autorizado às APIs.
- Não exponha SQL arbitrário ou acesso irrestrito ao filesystem como padrão; não publique segredos, não faça deploy sem autorização.

## Entrega e validação

Servidor inicia, schemas validados, erros tratáveis, testes de permissões e README reproduzível.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
