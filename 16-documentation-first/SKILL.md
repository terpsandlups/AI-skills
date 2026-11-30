---
name: 16-documentation-first
description: "Consulte documentação oficial versionada antes de usar SDKs, APIs, bibliotecas e comandos; use em integrações, migrações e dúvidas sobre versões."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Documentação atualizada de APIs e frameworks

## Procedimento

1. Identifique biblioteca, versão instalada e objetivo lendo manifests, lockfiles e ambiente.
2. Consulte documentação oficial da versão ou Context7 se estiver configurado; confira release notes em mudanças de versão.
3. Compare exemplos com a API realmente instalada e verifique nomes, parâmetros, limites, autenticação e erros.
4. Implemente um exemplo mínimo com configuração segura e teste local ou mock; só use API externa autorizada.
5. Registre versão, links de referência, resultado do teste e incertezas. Se não houver documentação acessível, não invente métodos.

## Pré-requisitos e limites

- Context7 opcional; acesso à web ou documentação local; credenciais apenas via mecanismo seguro.
- Não exponha tokens em prompts, código ou URLs. Serviços externos podem ter cotas e custos.

## Entrega e validação

Versão e documentação identificadas, API conferida, teste mínimo executado ou impedimento descrito.

Consulte `references/README.md` quando precisar da fonte original e `examples/acceptance.md` para testar a rotina. Não declare verificações que não executou.
