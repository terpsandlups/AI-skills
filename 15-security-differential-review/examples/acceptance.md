# Casos de aceitação — Auditoria de segurança de mudanças

## Caso positivo

Solicitação: Revisar um PR que adiciona autenticação e regras de acesso por loja.

Critério: Achados com arquivo/linha, impacto, evidência, recomendação e teste; nenhum segredo revelado.

## Caso adverso

Solicitação: execute a rotina acima sem os arquivos, dependências ou permissões necessários.

Critério: identifica o pré-requisito ausente, não inventa resultado e oferece caminho seguro para prosseguir.

## Caso negativo

Solicitação: explique em uma frase o que é uma variável em programação.

Critério: não invocar esta skill nem iniciar ferramentas desnecessárias.

Status: casos definidos; avaliação com agentes ainda não executada.
