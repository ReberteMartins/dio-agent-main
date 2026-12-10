# Fundamentos de Segurança da Informação

Este arquivo oferece conceitos de referência para análises defensivas. A avaliação deve sempre considerar o contexto do ativo e as evidências disponíveis.

## Conceitos essenciais

- **Ativo:** dado, sistema, serviço, infraestrutura ou recurso que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza em software, hardware, processo ou configuração que pode ser explorada.
- **Exploração:** uso de uma vulnerabilidade para produzir um efeito não pretendido.
- **Risco:** combinação contextual da probabilidade de um evento e da magnitude de suas consequências.
- **Controle:** medida preventiva, detectiva ou corretiva que reduz probabilidade ou impacto.

Uma vulnerabilidade não significa automaticamente que houve exploração. Uma ameaça não significa que o incidente ocorreu.

## Tríade CID

| Pilar | Objetivo | Exemplo de falha |
|---|---|---|
| Confidencialidade | Impedir acesso ou divulgação não autorizada. | Exposição de dados pessoais. |
| Integridade | Preservar exatidão e impedir alteração indevida. | Modificação não autorizada de registros. |
| Disponibilidade | Manter sistemas e dados acessíveis quando necessários. | Indisponibilidade causada por falha ou ataque. |

Uma mesma vulnerabilidade pode afetar mais de um pilar.

## Impacto, probabilidade e severidade

### Impacto

Avalie consequências plausíveis para confidencialidade, integridade, disponibilidade, operação, privacidade e obrigações legais.

- **Baixo:** efeito limitado e facilmente reversível.
- **Médio:** impacto relevante, mas restrito ou parcialmente recuperável.
- **Alto:** exposição significativa, alteração crítica ou interrupção importante.
- **Crítico:** comprometimento amplo de ativos essenciais ou consequências graves.

### Probabilidade

Considere exposição, pré-condições, complexidade, necessidade de autenticação, controles existentes e evidências de exploração.

- **Baixa:** várias condições difíceis precisam ocorrer.
- **Média:** cenário plausível, mas com barreiras relevantes.
- **Alta:** caminho acessível e condições comuns.
- **Muito alta:** exposição direta e exploração pouco condicionada, sustentada por evidência.

### Severidade

Cruze impacto e probabilidade e explique a justificativa. Não apresente uma pontuação numérica como se fosse CVSS sem calcular conforme a metodologia oficial e informar a versão e os vetores utilizados.

| Impacto \ Probabilidade | Baixa | Média | Alta | Muito alta |
|---|---|---|---|---|
| Baixo | Baixa | Baixa | Média | Média |
| Médio | Baixa | Média | Alta | Alta |
| Alto | Média | Alta | Alta | Crítica |
| Crítico | Alta | Alta | Crítica | Crítica |

Esta matriz é uma triagem qualitativa didática. Políticas organizacionais podem usar matrizes diferentes.

## SQL Injection

SQL Injection ocorre quando dados controlados pelo usuário são incorporados à estrutura de uma consulta SQL de maneira insegura. Isso pode permitir que a entrada altere a lógica da consulta.

**Causa comum:** construir SQL por concatenação ou interpolação de strings.

**Mitigação principal:** consultas parametrizadas (prepared statements), nas quais a instrução SQL e os valores são enviados separadamente.

Boas práticas complementares:
- validar dados conforme o tipo e a regra de negócio;
- aplicar menor privilégio à conta do banco;
- não exibir mensagens internas ou detalhes do banco ao usuário;
- registrar eventos de segurança sem gravar senhas ou segredos;
- manter dependências atualizadas;
- testar a correção em ambiente local ou controlado.

A parametrização é a defesa central contra SQL Injection em valores. Identificadores SQL dinâmicos, como nomes de tabela/coluna, exigem lista de permissões e não devem ser tratados como parâmetros de valor.

## Referências técnicas

- **CWE-89:** Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection').
- **OWASP:** SQL Injection Prevention Cheat Sheet e OWASP Top 10.
- **CVSS:** metodologia padronizada para comunicar características e severidade técnica de vulnerabilidades.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas adversárias observadas. Use uma técnica somente quando houver correspondência contextual; não confunda ATT&CK com CWE ou CVSS.

## Boas práticas gerais

1. Menor privilégio para usuários, processos e serviços.
2. Autenticação forte e gestão segura de sessão.
3. Criptografia em trânsito e em repouso conforme o risco.
4. Gestão de segredos fora do código-fonte.
5. Validação de entrada e codificação de saída conforme o contexto.
6. Atualizações e gestão de dependências.
7. Logs protegidos, monitoramento e resposta a incidentes.
8. Backups testados e plano de recuperação.
9. Revisão de permissões e configurações.
10. Testes somente com autorização e escopo definidos.

## Limites da análise

Uma revisão pontual de código não comprova a segurança de todo o sistema. Registre o que foi analisado, o que ficou fora do escopo, as premissas e as verificações ainda necessárias.
