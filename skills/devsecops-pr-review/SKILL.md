---
name: devsecops-pr-review
description: Revisa alterações de código antes do merge com foco em segurança (segredos, injeção, autenticação, logs, dependências) e emite decisão PASS, WARN ou BLOCK.
---

# DevSecOps PR Review

## Fluxo obrigatório
1. **Escopo**: identificar arquivos alterados e perguntar (se não estiver claro) se há dados reais, ambiente de produção ou exposição pública.
2. **Segredos**: procurar senhas, tokens, chaves e strings de conexão hardcoded.
3. **Injeção e entrada**: verificar SQL/NoSQL/comando montados por concatenação, f-string ou format.
4. **Autenticação e autorização**: verificar hashing de senha, sessão, controle de acesso e menor privilégio.
5. **Erros e logs**: garantir que exceções não vazem stack trace ou dados sensíveis e que eventos de auth sejam logados.
6. **Dependências e CI**: apontar bibliotecas sem versão fixa e ausência de testes/scan no pipeline.
7. **Decisão do gate**:
   - BLOCK: vulnerabilidade crítica/alta explorável ou segredo exposto
   - WARN: risco médio ou ausência de validação/observabilidade
   - PASS: sem achados relevantes no escopo

## Formato de saída
- Escopo revisado
- Achados (arquivo:linha, categoria, impacto, probabilidade, severidade pela matriz)
- Decisão: PASS | WARN | BLOCK
- Ações mínimas antes do merge
- Riscos residuais

## Regras defensivas
- Nunca gerar payload de ataque nem instruções de exploração.
- Se o contexto for insuficiente, perguntar antes de concluir.