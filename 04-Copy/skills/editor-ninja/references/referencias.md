# As 6 referências — ficha de cada uma e como replicar

Regra: TODA edição começa escolhendo UMA destas receitas (a mais parecida com o vídeo bruto) e seguindo ela. Não inventar estilo fora delas. Escreva no `direcao.md`: "Receita: W3" (ou S1, etc.) e por quê.

Medições feitas nos arquivos originais (áudio e frames). Onde diz "medido", é número real.

**Veja antes de editar:** `references/refs_visuais/` tem a folha de frames de cada receita (o vídeo inteiro, em ordem: estados, legenda, takes, cor): `S1.jpg`, `S2.jpg`, `S3.jpg`, `W1.jpg`, `W2.jpg`, `W3.jpg`, e o close da emenda da tela dividida (`S1_emenda_zoom.jpg`, `S2_emenda_zoom.jpg`: degradê e legenda light creme em tamanho real). Abra a da receita escolhida e copie o que vê. Os vídeos originais não vêm na skill (são de outros criadores); as folhas servem só de estudo.

---

## TELA DIVIDIDA (9:16)

### Regra comum às 3 (medido nos contact sheets)
- A pessoa fica **em tela cheia na maior parte do tempo**. A divisão (B-roll em cima, pessoa embaixo) só aparece **nos trechos em que a fala cita algo visual**. S1 ≈ 40% do tempo dividido, S2 ≈ 45%, S3 ≈ 55%.
- Ao dividir: B-roll ocupa a metade de cima, pessoa a metade de baixo enquadrada pelo rosto, emenda com degradê suave de ~8% da altura (a B-roll se dissolve na imagem da pessoa, nunca linha dura).
- Legenda (S1/S2): estilo `emenda` — frase de **3 a 5 palavras** entrando inteira, Inter Light creme `#FBE7CF`, fica **na emenda** (≈50% da altura) quando dividido e no **mesmo lugar** quando a pessoa está em tela cheia. Nunca muda de lugar à toa.
- B-roll é **gente real, filmada de celular** (UGC): pessoa comendo, assoando o nariz, mulher no trabalho, exame, comida em close. **Nada com cara de banco de imagem** (ator sorrindo, estúdio, luz perfeita).
- Corte de B-roll dura 1,5–3 s e entra exatamente na palavra que ele ilustra.
- SFX: medido — picos de áudio nos cortes quase iguais ao acaso (S1 60% vs 51%, S2 67% vs 63%). Ou seja: **praticamente sem efeito sonoro**. S3 tem um pouco mais (79% vs 64%): no máximo um whoosh baixinho em troca de B-roll forte.
- Música: baixa, quase de fundo. Medido grave/voz: S1 0,024 · S2 0,020 · S3 0,151.

### S1 — nutricionista, produto (Vhita), luz de dia, sala clara
- Ritmo calmo/informativo. Fala direto pra câmera, gestos com a mão.
- B-roll: salmão cortando, carne no prato, mulher se espreguiçando na janela, exame de densitometria, senhora trabalhando — tudo literal do que ela fala ("ômega 3" → salmão).
- Legenda: sans **light creme quente** (medido: #F6DBBB a #FFF0DC), média (~4,2% da altura), frase inteira de 3–5 palavras, sem caixa, sem contorno, sombra escura difusa. Fonte: `inter_light` (estilo `emenda`).
- Cor: natural, quente leve, sem filtro escuro.
- Produto aparece na mão dela (A-roll), não em overlay.
- Como replicar: `legenda.estilo: emenda`, `cor: auto`, música bem baixa (`abaixo_da_voz_db: 22`) ou sem, `sfx: []`, B-roll UGC literal 1,5–3 s, split só nesses trechos.

### S2 — saúde (rinite, disbiose), luz de pôr do sol
- Hook: abre com B-roll + **caixa vermelha com texto branco** em 3 linhas, palavra-chave em *itálico* ("rinite"). Só no hook.
- Depois: igual S1 — legenda `emenda` (light creme, frase inteira), split nos momentos visuais.
- B-roll: mulher comendo doce de pote, mulher apertando o nariz, mulher comendo pão, mulher fazendo careta — UGC de celular, close, luz caseira.
- Como replicar: S1 + headline de hook (caixa vermelha, 3 linhas, palavra-chave itálico) nos primeiros 2–3 s.

### S3 — tech/marketing (IA, anúncios), noite, quarto escuro
- Energia mais alta, fala rápida.
- B-roll: carro de luxo, olho com código (cinematográfico), cena de GTA, prints de YouTube, latas de energético com splash, print da ferramenta, tela de oferta (Black Friday). Mistura de **print de tela real + imagem cinematográfica do próprio assunto**.
- Legenda: **amarela, bold, 1–2 palavras**, na emenda. Fonte: `montserrat_xbold`/`inter_bold` amarelo (#F5D400 aprox.).
- Cor: noite natural, contraste médio. Sem filtro em cima.
- Como replicar: `legenda.estilo: amarela`, prints/telas do que ele cita, whoosh só em 1–3 trocas fortes (opcional), música presente mas embaixo da voz.

---

## 16:9 (horizontal)

### W1 — "precisa ser bom" — noite, mato/cidade ao fundo, pessoa à direita
- **Sem B-roll** (só 1 inserção rápida no início). A edição é: cortes secos de silêncio + legenda.
- Legenda: sans **fina, branca, pequena**, frase curta com reticências ("Mas isso..."), posicionada **no lado vazio** (esquerda-centro, altura dos olhos). Fonte: `intertight_reg`/`inter_reg`, tamanho ≈ 3% da altura — pequeno mas legível com sombra.
- Medido: **0 SFX**. Música bem baixa (grave/voz 0,050).
- Cor: escura natural (já era noite). Não escureceu nada que era claro.
- Como replicar: modo "só legenda no vazio", `sfx: []`, sem zoom, sem B-roll, cor = da fonte.

### W2 — "unsatisfied" — noite, quarto, pessoa centralizada
- **Sem B-roll.** Uma palavra por vez.
- Legenda: **serif bold grande branca** (tipo Fraunces Black), 1 palavra, centralizada horizontal, **abaixo do queixo/no peito** (≈ 55–60% da altura). Fonte: `fraunces_black`.
- Medido: SFX nos cortes 20% vs 38% acaso → **nenhum**. Música presente, baixa (grave/voz 0,125).
- Palavra entra cinza-azulada e pinta de branco no ritmo da fala (karaokê).
- Como replicar: `legenda.estilo: serif_karaoke` (ou `serif_palavra` sem o efeito de pintar), abaixo do rosto, `sfx: []`, `abertura: letterbox`.

### W3 — storytelling "fiquei duro" — noite, sala escura, pessoa sentada à direita
- É a receita de **história pessoal**.
- Abertura: montagem rápida (corte a cada 0,6–0,8 s nos primeiros 6 s — medido: 0,7 / 1,4 / 2,0 / 2,6 / 3,0 / 4,1 / 4,9 / 5,5) alternando A-roll e **filmagens pessoais dele** (amigos rindo no corredor, Torre Eiffel à noite, rua à noite, sombra de pessoas). Depois desacelera.
- B-roll = **arquivo pessoal / filmagem de celular real**, escura, granulada, combinando com a cor do A-roll. NUNCA banco de imagem.
- Legenda: sans **fina branca pequena**, frase curta, no **lado vazio** (esquerda) quando é A-roll; **centralizada** quando é B-roll tela cheia.
- Destaque: 1–2 vezes no vídeo inteiro, palavra-chave grande — "Fiquei" em sans bold grande + "duro." em serif itálico menor embaixo. Fontes: `inter_bold` + `instrument_italic`/`playfair_bolditalic`.
- Cor: escura, fria-esverdeada leve, porque a filmagem já era noturna.
- Medido: SFX nos cortes 43% vs 54% acaso → **nenhum**. Música presente mas embaixo (grave/voz 0,137).
- Como replicar: montagem inicial curta com B-roll próprio/real, legenda fina no vazio, 1–2 destaques serif+itálico, `sfx: []`, sem zoom.

---

## O que NENHUMA referência faz (proibido)
- Efeito sonoro em cada legenda / em cada corte.
- Zoom pulando a cada corte (punch-in alternado).
- Filtro escuro em vídeo gravado de dia.
- Banco de imagem (Pexels/Pixabay/Mixkit/Envato) — tudo é UGC real, print real ou filmagem própria.
- Música competindo com a voz.
- Transição de template (glitch, spin, zoom blur).

## Escolha da receita (rápido)
| Vídeo bruto | Receita |
|---|---|
| 9:16, dica/explicação, produto, saúde, de dia | S1 (S2 se o hook for forte/polêmico) |
| 9:16, tech/negócio/IA, energia alta, cita marcas/telas | S3 |
| 16:9, opinião curta, pessoa num lado do quadro | W1 |
| 16:9, motivacional/frases fortes, pessoa centralizada | W2 |
| 16:9, história pessoal, passado, virada | W3 |
