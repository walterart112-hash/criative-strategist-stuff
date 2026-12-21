# Fontes de design — os 5 repositórios e referência por decisão

Detalhe de `SKILL.md`: o que tirar de cada um dos 5 repositórios que o Walter mandou em 2026-12-16 (PDF `Pixel - 5 repositórios de design para o Claude.pdf`) e a lista de referência por decisão (RocketMove, PDF baixado em 2026-12-16). Abrir ao escolher ferramenta de design ou referência de tela; a regra executável (botões vivos, vidro só flutua, DESIGN.md, eval) fica na skill.

## Os 5 repositórios — o que tirar de cada um
1. **React Bits** (DavidHDev/react-bits) — 215+ componentes/fundos animados React, MCP do shadcn; tem Pro pago. Uso nosso: inspiração de microinteração pra web/landing. Não é componente iOS; fundo chamativo em tela utilitária de limpeza = fora (calma, confiança, desempenho).
2. **AI Website Cloner** (JCodesMore/ai-website-cloner-template) — reconstrói site de referência em Next.js. Uso nosso: estudar estrutura de landing de referência. Nunca copiar identidade, texto, asset ou UI de concorrente.
3. **/awwwards + /jury** (juliobsz/skills) — criar mirando padrão premiado; júri avalia Design/Usabilidade/Criatividade/Conteúdo e diz o que refazer até 8/10. Sem ligação com o prêmio Awwwards. Uso nosso: rodada de crítica, com critérios adaptados ao iOS (toque, safe area, Dynamic Type, VoiceOver, reduzir movimento). Estética premiada não pode prejudicar tarefa utilitária.
4. **Hallmark** (Nutlope/hallmark) — 50 temas, sugere 3 compatíveis, constrói e revisa sinais de "site com cara de IA"; redesign de página existente. Uso nosso: revisão anti-genérico antes de entregar tela/landing.
5. **Awesome DESIGN.md** — arquivos DESIGN.md que traduzem estilo de marca (Stripe/Apple/Airbnb) em instrução pro Claude; análises independentes, sem ligação com as marcas. Correção registrada: não é spec do Google. Uso nosso, o encaixe mais forte: **DESIGN.md próprio** como fonte única (abaixo), não copiar marca alheia.

Cuidado do próprio PDF: comando `$`/npx roda no terminal e exige Node; comando `›` é dentro do Claude Code; skill trabalha com as permissões do Claude Code. Instalar só o necessário e ler o README antes. Nada disso é instalado na máquina do Walter sem ele pedir — ele é iOS, roda aqui.

## Referência por decisão (RocketMove, PDF baixado 2026-12-16)
Antes referência: 1 frase decisão tela facilita. Referência anotada decisão resolve + adaptar + não copiar.
Apple animação etapa; Duolingo onboarding decisão pequena; Linear ação frequente fixa; Pentagram hierarquia título longo; MUJI 1 cor selecionado; Airbnb filtros ativos/contagem/limpar; Aesop foto repetível; Notion blocos tarefa; Stripe demonstrar fluxo real; Framer salvando/salvo/falha retry.
Estados aceite: carregando, vazio, erro recuperável, sucesso, offline. Proposta/plano → aprovação → etapas → teste celular realista.
