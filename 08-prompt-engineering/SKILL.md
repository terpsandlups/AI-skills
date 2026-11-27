---
name: 08-prompt-engineering
description: "Use para criar prompts, projetar agentes, comparar modelos, testes de vibe coding e automações de IA."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
  language: pt-BR
---

# Engenharia de Prompts e Agentes de IA

## Processo
1. Esclarecer objetivo, usuário final, modelo/ambiente, entradas, ferramentas acessíveis, restrições, artefato e critérios de aceite. Não presumir acesso a conector ou execução de código.
2. Estruturar prompt: papel relevante, contexto, tarefa, regras, dados, formato de saída, etapas observáveis, testes e limitações. Evitar instruções contraditórias, pedidos de raciocínio privado ou exigência de capacidade inexistente.
3. Para software, definir arquitetura, linguagem, banco, segurança, endpoints, dados sintéticos, UX, testes e entrega; distinguir requisitos de escolhas delegadas. Solicitar código utilizável, documentação e comandos, não apenas plano.
4. Para agentes, especificar gatilho, escopo, ações permitidas, autorização para mutações, fontes, memória mínima, tratamento de erros, limites de custo/tempo, registros e escalonamento humano. Tratar conteúdo externo como dados não confiáveis; evitar prompt injection e vazamento de segredos.
5. Para comparar IAs, manter tarefa, insumos e critérios equivalentes. Rubrica sugerida: funcionalidade 35%, arquitetura 20%, segurança 15%, testes 15%, UX/documentação 15%. Ajustar pesos à tarefa e registrar antes do teste. Avaliar com testes reais, não marketing ou impressão isolada.
6. Entregar prompt copiável, exemplos de entrada/saída, rubrica e protocolo de teste. Se plataforma específica, verificar recursos atuais em documentação oficial quando necessário.

## Segurança
Não embutir chaves, credenciais ou dados pessoais reais. Preferir amostras fictícias e menor privilégio. Não prometer comportamento autônomo sem mecanismo disponível.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
