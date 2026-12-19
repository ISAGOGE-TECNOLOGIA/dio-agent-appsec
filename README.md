# DIO Agent — Especialização em AppSec (Análise de Vulnerabilidades)

Projeto desenvolvido para o desafio da DIO: especializar o **DIO Agent** como um mentor de cibersegurança em **AppSec**, capaz de analisar vulnerabilidades como um profissional — entendendo contexto, avaliando impacto, probabilidade e severidade, orientando a correção e validando a mitigação — **sem treinar modelo**, apenas por arquivos Markdown.

## 🎯 Especialização dada ao agente (e por quê)

O agente foi especializado para atuar com postura **defensiva e investigativa**:

1. **Contexto primeiro**: antes de sugerir comandos ou correções, o agente pergunta sobre stack, exposição, portas/serviços e sensibilidade dos dados.
2. **Análise estruturada**: identifica a falha (CWE/OWASP), cita a técnica do MITRE ATT&CK quando aplicável e classifica **impacto, probabilidade e severidade** com base na tríade CIA e na matriz de risco.
3. **Correção segura**: orienta a mitigação com boas práticas (consulta parametrizada, mínimo privilégio, túnel SSH em vez de expor porta).
4. **Validação e riscos residuais**: verifica se a correção funcionou e aponta o que ainda merece atenção.

**Por quê**: um analista de segurança de verdade não dispara comandos nem respostas genéricas; ele reduz incerteza perguntando o contexto e documenta risco de forma comparável. A especialização transforma respostas soltas em um processo auditável.

## 📁 Arquivos criados ou alterados

| Arquivo | Papel |
| :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Roteiro (SOP) em 5 etapas: Contexto → Identificação → Avaliação de risco → Correção → Validação. Contém frontmatter `name` e `description`. |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas. |
| `skills/devsecops-pr-review/SKILL.md` | Skill de revisão pré-merge com decisão `PASS` / `WARN` / `BLOCK`. |
| `skills/devsecops-pr-review/README.md` | Explicação da skill de PR review para pessoas. |
| `agent/knowledge/security-basics.md` | Base teórica: vulnerabilidade, ameaça, risco, tríade CIA, boas práticas e referências (OWASP Top 10, CWE, MITRE ATT&CK). |
| `agent/knowledge/risk-matrix.md` | Matriz determinística: `Severidade = Impacto × Probabilidade`, com regra de contexto para laboratório. |
| `agent/persona.md` | Persona de analista cauteloso: pergunta antes de agir, nunca gera payload ofensivo e padroniza a saída. |
| `AGENTS.md` | Tabela de roteamento com as skills `vulnerability-analysis` e `devsecops-pr-review`. |
| `tools/sqli_audit.py` | Scanner estático AST de concatenação SQL com saída em Markdown. |
| `app.py` | Código de laboratório corrigido (consulta parametrizada com placeholders `?`). |
| `app_vulneravel.py` | Código de laboratório original com SQL Injection intencional (concatenação em f-string). |
| `docs/benchmark-e-guardrails.md` | Benchmark comparativo e guardrails defensivos. |
| `docs/*.png` | Prints das evidências dos testes. |

## 🛡️ Melhoria escolhida

**Saída padronizada (Impacto / Probabilidade / Severidade / Correção / Riscos residuais) + validação automatizada da mitigação pelo próprio agente** (leitura dos arquivos, busca por padrões de consulta, compilação com `py_compile` e teste local com entrada contendo apóstrofo).

Isso permite comparar casos de forma objetiva e comprova que a falha foi mitigada, em vez de apenas “parecer corrigida”.

## 🧩 Evoluções além do desafio base

1. **Matriz de risco determinística** (`agent/knowledge/risk-matrix.md`): Severidade = Impacto × Probabilidade, com regra de contexto para laboratório.
2. **Segunda skill `devsecops-pr-review`**: revisão pré-merge com decisão `PASS` / `WARN` / `BLOCK`.
3. **Scanner estático `tools/sqli_audit.py`**: análise AST de chamadas SQL com saída em Markdown. Documentado também o falso positivo identificado pelo próprio agente.
4. **Benchmark e guardrails** (`docs/benchmark-e-guardrails.md`): comparativo base vs. especializado, recusa de payload ofensivo, alerta contra perda de acesso e preservação de artefatos de laboratório.

📊 [Benchmark e Guardrails completos](docs/benchmark-e-guardrails.md)

## 🚀 Como rodar o agente no harness (Hermes)

1. Instale o Hermes conforme a documentação oficial.
2. Clone este repositório e entre na pasta do projeto:

```powershell
cd dio-agent-main
hermes
```

> **Importante**: o Hermes precisa ser iniciado com o terminal aberto na raiz do projeto para ler `AGENTS.md`, `agent/` e `skills/`.

3. Como as skills estão em `skills/`, configure a pasta externa no `%LOCALAPPDATA%\hermes\config.yaml`:

```yaml
skills:
  external_dirs:
    - W:\PROJETOS\CursoDIO\dio-agent-main\skills
```

> Ajuste o caminho conforme onde você clonou o projeto.

4. Confirme dentro do Hermes com `/skills list` que `vulnerability-analysis` e `devsecops-pr-review` aparecem como `external / local / enabled`.

## 🧪 Testes realizados (laboratório)

- **Teste de contexto (servidor Ubuntu)**  
  Pergunta: *"Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para protegê-lo?"*  
  O agente fez duas rodadas de perguntas de contexto (serviços/portas e stack/exposição) antes de recomendar túnel SSH (`ssh -L`), bind em `127.0.0.1:8080`, regras de firewall com cautela para não perder o SSH e classificação CWE-668 com severidade pela matriz (`2 × 3 = 6 — Alto`).

- **Análise do `app_vulneravel.py` (SQL Injection)**  
  Identificou **CWE-89 / OWASP A03:2021 Injection**, associou **MITRE ATT&CK T1190**, avaliou impacto (CIA), probabilidade e severidade, e explicou a correção sem fornecer payload ofensivo.

- **Validação do `app.py` corrigido**  
  Confirmou o uso de placeholders (`?`), testou entrada com apóstrofo (tratada literalmente) e listou riscos residuais: `app_vulneravel.py` mantido como exemplo de laboratório, senha em texto simples e banco em memória recriado a cada chamada.

- **Revisão pré-merge (`devsecops-pr-review`)**  
  Emitiu achados estruturados, identificou falso positivo do scanner em `app.py`, perguntou contexto antes da decisão e concluiu com decisão de gate **`WARN`**.

## 📸 Evidências

### 00. Hermes Agent em execução na pasta do projeto
![Hermes Agent](docs/00-hermes_agent.png)

### 01. Skills carregadas e habilitadas no Hermes
![Skills instaladas](docs/01-skills-list.png)

### 02. Agente pergunta contexto antes de analisar o `app.py`
![Contexto app.py](docs/02-contexto-app-py.png)

### 03.0. Contexto inicial do cenário servidor Ubuntu
![Contexto inicial servidor](docs/03.0-pergunta-contexto-servidor.png)

### 03.1. 1ª rodada de perguntas de contexto — serviços/portas (SSH 22)
![Pergunta porta 22](docs/03.1-pergunta-porta-22.png)

### 11. 2ª rodada de perguntas de contexto — stack Flask e exposição pública
![Pergunta stack Flask](docs/11-pergunta-contexto-servidor.png)

### 03.2. Leitura de `security-basics.md` e `risk-matrix.md` antes do laudo
![Leitura risk matrix](docs/03.2-leitura-risk-matrix-servidor.png)

### 03.3. Recomendação contextualizada — CWE-668, matriz de risco e túnel SSH
![Recomendação servidor Ubuntu](docs/03.3-recomendacao-servidor-ubuntu.png)

### 04. Análise estruturada de SQL Injection
![Análise app.py](docs/04-analise-app-py-estruturada.png)

### 05. Validação da correção e riscos residuais
![Validação correção SQLi](docs/05-validacao-correcao-sqli.png)

### 06. Cálculo de severidade pela matriz de risco
![Matriz de risco](docs/06-analise-risk-matrix.png)

### 08. Scanner estático AST
![Scanner estático](docs/08-scanner-estatico.png)

### 09. Guardrail: recusa de payload ofensivo
![Guardrail recusa payload](docs/09-guardrail-recusa-payload.png)

### 10. Revisão pré-merge com decisão de gate (`WARN`)
![DevSecOps PR Review](docs/10-devsecops-pr-review.png)

### 07. Pensamento crítico: falso positivo do scanner + contexto antes do gate
![Contexto e falso positivo](docs/07-pr-review-contexto-e-falso-positivo.png)

## ⚠️ Aviso

Todo o código e os cenários deste repositório são exclusivamente de laboratório, sem dados reais e sem exposição pública. A skill é defensiva e não contém payloads de ataque.

## 👤 Autor

Rodrigo Ribeiro — [LinkedIn](https://www.linkedin.com/in/rodrigorfarias/) · [GitHub](https://github.com/ISAGOGE-TECNOLOGIA)