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

## Constituição primeiros princípios v2 (aprovada Walter 2026-12-21)
Gate obrigatório: `~/workspace/custom-skills/primeiros-principios-constituicao/SKILL.md` — 8 princípios, cadeia 1→8, framework é operador com entrada/saída/métrica/corte; sem métrica+corte = biblioteca. Storytelling/produto/valor/retenção-usabilidade/posicionamento/heurísticas vivem dentro dos 8.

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

## Fontes (detalhe)
Os 5 repositórios (React Bits, AI Website Cloner, /awwwards + /jury, Hallmark, Awesome DESIGN.md) e a referência por decisão (RocketMove): `references/fontes-design.md`. O encaixe mais forte é o DESIGN.md próprio, abaixo; nada se instala na máquina do Walter sem ele pedir.

## DESIGN.md próprio (molde pra cada artefato/app novo)
Preencher antes de construir tela nova; guardar junto do artefato, backend:
- Cor: fundo, texto, destaque único, verde do check, cinza do botão apagado — com contraste conferido.
- Tipografia: tamanhos do iPhone, peso, nada de fonte fina ilegível (correção dele na VSL vale pra tela também).
- Espaçamento e alvo de toque (44px+), barra de baixo, safe area.
- Estados de botão: normal, apertado, spinner, check, cinza com porquê, erro com shake+texto.
- Vidro: onde flutua (barra/menu/aviso) e onde nunca entra (card/lista/foto).
- Componentes do nicho: card de tarefa, antes/depois, checklist, paywall, copiar direto, Ideia:/Ref.: quando for artefato do sistema.
- Tom visual: calmo e confiável; uma ideia e uma cor de destaque por tela.

## Eval antes de entregar tela
1. Todo botão que demora mostra spinner→check e trava toque duplo?
2. Copiar só confirma se copiou; cinza explica o porquê; apagar tem Desfazer com tempo real?
3. Vidro só flutua (barra/menu/aviso), nenhum card/lista/foto em vidro, sem vidro sobre vidro?
4. Erro balança com texto; progresso é número real; alvo 44px+; reduzir movimento respeitado?
5. Revisão anti-IA (Hallmark/jury adaptado): parece tela feita pra ele ou template genérico? O que refazer?
6. Nada de dado/função removido pra caber o visual; backend fora da tela?

## Detail Files
- `references/fontes-design.md` — os 5 repositórios de design (o que cada um é, uso nosso, limites e o cuidado com comandos `$`/npx e `›`) e a referência por decisão do RocketMove (uma referência anotada por decisão de tela, estados de aceite). Abrir com `muse.read` ao escolher ferramenta ou referência de tela.
