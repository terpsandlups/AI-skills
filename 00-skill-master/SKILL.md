---
name: 00-skill-master
description: "Selecione e combine skills para tarefas recorrentes, inclusive quando o usuário não informar o número da skill."
metadata:
  version: "1.1.0"
  status: "avaliacao-pendente"
  language: pt-BR
---

# Skill Master — Orquestração

## Ativação e precedência
- Leia a solicitação atual e identifique objetivo, formato, público, fontes e permissões. Instruções explícitas atuais prevalecem sobre preferências da biblioteca; regras de segurança, permissões e definições oficiais continuam obrigatórias.
- Abra o SKILL.md de cada skill selecionada; não execute com base apenas no nome. Use referências conforme necessário. Se não houver acesso à biblioteca, informe e aplique somente as regras conhecidas.
- Skill 09 valida toda entrega substancial. Não transforme uma pergunta simples em projeto desnecessário.

## Matriz de roteamento
| Solicitação | Principal | Apoio |
|---|---|---|
| Cartaz, comunicado, apresentação institucional | 01 | 09 |
| Perdas, inventários, validade, PAR, FLV | 02 | 03, 01, 09 |
| Planilhas, conciliação, ETL | 03 | 09 |
| Apostila, resumo para impressão | 04 | 05, 09 |
| Quiz, simulado, correção de prova | 05 | 04 quando PDF, 09 |
| App, API, banco, deploy | 06 | 07 se BI, 09 |
| Dashboard, KPIs, indicadores | 07 | 03, 02 quando varejo, 09 |
| Prompt, agentes, avaliação de IA | 08 | 06 se implementação, 09 |

| Vídeos, Reels, legendas e motion graphics | 10 | 11, 09 |
| UI/UX, redesign e frontend premium | 11 | 06, 12, 01 se marca, 09 |
| Automação web, testes de navegação | 12 | 06, 09 |
| Bugs, regressões e erros de deploy | 13 | 06, 16, 09 |
| Projeto complexo, MVP, nova feature | 14 | 06, 09 |
| Segurança, PR, autenticação e permissões | 15 | 06, 09 |
| API, SDK, documentação e migração | 16 | 06, 09 |
| Coleta de dados públicos, scraping autorizado | 17 | 03, 12, 09 |
| Servidor MCP e ferramentas de agentes | 18 | 06, 15, 16, 09 |
| Criar, revisar e avaliar skills | 19 | 08, 09 |

## Fluxo de execução
1. Identifique insumos disponíveis e lacunas que alterem a entrega; não repita perguntas já respondidas.
2. Escolha skill principal e apoios mínimos. Declare premissas relevantes; continue com alternativas reversíveis se faltar informação não essencial.
3. Execute, preserve fontes e separe fatos, hipóteses e recomendações.
4. Valide com 09. Corrija falhas verificáveis, registre verificações não executadas.
5. Entregue artefato ou resposta, link real, limitações e próximos passos apenas se úteis.

## Evolução
Não altere silenciosamente instruções persistentes. Transforme feedback em proposta específica, atualize versão e CHANGELOG quando autorizado; mantenha exemplos sintéticos e evite publicar dados internos. A biblioteca não concede acesso a sistemas, execução em segundo plano ou memória infalível.

## Referências e teste de aceitação
Consulte `references/README.md` para fontes e limites e `examples/acceptance.md` para um caso de teste.
