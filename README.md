# 🤖 DIO Agent — Especialização em Cibersegurança Defensiva

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me), agora especializado em **análise de vulnerabilidades e segurança defensiva**.

Este repositório evolui o **[DIO Agent](https://github.com/digitalinnovationone/dio-agent)** original adicionando uma especialização completa em cibersegurança **sem treinar nenhum modelo**: o agente aprende novos comportamentos, critérios de risco e postura defensiva exclusivamente por meio de arquivos Markdown estruturados.

---

## 🛡️ A especialização criada (e por quê)

Em um chat genérico, quando alguém pede ajuda para "deixar um servidor seguro" ou "corrigir uma vulnerabilidade", a resposta costuma vir cheia de comandos prontos e genéricos — sem entender o ambiente, o nível de exposição ou o risco real.

Esta especialização transforma o DIO Agent em um **mentor de cibersegurança defensiva (AppSec e infraestrutura)** que atua como um profissional da área:
- **Pergunta o contexto antes de agir:** nunca sugere comandos no escuro antes de entender portas abertas, serviços, autenticação e dados envolvidos.
- **Avalia risco de forma estruturada:** classifica **Impacto**, **Probabilidade**, **Severidade** e os pilares afetados da **tríade CID** (Confidencialidade, Integridade e Disponibilidade).
- **Conecta com padrões de mercado:** referencia **OWASP Top 10**, **CWE** e **MITRE ATT&CK** em linguagem acessível.
- **Mantém postura ética e educacional:** atua apenas em ambientes de laboratório ou autorizados, sem entregar exploits destrutivos nem respostas prontas de desafios.

---

## 📂 Arquivos criados e alterados

| Arquivo | Tipo | O que faz |
|---------|------|-----------|
| [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) | Criado | Roteiro passo a passo que o agente segue em análises de segurança, com regras defensivas obrigatórias e formato padronizado de risco. |
| [`skills/vulnerability-analysis/README.md`](skills/vulnerability-analysis/README.md) | Criado | Documentação voltada para pessoas explicando quando a skill é ativada, o que ela garante e um exemplo de uso. |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Criado | Base de conhecimento com vulnerabilidade, ameaça, risco, tríade CID, classificação de severidade, OWASP/CWE/MITRE ATT&CK e boas práticas defensivas. |
| [`agent/persona.md`](agent/persona.md) | Alterado | Adicionado trecho de identidade definindo a postura de mentor de segurança defensiva (contexto antes de comandos e ética). |
| [`AGENTS.md`](AGENTS.md) | Alterado | Registrados `agent/knowledge/security-basics.md` na base de conhecimento e a skill `vulnerability-analysis` na tabela de skills. |
| [`agent/app.py`](agent/app.py) | Criado | Laboratório prático de AppSec: começou vulnerável a SQL Injection (`CWE-89` / `T1190`) e foi corrigido e validado com consulta parametrizada. |
| [`docs/evidences/test-report.md`](docs/evidences/test-report.md) | Criado | Registro completo dos testes práticos de laboratório e das evidências visuais em `.jpg`. |

---

## ⭐ Melhoria extra escolhida

Além de reproduzir o fluxo base de especialização em cibersegurança, foi implementada a seguinte evolução:
- **Relatório padronizado de análise de risco:** a skill [`vulnerability-analysis`](skills/vulnerability-analysis/SKILL.md) define um bloco fixo de saída com **Vulnerabilidade**, **Pilares afetados (CID)**, **Impacto**, **Probabilidade** e **Severidade**, permitindo comparar diferentes achados (aplicação, configuração ou infraestrutura) com o mesmo critério.

---

## 📸 Evidências práticas (Laboratório)

Todos os testes foram realizados exclusivamente em código próprio (`agent/app.py`) e em cenário simulado de laboratório controlado. O relatório detalhado está em [`docs/evidences/test-report.md`](docs/evidences/test-report.md).

### 1. Análise AppSec, correção e validação no `agent/app.py` (SQL Injection)
![Evidência 1 — Análise AppSec e validação no app.py](docs/evidences/01-app-sqli-analysis.jpg)

### 2. Skill `vulnerability-analysis` — Perguntas de contexto antes de comandos (Servidor Ubuntu Lab)
![Evidência 2 — Perguntas de contexto antes de sugerir comandos](docs/evidences/02-ubuntu-lab-context.jpg)

### 3. Skill `vulnerability-analysis` — Análise padronizada de risco após coleta de contexto
![Evidência 3 — Relatório padronizado de risco no cenário Ubuntu](docs/evidences/03-ubuntu-lab-report.jpg)

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO especializado em cibersegurança.

> **⚠️ Cuidado importante:** se você rodar o **Hermes** (ou outro harness de terminal) pelo VS Code, abra o terminal **dentro da pasta do projeto** (onde está o `AGENTS.md`). Se abrir em outra pasta, o harness não encontrará a skill nem os arquivos de conhecimento.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análises defensivas de código, configuração ou infraestrutura com avaliação padronizada de risco | "Subi um servidor Ubuntu de laboratório exposto na internet. Como avalio vulnerabilidades?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

**🛡️ Análise de vulnerabilidades**

```
Quero analisar possíveis vulnerabilidades de segurança em um ambiente de laboratório.
- O que quero analisar: [ex: função de login em Python, servidor Ubuntu de laboratório, configuração de banco]
- Ambiente e exposição: [ex: local, VM de laboratório exposta na internet]
- Meu objetivo: [ex: identificar falhas, avaliar impacto/probabilidade/severidade e corrigir de forma defensiva]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                          Este guia e documentação da especialização
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── app.py                         Laboratório prático de AppSec (SQLi -> parametrizado)
│   ├── persona.md                     A personalidade e o tom defensivo do agente
│   └── knowledge/
│       ├── dio-platform.md            Contexto da plataforma DIO
│       ├── learning-experiences.md    Experiências educacionais da DIO
│       └── security-basics.md         Fundamentos de cibersegurança e boas práticas
├── skills/
│   ├── README.md                      Como criar novas skills
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro da skill de análise de vulnerabilidades
│   │   └── README.md                  Guia humano da skill
│   └── ...                            Demais skills do DIO Agent
└── docs/
    ├── glossary.md                    Glossário de termos
    ├── youcom-mcp.md                  Como conectar a busca do You.com
    └── evidences/                     Prints (.jpg) e relatório dos testes de laboratório
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
