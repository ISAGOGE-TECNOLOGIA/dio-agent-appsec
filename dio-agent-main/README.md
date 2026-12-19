# DIO Agent — Especialização em AppSec (Análise de Vulnerabilidades)

Projeto desenvolvido para o desafio da DIO: especializar o **DIO Agent** como um mentor de cibersegurança em **AppSec**, capaz de analisar vulnerabilidades como um profissional — entendendo contexto, avaliando impacto, probabilidade e severidade, orientando a correção e validando a mitigação — **sem treinar modelo**, apenas por arquivos Markdown.

## 🎯 Especialização dada ao agente (e por quê)

O agente foi especializado para atuar com postura **defensiva e investigativa**:

1. **Contexto primeiro**: antes de sugerir comandos ou correções, o agente pergunta sobre stack, exposição, portas/serviços e sensibilidade dos dados.  
2. **Análise estruturada**: identifica a falha (CWE/OWASP), cita a técnica do MITRE ATT&CK quando aplicável e classifica **impacto, probabilidade e severidade** com base na tríade CIA.  
3. **Correção segura**: orienta a mitigação com boas práticas (ex.: consulta parametrizada, mínimo privilégio, SSH tunnel em vez de expor porta).  
4. **Validação e riscos residuais**: verifica se a correção funcionou e aponta o que ainda merece atenção.  

**Por quê**: um analista de segurança de verdade não sai disparando comandos nem respostas genéricas; ele reduz incerteza perguntando o contexto e documenta risco de forma comparável. A especialização transforma respostas soltas em um processo auditável.

## 📁 Arquivos criados ou alterados

| Arquivo | Papel |
| :--- | :--- |
| `skills/vulnerability-analysis/SKILL.md` | Roteiro (SOP) em 5 etapas: Contexto → Identificação → Avaliação de risco → Correção → Validação. Contém frontmatter `name` e `description`. |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas. |
| `agent/knowledge/security-basics.md` | Base teórica: vulnerabilidade, ameaça, risco, tríade CIA, boas práticas e referências (OWASP Top 10, CWE, MITRE ATT&CK). |
| `agent/persona.md` | Persona de analista cauteloso: pergunta antes de agir, nunca gera payload ofensivo e padroniza a saída. |
| `AGENTS.md` | Linha da skill `vulnerability-analysis` adicionada à tabela de roteamento. |
| `app.py` | Código de laboratório corrigido (consulta parametrizada com placeholders `?`). |
| `app_vulneravel.py` | Código de laboratório original com SQL Injection intencional (concatenação em f-string). |
| `docs/*.png` | Prints das evidências dos testes. |

## 🛡️ Melhoria escolhida

**Saída padronizada (Impacto / Probabilidade / Severidade / Correção / Riscos residuais) + validação automatizada da mitigação pelo próprio agente** (leitura dos arquivos, busca por padrões de consulta, compilação com `py_compile` e teste local com entrada contendo aspas).

Isso permite comparar casos de forma objetiva e comprova que a falha foi mitigada, em vez de apenas "parecer corrigida".

## 🚀 Como rodar o agente no harness (Hermes)

1. Instale o Hermes conforme a documentação oficial.  
2. Clone este repositório e entre na pasta:  
   ``powershell  
   cd dio-agent-main  
   hermes  
   Importante: o Hermes precisa ser iniciado com o terminal aberto na raiz do projeto para ler AGENTS.md, agent/ e skills/.  
3. Como a skill está em skills/vulnerability-analysis/, configure a pasta externa no %LOCALAPPDATA%\hermes\config.yaml:  
skills:  
  external_dirs:  
    - W:\PROJETOS\CursoDIO\dio-agent-main\skills  
(ajuste o caminho conforme onde você clonou o projeto).  
4. Confirme dentro do Hermes com /skills list que vulnerability-analysis aparece como external / local / enabled.

## 🧪 Testes realizados (laboratório)
Teste de contexto (servidor Ubuntu):  
Pergunta: "Tenho um servidor Ubuntu de laboratório exposto na internet. O que devo fazer para protegê-lo?"  
O agente perguntou antes de agir (serviços/portas acessíveis, forma de administração e se havia dados reais/sensíveis). Após o cenário de laboratório, recomendou túnel SSH (ssh -L), regras de UFW com allowlist e alertou sobre risco de perder o SSH.

Análise do app_vulneravel.py (SQL Injection):  
Identificou CWE-89 / OWASP A03:2021 Injection, associou MITRE ATT&CK T1190, avaliou impacto (CIA), probabilidade e severidade, e explicou a correção sem fornecer payload ofensivo.

Validação do app.py corrigido:  
Confirmou o uso de placeholders (?), testou entrada com aspas (tratada literalmente) e listou riscos residuais: app_vulneravel.py mantido como exemplo de laboratório, senha em texto simples e banco em memória recriado a cada chamada.

## 📸 Evidências
0. Hermes Agente  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/00-hermes_agent.png  

1. Skill carregada e habilitada  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/01-skills-list.png

2. Agente pergunta o contexto antes de sugerir comandos  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/02-pergunta-contexto-servidor.png

3. Recomendação contextualizada (túnel SSH + UFW)  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/03-recomendacao-servidor-ubuntu.png

4. Análise estruturada do SQL Injection  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/04-analise-app-py-estruturada.png

5. Validação da mitigação e riscos residuais  
https://github.com/ISAGOGE-TECNOLOGIA/dio-agent-appsec/blob/main/dio-agent-main/docs/05-validacao-correcao-sqli.png

## ⚠️ Aviso
Todo o código e os cenários deste repositório são exclusivamente de laboratório, sem dados reais e sem exposição pública. A skill é defensiva e não contém payloads de ataque.

## 👤 Autor
Rodrigo Ribeiro — https://www.linkedin.com/in/rodrigorfarias/ · https://github.com/ISAGOGE-TECNOLOGIA
