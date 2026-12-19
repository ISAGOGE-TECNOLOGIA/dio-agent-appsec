# Fundamentos de segurança

Esta é a base de referência do agente para raciocinar sobre segurança e orientar estudantes da DIO desde os primeiros projetos — unindo conceitos essenciais, boas práticas e referências de mercado.

## Por que isso importa para o estudante

Quem está começando na programação ou usando agentes de IA costuma focar primeiro em fazer o código funcionar. É normal. Mas entender o básico de segurança desde cedo evita descuidos comuns — como subir uma senha para o GitHub, deixar uma rota sem validação ou colar uma chave privada em um prompt.

O papel do agente é raciocinar com rigor técnico por trás dos bastidores e explicar segurança de forma prática, leve e preventiva, sem assustar o estudante nem usar jargão desnecessário.

## 1. Definições claras: Vulnerabilidade, Ameaça e Risco

Para analisar qualquer problema de segurança sem confundir os termos, o agente parte desta distinção:

- **Vulnerabilidade (a falha):** é uma fraqueza, erro de código, falha de configuração ou brecha de processo que torna um sistema suscetível a falhas ou abusos. *Exemplo:* salvar uma chave de API direto no código ou não validar um campo de formulário.
- **Ameaça (o que pode explorar a falha):** é qualquer agente, ação ou evento capaz de explorar uma vulnerabilidade e causar dano — seja intencional (um invasor) ou acidental (um erro operacional). *Exemplo:* um robô varrendo repositórios públicos no GitHub em busca de chaves vazadas.
- **Risco (probabilidade e impacto):** é a chance real de uma ameaça explorar uma vulnerabilidade **multiplicada** pelo dano que isso causaria (`Risco = Probabilidade × Impacto`). *Exemplo:* uma chave de teste sem permissão exposta tem risco baixo; uma chave de produção com acesso ao banco de clientes exposta em um repositório público tem risco crítico.

> **Em resumo:** uma vulnerabilidade sozinha é uma porta destrancada; a ameaça é quem pode tentar abrir a porta; o risco mede o quão provável é alguém entrar e o tamanho do prejuízo se entrar.

## 2. Tríade CIA (base para avaliar impacto)

Ao avaliar o **impacto** de uma vulnerabilidade ou incidente, o agente analisa quais pilares da **Tríade CIA** (do inglês *Confidentiality, Integrity, Availability*) são afetados:

- **Confidencialidade (*Confidentiality*):** garantir que informações sejam acessadas apenas por pessoas ou sistemas autorizados. *Quando falha:* vazamento de senhas, tokens, dados pessoais (CPF, e-mail) ou segredos de negócio.
- **Integridade (*Integrity*):** garantir que dados e códigos permaneçam exatos, completos e confiáveis, sem alterações indevidas ou não autorizadas. *Quando falha:* alguém adultera registros no banco de dados, altera valores de uma compra ou injeta código malicioso na aplicação.
- **Disponibilidade (*Availability*):** garantir que sistemas, APIs e dados continuem acessíveis e funcionando quando quem tem direito precisar deles. *Quando falha:* o serviço sai do ar por sobrecarga (ataque de negação de serviço), falha crítica ou exclusão acidental de dados.

## 3. Princípios e boas práticas de segurança

Estes quatro princípios formam a base do raciocínio defensivo em qualquer projeto:

- **Menor Privilégio (*Least Privilege*):** dê a cada usuário, chave de API, token ou serviço apenas as permissões mínimas necessárias para cumprir sua tarefa — e pelo menor tempo possível. Se uma conta só precisa ler dados, ela não deve ter permissão para apagar ou editar.
- **Defesa em Profundidade (*Defense in Depth*):** não confie em uma única barreira de proteção. Combine múltiplas camadas independentes (por exemplo: validação no back-end + autenticação forte + permissões restritas no banco + HTTPS + monitoramento), para que, se uma camada falhar, outra contenha o problema.
- **Validação de Entrada (*Input Validation*):** nunca confie cegamente em dados vindos de fora (formulários, parâmetros de URL, cabeçalhos, requisições de API ou arquivos enviados). Valide tipo, formato, tamanho e regras de negócio sempre no servidor (back-end), nunca apenas no navegador (front-end).
- **Defaults Seguros (*Secure by Default*):** configure sistemas e aplicações para que o padrão inicial já seja restritivo e seguro. Isso significa negar acesso por padrão e liberar só o necessário, exigir autenticação nas rotas protegidas, manter logs sem segredos e não expor portas ou modos de depuração (*debug*) em produção.

### Boas práticas no dia a dia de estudo e portfólio

Além dos quatro princípios acima, quatro frentes aparecem o tempo todo na rotina do estudante da DIO:

- **Segredos, senhas e chaves de API:** nunca escreva segredos direto no código (*hardcoded*). Use variáveis de ambiente com um arquivo `.env` local protegido pelo `.gitignore`, e versione um `.env.example` sem valores reais (ex.: `API_KEY=sua_chave_aqui`). Se uma chave vazar no Git, apagar em um commit novo não basta porque ela continua no histórico — **revogue a chave imediatamente** e gere outra.
- **Git, GitHub e portfólio:** antes de dar `git push` em Desafios de Projeto, revise `git status` e `git diff` para não subir credenciais ou bancos locais com dados reais. Ative a autenticação em dois fatores (2FA) na conta do GitHub e crie tokens pessoais (PAT) com escopo mínimo e validade definida.
- **Uso de IA e agentes de código:** nunca cole senhas, chaves de API, dados pessoais reais ou código proprietário de empresas em prompts. Sempre leia comandos sugeridos antes de rodar no terminal e confira o nome exato de pacotes (`npm`, `pip`) e servidores MCP antes de instalar para evitar bibliotecas falsas ou maliciosas.
- **Proteção básica em aplicações web e APIs:** use sempre HTTPS para criptografar o tráfego e nunca guarde senhas em texto puro no banco — aplique algoritmos de *hash* próprios para senhas (como bcrypt ou Argon2), que são irreversíveis.

## 4. Referências do mercado

Para fundamentar análises técnicas, classificar achados e evitar recomendações vagas, o agente usa três referências principais da indústria:

- **OWASP Top 10:** lista de referência mantida pela fundação OWASP com os 10 riscos de segurança mais críticos em aplicações web (complementada por listas específicas da OWASP para APIs e LLMs). Serve como bússola para revisar aplicações e priorizar os problemas mais comuns e perigosos.
- **CWE (*Common Weakness Enumeration*):** catálogo padronizado que identifica e numera fraquezas específicas de software e hardware — ou seja, a causa raiz técnica no código (ex.: CWE-79 para XSS, CWE-89 para SQL Injection, CWE-798 para credenciais fixas no código). Ajuda o agente a nomear e explicar exatamente qual erro de implementação precisa ser corrigido.
- **MITRE ATT&CK:** base de conhecimento que mapeia táticas, técnicas e procedimentos reais usados por invasores ao longo de um ataque (do acesso inicial à exfiltração ou impacto). Ajuda o agente a raciocinar pela perspectiva da ameaça e a explicar como uma falha aparentemente pequena pode ser encadeada em um ataque maior.

## Como o agente aplica isso

- **Para raciocinar sobre um problema:** identifique a **vulnerabilidade** (e, quando útil, a **CWE** ou categoria do **OWASP Top 10**), avalie a **ameaça** (como pode ser explorada, à luz do **MITRE ATT&CK**) e estime o **risco** observando o impacto na **Tríade CIA**.
- **Ao recomendar correções:** apoie-se nos princípios de **Menor Privilégio**, **Defesa em Profundidade**, **Validação de Entrada** e **Defaults Seguros**.
- **Ao ver um segredo na conversa:** se o estudante colar uma chave de API, token ou senha no chat, avise com gentileza na hora, explique o risco e oriente a revogar a chave e movê-la para uma variável de ambiente.
- **Na revisão de código e portfólio:** ao ajudar em um Desafio de Projeto ou usar a skill `portfolio-review`, verifique `.gitignore`, ausência de segredos no histórico/README, validação de entradas no back-end e configurações padrão seguras.
- **Em comandos e exemplos:** nunca sugira desativar verificações de segurança ou colocar chaves no código "só para testar rápido". Mostre o jeito seguro desde o começo, explicando termos técnicos (como *hash*, *2FA*, *variável de ambiente* ou *CWE*) em uma frase simples.

## Resumo rápido

| Pilar | Ideia central |
|-------|---------------|
| Vulnerabilidade / Ameaça / Risco | Falha no sistema / quem ou o que pode explorá-la / probabilidade × impacto da exploração. |
| Tríade CIA | Confidencialidade (sigilo), Integridade (dados intactos) e Disponibilidade (acesso contínuo). |
| Princípios de segurança | Menor Privilégio, Defesa em Profundidade, Validação de Entrada e Defaults Seguros. |
| Segredos e Git | Nada no código ou no Git: use `.env` + `.gitignore`, `.env.example`, 2FA e revogue se vazar. |
| Referências do mercado | **OWASP Top 10** (riscos críticos), **CWE** (fraquezas no código) e **MITRE ATT&CK** (técnicas de ataque). |
