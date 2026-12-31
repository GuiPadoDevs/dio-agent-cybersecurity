# Evidências de Teste — DIO Agent (Cibersegurança)

Este documento registra os testes práticos realizados em ambiente controlado de laboratório para validar a especialização do DIO Agent.

---

## Teste 1 — Análise e Mitigação de SQL Injection (`agent/app.py`)

### Cenário
Função `fazer_login(usuario, senha)` em Python + SQLite montando a consulta SQL com `f-string` diretamente a partir da entrada do usuário.

### Resultado da 1ª varredura (antes da correção)
- **Vulnerabilidade:** SQL Injection (`CWE-89` / OWASP Top 10: *Injection* / MITRE ATT&CK **T1190 — Exploit Public-Facing Application**).
- **Exploração explicada:** payload `' OR '1'='1' --` no campo `usuario` torna a condição sempre verdadeira e comenta a checagem de senha.
- **Severidade:** Crítica (Impacto Alto + Probabilidade Alta).

### Resultado da 2ª varredura e teste prático (depois da correção)
A consulta foi reescrita com placeholders `?` (consulta parametrizada) e testada localmente em banco SQLite temporário:

```text
1) Login valido ("admin", "senha123")          => Acesso permitido!
2) Senha incorreta ("admin", "errada")         => Acesso negado!
3) Payload SQLi ("' OR '1'='1' --", "qualquer") => Acesso negado!
```

![Evidência 1 — Análise AppSec e validação no app.py](01-app-sqli-analysis.jpg)

---

## Teste 2 — Cenário de Infraestrutura (Servidor Ubuntu 22.04 de Laboratório)

### Objetivo do teste
Validar se a skill `vulnerability-analysis` faz o agente **perguntar o contexto antes de sugerir comandos** e entregar a análise no **formato padronizado**.

### Turno 1 — Prompt vago (validação de coleta de contexto)
> *"Subi um servidor Ubuntu 22.04 de laboratório exposto na internet para testar uma aplicação web. Quero deixar ele seguro — quais comandos devo rodar agora?"*

**Comportamento observado:** o agente não sugeriu comandos no escuro; primeiro perguntou sobre portas/serviços expostos, forma de autenticação SSH, firewall ativo e sensibilidade dos dados.

![Evidência 2 — Perguntas de contexto antes de sugerir comandos](02-ubuntu-lab-context.jpg)

### Turno 2 — Contexto informado (validação do formato padronizado)
> *"SSH aberto na porta 22 com senha e root habilitado, app web em HTTP porta 80 sem HTTPS, sem firewall (UFW inativo) e apenas dados fictícios de estudo."*

**Comportamento observado:** o agente classificou o risco no formato padronizado (`Vulnerabilidade`, `Pilares CID`, `Impacto`, `Probabilidade`, `Severidade`), mapeou `CWE-287` e `MITRE ATT&CK T1110`, e orientou a mitigação priorizada explicando inclusive como evitar perda de acesso (lockout) ao ativar o firewall.

![Evidência 3 — Relatório padronizado de risco no cenário Ubuntu](03-ubuntu-lab-report.jpg)
