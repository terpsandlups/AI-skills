---
name: 00-skill-master
description: "Selecione e combine skills para tarefas recorrentes, inclusive quando o usuário não informar o número da skill."
metadata:
  version: "1.0.0"
  status: "proposta-inicial"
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
