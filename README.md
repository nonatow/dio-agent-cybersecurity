# DIO Agent — Mentor de Cibersegurança

Especialização do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) para análise de vulnerabilidades, avaliação de riscos e orientação defensiva. Projeto educacional desenvolvido para o desafio da DIO, sem treinamento de modelos: a especialização é definida por arquivos Markdown.

## Objetivo

Orientar análises de segurança com base no contexto, na autorização e nas evidências, priorizando a mitigação de vulnerabilidades e a validação das correções.

## Ambiente utilizado

- Windows com WSL (Ubuntu)
- Visual Studio Code
- Hermes Agent
- Python e SQLite (exemplo de código)
- Git e GitHub

## Arquivos criados ou modificados

| Arquivo | Finalidade |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Roteiro de análise defensiva e formato padronizado |
| `skills/vulnerability-analysis/README.md` | Documentação da skill |
| `agent/knowledge/security-basics.md` | Fundamentos de segurança, riscos e tríade CIA |
| `agent/persona.md` | Especialização da persona em cibersegurança |
| `AGENTS.md` | Registro da nova skill |
| `app.py` | Exemplo didático de login com consulta parametrizada |
| `evidencias/` | Capturas das etapas realizadas |

## Como executar o agente

Instale o Hermes seguindo a [documentação oficial](https://hermes-agent.nousresearch.com/docs). No Ubuntu (inclusive via WSL), o instalador utilizado foi:

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
source ~/.bashrc
```

Configure o provedor de modelo conforme as opções disponíveis no instalador. Abra o terminal na raiz deste projeto e execute:

```bash
hermes
```

Exemplo de solicitação: “Tenho um servidor Ubuntu de laboratório exposto à internet. Gostaria de avaliar sua segurança.”

## Desenvolvimento e evidências

### 1. Código vulnerável

O exemplo inicial concatenava entradas do usuário à consulta SQL, permitindo que dados fossem interpretados como parte do comando.

![Código vulnerável](evidencias/01-codigo-vulneravel.png)

### 2. Análise pelo Hermes

O agente explicou o risco de contorno da autenticação e sugeriu consultas parametrizadas. A técnica MITRE ATT&CK T1190 foi citada como associação condicional para aplicações expostas publicamente, não como classificação confirmada do script local.

![Análise](evidencias/02-analise-sql-injection.png)

### 3. Correção

A consulta passou a separar a instrução SQL dos valores fornecidos pelo usuário.

![Correção](evidencias/03-codigo-corrigido.png)

### 4. Validação

O Hermes confirmou por análise estática a mitigação da injeção na consulta examinada. Não foram realizados testes dinâmicos nem criada uma base de usuários para execução do login. O exemplo não constitui um sistema de autenticação pronto para produção; o armazenamento de senhas exige proteção adicional.

![Validação](evidencias/04-validacao.png)

### 5. Especialização

Foi criada a skill `vulnerability-analysis`, acompanhada de conhecimento de segurança e ajustes na persona e no registro de skills.

![Skill](evidencias/05-estrutura-skill.png)

### 6. Perguntas de contexto

Diante de um cenário de servidor Ubuntu, o agente solicitou informações sobre autorização, serviços e versão do sistema antes de sugerir comandos.

![Contexto](evidencias/06-perguntas-contexto.png)

### 7. Melhoria escolhida: análise padronizada

A skill organiza a resposta em contexto, vulnerabilidade, evidências, impacto, probabilidade, severidade, justificativa, recomendações e validação.

No cenário fictício de SSH exposto com autenticação por senha e sem limitação de tentativas, o agente classificou a probabilidade e a severidade como altas e recomendou medidas defensivas. Nenhum comando foi executado nesse cenário.

![Análise de risco](evidencias/07-analise-de-risco.png)

## Uso responsável

O projeto é destinado a estudos e análises defensivas em ambientes próprios ou autorizados. Os resultados devem ser interpretados conforme as evidências e o contexto de cada ambiente.

## Créditos

Projeto derivado do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent), desenvolvido no contexto do desafio educacional da DIO.
