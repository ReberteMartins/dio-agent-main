# DIO Agent — Especialização em Análise de Vulnerabilidades

Projeto educacional que especializa o DIO Agent como mentor de AppSec (Application Security), com foco em análise contextual, avaliação de risco e orientação de correções defensivas.

> **Importante:** este pacote contém os arquivos da especialização e um laboratório local. Para manter todas as funcionalidades originais do DIO Agent, copie/mescle os arquivos deste pacote sobre um clone oficial de `digitalinnovationone/dio-agent`, sem substituir arquivos originais que não estejam aqui.

## Objetivo

Ensinar o agente a conduzir uma análise de segurança em etapas, em vez de sugerir comandos ou correções sem entender o ambiente. O agente deve:

- perguntar sobre autorização, escopo, ambiente e objetivo;
- identificar evidências antes de classificar uma falha;
- avaliar impacto, probabilidade e severidade;
- explicar a vulnerabilidade sem transformar a resposta em um guia de ataque a terceiros;
- recomendar correções priorizadas e formas seguras de validar;
- declarar incertezas e não inventar evidências.

## Estrutura

```text
dio-agent-security/
├── AGENTS.md
├── README.md
├── agent/
│   ├── persona.md
│   └── knowledge/
│       └── security-basics.md
├── skills/
│   ├── README.md
│   └── vulnerability-analysis/
│       ├── SKILL.md
│       └── README.md
└── lab/
    ├── app_vulnerable.py
    ├── app_secure.py
    └── README.md
```

## Arquivos criados

| Arquivo | Finalidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Procedimento que o agente deve seguir ao analisar uma vulnerabilidade. |
| `skills/vulnerability-analysis/README.md` | Explicação humana da skill, seus limites e exemplos de uso. |
| `agent/knowledge/security-basics.md` | Conceitos de vulnerabilidade, ameaça, risco, CID, severidade e boas práticas. |
| `agent/persona.md` | Complemento da persona para atuação como mentor de segurança. |
| `AGENTS.md` | Instruções do agente, referências de conhecimento e tabela de skills. |
| `lab/app_vulnerable.py` | Exemplo local intencionalmente vulnerável a SQL Injection. |
| `lab/app_secure.py` | Exemplo corrigido com consulta parametrizada. |

## Como integrar ao repositório oficial

1. Faça um fork ou clone do repositório oficial:
   `https://github.com/digitalinnovationone/dio-agent`
2. Copie as pastas `agent/` e `skills/vulnerability-analysis/` deste pacote para o repositório oficial.
3. **Mescle**, não apague, o conteúdo de `agent/persona.md`, `AGENTS.md` e `skills/README.md` com os arquivos oficiais. Preserve as instruções e skills que já existem.
4. No `AGENTS.md` oficial, inclua a referência à base `agent/knowledge/security-basics.md` e a linha da skill mostrada neste pacote.
5. Copie a pasta `lab/` para o repositório integrado, se desejar manter a demonstração junto do projeto.
6. Abra a pasta raiz do repositório integrado no VS Code e inicie o Hermes a partir desse diretório, seguindo a documentação oficial do Hermes.

## Executar o laboratório

Requisitos: Python 3.9 ou superior. O laboratório usa apenas a biblioteca padrão do Python (SQLite).

```bash
cd lab
python app_vulnerable.py
```

Em outro terminal, teste uma entrada normal, por exemplo `alice` e `senha123`. O exemplo vulnerável concatena a entrada na instrução SQL. Não use dados reais.

Depois, execute a versão corrigida:

```bash
python app_secure.py
```

A versão segura usa parâmetros (`?`) e passa os valores separadamente da instrução SQL.

O laboratório é propositalmente simples: demonstra a causa da falha e o padrão de correção, não é um sistema de autenticação pronto para produção.

## Prompts de validação do agente

**Análise inicial:**
> Analise o arquivo `lab/app_vulnerable.py` como especialista em AppSec. Antes de sugerir comandos, explique o que você precisa confirmar sobre autorização e escopo. Depois identifique evidências, impacto, probabilidade, severidade, referência técnica aplicável e correção.

**Revarredura:**
> Reavalie `lab/app_secure.py`. Verifique se a concatenação de entrada na consulta foi removida, explique por que a parametrização mitiga a falha e indique limitações que ainda precisariam ser avaliadas.

**Cenário de infraestrutura:**
> Tenho um servidor Ubuntu de laboratório exposto à internet. Quero avaliar sua segurança. Antes de propor qualquer comando, faça perguntas sobre autorização, finalidade, serviços publicados, ambiente, janela de teste, backups e restrições. Não execute nem recomende ações invasivas sem contexto suficiente.

## Melhoria escolhida: análise padronizada

Toda análise deve terminar com uma ficha consistente:

- **Ativo e escopo**
- **Vulnerabilidade e evidência**
- **Impacto**
- **Probabilidade**
- **Severidade**
- **Referência técnica**
- **Correção recomendada**
- **Validação**
- **Riscos residuais e limitações**

A classificação qualitativa de probabilidade e impacto é uma triagem didática, não substitui CVSS, threat modeling ou avaliação profissional contextualizada.

## Segurança e limites

- Teste somente sistemas próprios ou para os quais exista autorização explícita.
- Não coloque credenciais, tokens, dados pessoais ou segredos em prompts ou repositórios.
- Não execute testes em produção sem autorização, plano, janela e procedimento de reversão.
- O agente deve preferir análise estática e validação local não destrutiva.
- MITRE ATT&CK descreve táticas e técnicas observadas em comportamentos adversários; não é, por si só, uma classificação de vulnerabilidades. Para SQL Injection, referências CWE/OWASP são mais diretas; uma técnica ATT&CK só deve ser citada quando houver correspondência contextual justificável.

## Referências

- Repositório base: https://github.com/digitalinnovationone/dio-agent
- Hermes: https://hermes-agent.nousresearch.com/docs
- OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection
- CWE-89: https://cwe.mitre.org/data/definitions/89.html
- MITRE ATT&CK: https://attack.mitre.org/
- CVSS: https://www.first.org/cvss/

## Publicação no GitHub

Sugestão de nome: `dio-agent-vulnerability-analysis`.

Após integrar e testar no repositório oficial, publique o projeto na sua conta como repositório público e adicione prints reais da análise e da revarredura. Não declare testes do Hermes como concluídos até executá-los no seu ambiente.
