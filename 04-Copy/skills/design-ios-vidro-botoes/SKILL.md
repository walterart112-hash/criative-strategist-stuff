---
name: design-ios-vidro-botoes
description: Design iOS-first dos artefatos do Walter — botões vivos, vidro só flutua, DESIGN.md próprio e revisão anti-IA. Backend: aplicar ao construir/editar qualquer artefato ou tela, não despejar na tela.
---

# Design iOS — vidro e botões vivos (backend)

Fontes que o Walter mandou em 2026-12-16, nesta ordem:
1. Foto com 5 repositórios de design pro Claude + comando dele: "Aplica esses botões nos 6 artefatos".
2. PDF no Drive: `Pixel - 5 repositórios de design para o Claude.pdf` (3 páginas; estrelas/links/comandos apresentados como conferidos em 11/12/2026).
3. Artigo Substack de Felipe Mart sobre o vidro da Apple no app (link que ele mandou logo depois dos botões).

Aplicado e entregue nos 6 englobadores em 2026-12-16: Agenda Kaizen, Sistema Limpeza,
Funil/Ads/Nomes, Marca/Mundo/Rotinas, Base Walter, Banco Outliers. Artefato novo nasce assim;
não esperar ele pedir de novo nem reenviar referência.

## É / NÃO É
- É: regra de construção de tela (iPhone primeiro, uma coluna, barra de baixo, polegar).
- NÃO É: enfeite. Botão que não muda de estado, vidro em card e animação sem função são circo — fora.
- NÃO despejar esta engenharia no frontend. Na tela só o resultado; referência breve se ele pedir.

## Botões vivos (o padrão aplicado nos 6)
- Ação que demora (salvar/criar/buscar/puxar/aprovar): aperta → spinner → check verde. Toque duplo travado enquanto roda.
- Copiar: vira "Copiado ✓" só se copiou de verdade. Falhou: balança e avisa por escrito. Nunca confirmar cópia que não aconteceu.
- Botão cinza/apagado: explica o porquê em texto do lado ou embaixo ("Escreve o nome da rotina pra liberar o botão."). Tocar no cinza balança e mostra o que falta. Cinza sem explicação = defeito.
- Apagar/descartar/arquivar: sem "tem certeza?". Some na hora, aviso com **Desfazer** por 5–7s com barrinha do tempo real; só depois apaga de verdade. Desfazer restaura inteiro.
- Segurar pra confirmar (hold/slide): só onde é irreversível de verdade (ex.: autorizar rotina no Banco Outliers, apagar processo na Agenda). Onde Desfazer cobre, hold não entra.
- Menu **+**: abre opções (o + vira ×), folha sobe de baixo. Chips/segmentados/switch com mola e check; switch elástico com progresso real quando houver número real.
- Erro de formulário: balança (shake) **com o texto do que falta**. Shake sem texto não serve.
- Card cresce ao abrir quando o conteúdo é visual (storyboard, edição, vídeo). Lista comum abre suave, sem crescer à toa.
- Progresso só onde é real: checklist com contagem, barrinha do Desfazer, segundos da gravação. Progresso inventado = fora.
- Alvos de toque 44px+. Respeitar reduzir movimento do aparelho: animações desligam.
- Contraste alto sempre. Vidro fumê escuro tipo PRISM não entrou e não entra sem ele pedir.

## Vidro só flutua (regra do artigo que ele mandou)
- Vidro claro só no que flutua sobre o conteúdo: barra de baixo, botão flutuante, menu, aviso/Desfazer.
- Nunca vidro em card, lista, foto ou texto corrido. Nunca vidro sobre vidro.
- `expo-glass-effect` é app Expo nativo iOS 26+; nos artefatos web é imitação em vidro claro, só barra/botões/avisos. Não prometer vidro nativo em artefato web.

## Os 5 repositórios — o que tirar de cada um
1. **React Bits** (DavidHDev/react-bits) — 215+ componentes/fundos animados React, MCP do shadcn; tem Pro pago. Uso nosso: inspiração de microinteração pra web/landing. Não é componente iOS; fundo chamativo em tela utilitária de limpeza = fora (calma, confiança, desempenho).
2. **AI Website Cloner** (JCodesMore/ai-website-cloner-template) — reconstrói site de referência em Next.js. Uso nosso: estudar estrutura de landing de referência. Nunca copiar identidade, texto, asset ou UI de concorrente.
3. **/awwwards + /jury** (juliobsz/skills) — criar mirando padrão premiado; júri avalia Design/Usabilidade/Criatividade/Conteúdo e diz o que refazer até 8/10. Sem ligação com o prêmio Awwwards. Uso nosso: rodada de crítica, com critérios adaptados ao iOS (toque, safe area, Dynamic Type, VoiceOver, reduzir movimento). Estética premiada não pode prejudicar tarefa utilitária.
4. **Hallmark** (Nutlope/hallmark) — 50 temas, sugere 3 compatíveis, constrói e revisa sinais de "site com cara de IA"; redesign de página existente. Uso nosso: revisão anti-genérico antes de entregar tela/landing.
5. **Awesome DESIGN.md** — arquivos DESIGN.md que traduzem estilo de marca (Stripe/Apple/Airbnb) em instrução pro Claude; análises independentes, sem ligação com as marcas. Correção registrada: não é spec do Google. Uso nosso, o encaixe mais forte: **DESIGN.md próprio** como fonte única (abaixo), não copiar marca alheia.

Cuidado do próprio PDF: comando `$`/npx roda no terminal e exige Node; comando `›` é dentro do Claude Code; skill trabalha com as permissões do Claude Code. Instalar só o necessário e ler o README antes. Nada disso é instalado na máquina do Walter sem ele pedir — ele é iOS, roda aqui.

## DESIGN.md próprio (molde pra cada artefato/app novo)
Preencher antes de construir tela nova; guardar junto do artefato, backend:
- Cor: fundo, texto, destaque único, verde do check, cinza do botão apagado — com contraste conferido.
- Tipografia: tamanhos do iPhone, peso, nada de fonte fina ilegível (correção dele na VSL vale pra tela também).
- Espaçamento e alvo de toque (44px+), barra de baixo, safe area.
- Estados de botão: normal, apertado, spinner, check, cinza com porquê, erro com shake+texto.
- Vidro: onde flutua (barra/menu/aviso) e onde nunca entra (card/lista/foto).
- Componentes do nicho: card de tarefa, antes/depois, checklist, paywall, copiar direto, Ideia:/Ref.: quando for artefato do sistema.
- Tom visual: calmo e confiável; uma ideia e uma cor de destaque por tela.

## Referência por decisão (RocketMove, PDF baixado 2026-12-16)
Antes referência: 1 frase decisão tela facilita. Referência anotada decisão resolve + adaptar + não copiar.
Apple animação etapa; Duolingo onboarding decisão pequena; Linear ação frequente fixa; Pentagram hierarquia título longo; MUJI 1 cor selecionado; Airbnb filtros ativos/contagem/limpar; Aesop foto repetível; Notion blocos tarefa; Stripe demonstrar fluxo real; Framer salvando/salvo/falha retry.
Estados aceite: carregando, vazio, erro recuperável, sucesso, offline. Proposta/plano → aprovação → etapas → teste celular realista.

## Eval antes de entregar tela
1. Todo botão que demora mostra spinner→check e trava toque duplo?
2. Copiar só confirma se copiou; cinza explica o porquê; apagar tem Desfazer com tempo real?
3. Vidro só flutua (barra/menu/aviso), nenhum card/lista/foto em vidro, sem vidro sobre vidro?
4. Erro balança com texto; progresso é número real; alvo 44px+; reduzir movimento respeitado?
5. Revisão anti-IA (Hallmark/jury adaptado): parece tela feita pra ele ou template genérico? O que refazer?
6. Nada de dado/função removido pra caber o visual; backend fora da tela?
