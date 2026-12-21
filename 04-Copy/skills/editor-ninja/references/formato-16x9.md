# 16:9 (`"formato": "wide"`), 1920x1080 horizontal

O arquivo final é **horizontal de verdade** (as 3 referências são 1280x720), não 9:16 com tarja.
Referências: **W1** (rapaz na rua à noite, 24s), **W2** (rapaz no quarto, 1 take, 24s), **W3** (rapaz na poltrona, storytelling, 68s).

O 16:9 exige **decisão**. Antes de editar, escolha o modo e escreva o porquê no `direcao.md`.

## Os 3 modos
| Modo | O que é | Quando | Ref |
|---|---|---|---|
| **A: só legenda dinâmica** | timeline vazia (só `fala`), legenda forte | take único bom, fala direta/conselho/opinião, pessoa carismática, cenário bonito | W2: zero cortes em 24s |
| **B: só takes sobrepostos** | B-roll em tela cheia com a voz por baixo, legenda `nenhuma` ou mínima | fala narrativa/visual, vídeo contemplativo, imagem conta mais que texto | W3 0–12s |
| **C: legenda + takes** | os dois | storytelling longo (>40s), fala que alterna lembrança e reflexão | W3 inteiro, W1 |

**Regra de decisão:**
1. Conte as frases da transcrição com **imagem concreta** (lugar, objeto, ação, lembrança). Menos de 15% -> **A**. Mais de 40% e fala calma -> **B**. No meio -> **C**.
2. Take único, sem erro e com menos de 35s -> tende a **A**.
3. Fala muito rápida (mais de 3 palavras/s) -> não use 1 palavra gigante por vez (`serif_karaoke`), use `sans_vazio`/`minimal` com 2–4 palavras.
4. Se o bruto tem erros e precisa de muitos cortes -> evite A puro. Use C (o B-roll esconde os cortes). Nada de zoom pulando.

## Estilos de legenda do 16:9
**`serif_karaoke`** (W2)
- 1 palavra por vez, serifada bold grande, branca, logo abaixo do rosto (~68% da altura).
- A palavra entra cinza-azulada e vai **pintando de branco** no ritmo da fala (karaokê).
- Vibe: reflexão, disciplina, conselho íntimo. Pede pessoa centralizada.

**`sans_vazio`** (W1, W3) — padrão validado com criador real (26/11), já ligado sem configurar:
- **Grande** (≈9,5% da altura, 1–3 palavras, máx. 14 caracteres). As refs medem ~3–5%, mas no celular o 16:9 ocupa só a largura da tela: pequeno = "ruim de ver". Grande ganhou.
- **Palavra só quando falada** (`animacao: "palavra"`): cada palavra entra com fade curto no instante em que é dita, no lugar final dela; a frase sai com fade. Nunca mostrar a frase inteira antes da fala. Karaokê pintando cinza->branco foi reprovado ("ridículo").
- **Posição muda a cada frase** (`posicoes: "variar"`): abaixo do queixo, esquerda/direita do rosto, topo, cantos de baixo. Calculado pelo `rosto.json`; nunca no rosto. Com rosto de lado, ainda vale o lado vazio.
- **Halo** escuro difuso (não é caixa) pra ler em take claro.
- **Jogo de fontes**: Inter semibold + 6–10 palavras-chave em `instrument_italic` dentro da frase (`enfase`) + 2 destaques (um `intertight_bold`, um `instrument_italic`).
- Vibe: cinema, documentário, "vídeo caro".

**Destaque tipográfico** (W1 "saber / **Fazer.**", W3 "**Fiquei**")
- Palavra grande bold (ou bold itálica), às vezes com palavrinha pequena em cima. Mesmo lugar da legenda.
- 1 a cada 5–10s, só na palavra de emoção ou virada.

**`nenhuma`**: modo B, ou trechos de B-roll contemplativo (use `sem_legenda` em trechos).

**Variação de fonte**: as fontes estão no catálogo (`plano-schema.md`). Combine 1 fonte de legenda + 1 de destaque, nunca 3+. Serif com serif bold (fraunces_bold + fraunces_black), sans com sans (intertight_reg + intertight_bold / intertight_bolditalic), ou contraste sans + serif itálica (intertight_reg + instrument_italic) pra vibe elegante.

## Takes sobrepostos (B-roll) no 16:9
- Sempre **tela cheia** (estado `broll`), a voz continua.
- **Literal à lembrança**: W3 "viajei o mundo" -> Torre Eiffel à noite; "fiz muito dinheiro" -> jantar com amigos; "morando sozinho" -> corredor escuro.
- **Real, não banco**: arquivo pessoal do criador ou filmagem de celular real (YouTube/TikTok via `buscar_midia.py`). Nada de Pexels.
- **Mesma atmosfera**: noite com noite, dia com dia. B-roll claro e saturado num vídeo escuro é proibido.
- 1,5–4s cada. Na história, sequência rápida de 3–5 takes, depois volta pra pessoa e **fica**.
- `mov: "nenhum"` é o padrão das refs (filmagem real já se mexe). `zoom_in` lento só em foto/print.
- Estrutura típica (W3): **abre com a história em B-roll** -> volta pra pessoa na virada -> B-roll só em lembranças pontuais.

## Abertura
- `letterbox`: barras pretas abrindo do centro em 0,6s (W2). Ótimo pra modo A.
- `fade`: sobe do preto em 0,8s (W1).
- `corte`: entra direto (W3).

## Cor e atmosfera
- `cor: "auto"` (padrão): o render mede a luz do bruto. As 3 refs são noturnas porque FORAM GRAVADAS à noite; o filtro não criou a noite.
- Vídeo de dia: fica de dia (`natural_quente` leve). O render bloqueia filtro noturno em gravação diurna.
- `grao` 0–0,3 e `vinheta` só em gravação noturna/cinema (W3).

## Corte
- Corte seco. **Sem punch-in/zoom alternado** (nenhuma das 3 refs usa).
- Modo A com take limpo: quase sem corte. B/C: corte seco entre pessoa e B-roll, nada de transição de template.
- **Zero SFX** (medido nas 3 refs).

## Checklist
- [ ] Modo escolhido e justificado no `direcao.md`?
- [ ] Legenda no lado vazio (não no rosto)?
- [ ] B-roll com a mesma atmosfera?
- [ ] Destaques só em palavras fortes (no máximo 1 a cada 5s)?
- [ ] Abertura definida?
- [ ] Zero SFX? Música ≥12 dB abaixo da voz?
- [ ] Receita (W1/W2/W3) seguida?
