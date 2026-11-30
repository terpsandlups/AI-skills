# Gabriel AI Skills

Biblioteca pessoal de procedimentos reutilizáveis para IA. Versão 1.1.0 — 20 skills (19 especializadas e uma Skill Master). Não é retreinamento nem instalação automática de Skills no ChatGPT. Acesso ao repositório e carregamento das instruções são necessários em cada ambiente.

## Catálogo

| Skill | Finalidade |
|---|---|
| [00-skill-master](00-skill-master/SKILL.md) | Skill Master — Orquestração |
| [01-identidade-montekali](01-identidade-montekali/SKILL.md) | Identidade Visual MONTEKALI |
| [02-prevencao-de-perdas](02-prevencao-de-perdas/SKILL.md) | Analista de Prevenção de Perdas |
| [03-excel-data-analytics](03-excel-data-analytics/SKILL.md) | Excel e Inteligência de Dados |
| [04-apostilas-profissionais](04-apostilas-profissionais/SKILL.md) | Apostilas e Materiais de Estudo |
| [05-professor-simulados](05-professor-simulados/SKILL.md) | Professor e Simulador de Provas |
| [06-software-engineering](06-software-engineering/SKILL.md) | Engenheiro de Software Sênior |
| [07-dashboard-bi](07-dashboard-bi/SKILL.md) | Dashboard Executivo e BI |
| [08-prompt-engineering](08-prompt-engineering/SKILL.md) | Engenharia de Prompts e Agentes de IA |
| [09-quality-assurance](09-quality-assurance/SKILL.md) | Auditoria e Controle de Qualidade |

| [10-video-editor-pro](10-video-editor-pro/SKILL.md) | Edição audiovisual local |
| [11-design-taste-frontend](11-design-taste-frontend/SKILL.md) | Design de interfaces premium |
| [12-agent-browser-automation](12-agent-browser-automation/SKILL.md) | Navegação e automação de browser |
| [13-systematic-debugging](13-systematic-debugging/SKILL.md) | Investigação de bugs e causa raiz |
| [14-spec-driven-development](14-spec-driven-development/SKILL.md) | Especificação antes de codificar |
| [15-security-differential-review](15-security-differential-review/SKILL.md) | Auditoria de segurança de mudanças |
| [16-documentation-first](16-documentation-first/SKILL.md) | Documentação atualizada de APIs e frameworks |
| [17-web-data-extraction](17-web-data-extraction/SKILL.md) | Extração e coleta de dados públicos |
| [18-mcp-server-builder](18-mcp-server-builder/SKILL.md) | Criação de ferramentas e servidores MCP |
| [19-skill-creator-evals](19-skill-creator-evals/SKILL.md) | Criação e avaliação de skills |

## Como usar

- ChatGPT com acesso ao repositório: “Consulte `terpsandlups/AI-skills/00-skill-master/SKILL.md`, carregue as skills pertinentes e execute a tarefa.”
- Projetos do ChatGPT: anexe os SKILL.md e referências autorizadas e configure instruções para consultar a Skill Master. O acesso e a recuperação dependem do ambiente.
- Codex: instale as pastas de skills em `.agents/skills/` (projeto) ou `~/.agents/skills/` (usuário); invoque pelo campo `name`, por exemplo `$10-video-editor-pro`. Claude Code: use `.claude/skills/` ou `~/.claude/skills/`, conforme a versão. Gemini e outros agentes: carregue os arquivos conforme a documentação da ferramenta. O frontmatter usa nome e descrição, mas a biblioteca não garante instalação nativa em todos os produtos.

As skills 10–19 são adaptações independentes de projetos públicos, com fontes e casos de aceitação em cada pasta. Não incluem instalação automática de ferramentas ou serviços pagos.

## Estrutura
Cada pasta contém SKILL.md, references/README.md e examples/acceptance.md. A raiz contém AGENTS.md, CHANGELOG.md e scripts/validate.py. Referências oficiais de marca, metas e modelos ainda devem ser adicionadas com autorização; não incluir dados de lojas, credenciais ou materiais restritos. Este repositório é público: use apenas exemplos sintéticos e referências cuja divulgação seja permitida.

## Validação e evolução
Execute `python scripts/validate.py` (Python 3, sem dependências). A validação verifica a estrutura e metadados, não o comportamento de modelos. Use os casos de aceitação em tarefas reais, registre resultados e revise a versão. Mudança de procedimento exige autorização; atualize o CHANGELOG. Use semver: patch = correção, minor = melhoria compatível, major = quebra de compatibilidade.
