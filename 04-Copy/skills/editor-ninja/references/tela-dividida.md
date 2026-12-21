# Tela dividida (`"formato": "split"`), 1080x1920

Baseado em 3 referências analisadas frame a frame: **S1** (mulher, suplemento, 165s), **S2** (mulher, rinite, 178s), **S3** (rapaz, IA/ambição, 63s).

## Medições (fatos)
- Troca de imagem: S1 a cada 4,6s em média (35 trocas), S2 a cada 3,5s (48 trocas), S3 a cada ~3,3s.
- Zero pausas acima de 0,25s. Nunca silêncio.
- Divisão ~50/50. Emenda **suave**: degradê de ~160 px (8% da altura) com curva suave, a B-roll se dissolvendo DENTRO da imagem da pessoa (a pessoa começa por baixo da B-roll). Medido nas refs máximas (28/11). Antes eram 90 px fundindo em cima de preto = linha dura visível (reprovado). O render já faz.

## Layout
- **Em cima**: B-roll. **Embaixo**: a pessoa. Rosto na parte de cima do painel de baixo (olhos ~60–65% da altura total). O render posiciona sozinho pelo `rosto.json`.
- **Legenda na emenda** (meio da tela). É a posição padrão do formato.

## Os 3 estados (medido nas refs)
| Estado | Quando | % do vídeo |
|---|---|---|
| `fala` (pessoa em tela cheia) | padrão: conexão, opinião, produto na mão, CTA, frase sem imagem concreta | 45–60% |
| `split` | a fala cita algo visual (comida, sintoma, ferramenta, lugar) | 40–55% (S1 ~40%, S2 ~45%, S3 ~55%) |
| `broll` (tela cheia) | raro: print/tela de oferta forte | 0–10% |
Nunca mais de ~8s seguidos no mesmo estado. Legenda fica NO MESMO LUGAR (≈50% da altura) em todos os estados.

## B-roll: escolha
1. **Literal**: fala "salmão" -> salmão sendo cortado (S1). "rinite" -> pessoa assoando o nariz (S2). "GTA 6" -> cena/print do jogo (S3).
2. **Emocional**: o público sentindo a dor (S2: careta, nariz entupido, comendo doce à noite).
3. **Prova**: print do site, interface da ferramenta, tela da oferta (S3).
- **UGC real** (gente comum filmando de celular, vlog, luz de casa). Fonte: YouTube + TikTok + Instagram via `buscar_midia.py buscar` (as 3 de uma vez) ou arquivo do criador. Vertical serve aqui (a metade de cima é quase quadrada: 1080x960). **Proibido banco de imagem** (Pexels, Pixabay...): ator sorrindo e luz de estúdio denunciam na hora.
- Busque em inglês e português: "woman blowing nose vlog", "mulher comendo doce de madrugada".
- Sem marca d'água, sem legenda de outro canal estampada.
- Cada B-roll 1,5–3s, entrando exatamente na palavra que ilustra.

## Som (medido)
- SFX: S1/S2 praticamente zero; S3 no máximo um whoosh baixo em troca forte. Nunca em legenda.
- Música: bem baixa (S1/S2 quase imperceptível). S3 presente, mas embaixo da voz.

## Gancho (0–3s)
- **Conteúdo de dor/saúde/alerta**: headline em **caixa vermelha** (#E5141B, texto branco, 1ª linha bold, demais regular, palavra-chave em itálico) na emenda, sobre B-roll de dor. Fica ~3s. Durante a headline, **sem legenda** (`sem_legenda` no plano).
- **Ambição/história**: B-roll forte em cima + primeira palavra de impacto, sem headline.

## Legenda
| Estilo | Quando | Visto em |
|---|---|---|
| `emenda` (padrão; `minimal` vira `emenda` no split) | sério, educativo, saúde, calmo | S1, S2 (refs máximas) |
| `amarela` | ambição, tech, ritmo rápido, masculino/intenso | S3 |
| `palavra_ativa` | energia alta, didático rápido | variação |
| `bold_branca` | leve/divertido | variação |
Destaques: raros (0–2 no vídeo). As refs de tela dividida quase não usam.

**`emenda`, medido nas refs máximas (28/11):** Inter **Light**, cor creme quente `#FBE7CF`, 4,2% da altura (~80 px em 1920), frase de 3–5 palavras (até ~24 caracteres) que entra **inteira de uma vez** e troca seca na próxima frase; nunca 1 palavra sozinha (o render puxa a última do grupo anterior). Sombra escura difusa (halo leve), sem caixa, sem contorno. Fica a 50% da altura em todos os estados; se o rosto do bruto é baixo e o meio cai na boca, no estado `fala` ela desce pra baixo do queixo (`legenda.y_fala` sobrescreve).
Textos "segurados" (ex.: "nothing shows up") usam a mesma cara: `fonte: inter_light`, `cor: #FBE7CF`, `tamanho: 0.042`, `animacao: corte`. Nada de texto grande em bold (nem no CTA).

## CTA
- Pessoa em tela cheia falando o CTA.
- A legenda continua `emenda` (light creme, frase inteira). **Sem texto grande** (Inter Bold/Archivo Black "SAVE THIS VIDEO", "COMMENT FIRE"): as refs não têm e foi chamado de "lixo" num teste real (02/12). Se quiser reforçar a palavra do comentário, segure a frase do CTA na mesma cara da legenda (`textos` com `fonte: inter_light`, `cor: #FBE7CF`, `tamanho: 0.042`).

## Checklist antes de renderizar
- [ ] Receita (S1/S2/S3) seguida?
- [ ] B-roll é real (UGC/print), não banco?
- [ ] Zero SFX (ou 1–3 com motivo)?
- [ ] Nenhum estado passa de ~8s?
- [ ] Todo B-roll tem relação com a frase em que entra?
- [ ] Legenda não briga com headline (`sem_legenda` no gancho)?
- [ ] CTA no fim com a pessoa em tela cheia?
