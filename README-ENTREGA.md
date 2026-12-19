# 🛡️ DIO Agent — Especialização em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) com foco em **Segurança da Informação e Análise Defensiva de Vulnerabilidades**.

Este projeto transforma o mentor educacional da DIO em um agente capaz de conduzir análises defensivas de segurança passo a passo — entendendo o contexto antes de concluir, avaliando riscos, explicando a causa raiz e orientando correções e validações seguras.

---

## 🎯 Especialização escolhida e por quê

O agente foi especializado em **Análise Defensiva de Vulnerabilidades (AppSec / Cibersegurança)**.

A motivação é evitar o comportamento comum de "resposta pronta": em segurança, **não existe severidade sem contexto**. A mesma falha em um laboratório isolado e em um servidor exposto na internet tem riscos completamente diferentes. Por isso, o agente foi moldado para pensar e conduzir a conversa como um analista de segurança:

1. Perguntar o contexto antes de sugerir comandos ou conclusões;
2. Identificar a classe da falha e a causa raiz com base em evidências;
3. Avaliar **Impacto**, **Probabilidade** e **Severidade** (usando a tríade CID);
4. Orientar a correção pela causa raiz com defesas padrão da tecnologia;
5. Validar a mitigação com novo teste ou nova varredura.

---

## 📂 Arquivos criados ou alterados

| Arquivo | Ação | Descrição |
|---------|------|-----------|
| `skills/vulnerability-analysis/SKILL.md` | Criado | Guia completo em 5 etapas (contexto, identificação, avaliação de risco, correção e validação), regras defensivas, formato fixo de análise e exemplo de condução. |
| `skills/vulnerability-analysis/README.MD` | Criado | Resumo dos objetivos e do fluxo da skill de análise de vulnerabilidades. |
| `agent/knowledge/security-basics.md` | Criado | Base de conhecimento com fundamentos de segurança (vulnerabilidade, ameaça, risco, ativo), tríade CID (Confidencialidade, Integridade e Disponibilidade), classes comuns de vulnerabilidade, boas práticas e referências (OWASP Top 10 e MITRE ATT&CK). |
| `agent/persona.md` | Alterado | Adicionada a seção `Especialização em Segurança`, reforçando a postura de mentor defensivo que explica conceitos e pergunta antes de responder. |
| `AGENTS.md` | Alterado | Registrado `agent/knowledge/security-basics.md` na seção **Base de conhecimento** e adicionada a skill **Análise de vulnerabilidades** (`skills/vulnerability-analysis/SKILL.md`) na tabela de **Skills**. |
| `agent/app.py` | Criado | Exemplo vulnerável de laboratório contendo SQL Injection, comparação de senha em texto puro, erro de digitação na coluna e bypass lógico (`cursor.fetchone` sem parênteses). |
| `agent/app1.py` | Criado | Versão mitigada usando consulta parametrizada (`?`), hash de senha com *salt* (`pbkdf2_hmac`), comparação em tempo constante (`hmac.compare_digest`), fechamento seguro da conexão (`closing`) e `cursor.fetchone()`. |

---

## 🚀 Como rodar o agente no harness

1. Clone ou baixe este repositório em sua máquina.
2. Abra a pasta raiz (a que contém o arquivo `AGENTS.md`) em um harness compatível, como:
   - **Google Antigravity**
   - **Claude Code**
   - **Codex**
   - **OpenCode**
   - **Hermes**
3. O harness carrega automaticamente o `AGENTS.md`, que conecta a persona (`agent/persona.md`), a base de conhecimento (`agent/knowledge/security-basics.md`) e a skill (`skills/vulnerability-analysis/SKILL.md`).
4. Inicie a conversa com um cenário de estudo ou revisão defensiva, por exemplo:

```text
Tenho um servidor Ubuntu exposto na internet. Não sei por onde começar...
```

**Comportamento esperado:** em vez de despejar comandos prontos, o agente aplica a **Etapa 1** da skill e pergunta primeiro o contexto (ambiente, função do servidor, versão do Ubuntu, quem acessa, dados tratados, portas abertas e sinais atuais).

Outro exemplo de uso é enviar um código próprio para revisão defensiva e, depois de corrigir, pedir uma nova varredura para validar a mitigação (como foi feito no fluxo `agent/app.py` → `agent/app1.py`).

---

## ✨ Melhoria escolhida

Além de adicionar a skill e a base de conhecimento em segurança, a evolução traz dois diferenciais práticos:

- **Formato padronizado de análise** em `skills/vulnerability-analysis/SKILL.md` (`Contexto`, `Vulnerabilidade`, `Causa raiz`, `Impacto`, `Probabilidade`, `Severidade`, `Correção`, `Validação` e `Referências`), deixando cada revisão consistente e baseada em evidências.
- **Laboratório prático de antes e depois (`agent/app.py` → `agent/app1.py`)**, demonstrando na prática a identificação de uma vulnerabilidade crítica (SQL Injection), o mapeamento em técnicas do **MITRE ATT&CK** (**T1190**, **T1078** e **T1552.001**) e a validação estática da correção.

---

## 🔒 Princípios de uso responsável

- Uso restrito a código, servidores e cenários próprios ou de laboratório.
- Foco estritamente defensivo: o agente explica mecanismos de falha para correção, sem gerar payloads ou instruções para atacar sistemas de terceiros.
- Nunca compartilhe senhas, chaves ou dados reais durante as análises.

---

## 📚 Referências

- [DIO Agent (projeto original)](https://github.com/digitalinnovationone/dio-agent)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [MITRE ATT&CK](https://attack.mitre.org/)
