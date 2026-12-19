# Skill: DevSecOps PR Review

Skill de revisão de segurança pré-merge para o DIO Agent. Ela conecta a análise de vulnerabilidades ao fluxo de desenvolvimento (DevSecOps), avaliando alterações de código antes de chegarem à produção e emitindo uma decisão objetiva de gate: **PASS**, **WARN** ou **BLOCK**.

## 🎯 Por que esta skill existe

A skill `vulnerability-analysis` responde à pergunta: *"qual é a falha e como corrigir?"*.  
Esta skill responde a uma pergunta complementar do dia a dia de engenharia: *"esta alteração pode seguir para merge/produção ou precisa ser barrada antes?"*

Com ela, o agente deixa de atuar apenas sob demanda pontual e passa a funcionar como um **revisor de segurança de Pull Request (PR)**, integrado ao fluxo de entrega contínua.

## 🕹️ Quando é acionada

A skill é roteada pelo `AGENTS.md` quando o usuário pede algo como:

- revisar um PR, diff, commit ou branch antes do merge;
- avaliar se uma alteração introduz risco de segurança;
- emitir uma decisão de gate (`PASS`, `WARN` ou `BLOCK`) para o pipeline;
- revisar código antes de subir para produção.

## 🧭 Fluxo de trabalho

O roteiro completo fica em `SKILL.md`. Em resumo, o agente segue sete etapas obrigatórias:

1. **Escopo** — identificar arquivos alterados e confirmar contexto (dados reais, produção, exposição pública).
2. **Segredos** — procurar senhas, tokens, chaves e strings de conexão hardcoded.
3. **Injeção e entrada** — detectar SQL/NoSQL/comando montados por concatenação, f-string ou `format`.
4. **Autenticação e autorização** — verificar hashing de senha, sessão, controle de acesso e menor privilégio.
5. **Erros e logs** — garantir que exceções não vazem stack trace ou dados sensíveis e que eventos de autenticação sejam registrados.
6. **Dependências e CI** — apontar bibliotecas sem versão fixa e ausência de testes/scan no pipeline.
7. **Decisão do gate** — consolidar os achados e emitir `PASS`, `WARN` ou `BLOCK`.

## 🚦 Critério de decisão (gate)

| Decisão | Quando aplicar |
| :--- | :--- |
| **BLOCK** | Vulnerabilidade crítica/alta explorável ou segredo exposto no diff. |
| **WARN** | Risco médio, ausência de validação/observabilidade ou dependência sem pin. |
| **PASS** | Nenhum achado relevante no escopo revisado. |

A severidade de cada achado é calculada com a matriz definida em `agent/knowledge/risk-matrix.md` (**Severidade = Impacto × Probabilidade**), garantindo consistência com a skill `vulnerability-analysis`.

## 📤 Formato de saída esperado

Toda revisão retorna, no mínimo:

- **Escopo revisado** (arquivos/diff considerados);
- **Achados** (arquivo:linha, categoria, impacto, probabilidade, severidade);
- **Decisão**: `PASS` | `WARN` | `BLOCK`;
- **Ações mínimas antes do merge**;
- **Riscos residuais**.

Esse formato padronizado permite comparar PRs entre si e registrar histórico de decisões.

## 🛡️ Regras defensivas

- **Nunca** gerar payload de ataque nem instruções de exploração.
- Se o contexto for insuficiente (ex.: não está claro se o código vai para produção ou se manipula dados reais), **perguntar antes de concluir**.
- Quando sugerir correção, priorizar práticas seguras por padrão (consulta parametrizada, hashing forte, mínimo privilégio, segredos fora do código).

## 💬 Exemplo de uso no Hermes

```text
Use a skill devsecops-pr-review para revisar as alterações entre
app_vulneravel.py (versão antiga) e app.py (versão corrigida)
antes do merge. Emita a decisão final (PASS, WARN ou BLOCK).