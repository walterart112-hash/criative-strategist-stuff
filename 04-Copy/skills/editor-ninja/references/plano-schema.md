# plano.json: o roteiro de edição que o render executa

Todos os tempos estão em **segundos na linha do tempo JÁ CORTADA** (`palavras_corte.json`). Caminhos são relativos à pasta do plano.

## Campos
| Campo | Tipo | Obrigatório | O que faz |
|---|---|---|---|
| `formato` | `"split"` \| `"wide"` | sim | tela dividida 1080x1920 ou 16:9 1920x1080 |
| `receita` | `S1`..`W3` | sim | referência seguida (references/referencias.md) — só registro |
| `video` | caminho | sim | `corte.mp4` |
| `palavras` | caminho | sim | `palavras_corte.json` |
| `cortes` | caminho | recomendado | `cortes.json` |
| `rosto` | caminho | recomendado | `rosto.json` |
| `saida` | caminho | sim | ex: `../../prontos/2026-11-25_historia_wide.mp4` |
| `cor` | texto | não | `auto` (padrão, mede a luz) `natural_quente` `limpo_neutro` `filme_quente` `noturno_frio` `noturno_verde` `escuro_intenso` `preto_e_branco` `saturado_pop` `nenhum`. Noturnos são bloqueados em vídeo de dia |
| `grao` | 0–0,3 | não | granulação leve (só noite/cinema) |
| `vinheta` | bool | não | escurece bordas (só noite/cinema) |
| `abertura` | `corte` \| `fade` \| `letterbox` | não | início do vídeo |
| `final` | `fade` | não | fade pro preto no último 0,5s |
| `letterbox_fixo` | 0–0,12 | não | barras pretas fixas |
| `punch_in` | `{"auto":false}` | não | DESLIGADO por padrão. Nenhuma ref usa zoom pulando |
| `timeline` | lista | não | cenas. Trechos sem item = `fala` |
| `legenda` | objeto | não | estilo e ajustes |
| `destaques` | lista | não | palavras grandes (0–2 por vídeo) |
| `sem_legenda` | lista `{ini,fim}` | não | esconde legenda nesses trechos |
| `headline` / `headlines` | objeto / lista | não | caixa de texto do gancho (S2) |
| `textos` | lista | não | textos livres (CTA, números) |
| `musica` | objeto | não | trilha, nível medido relativo à voz |
| `exportar_sem_musica` | bool | não | padrão `true`: gera também `_sem_musica.mp4` |
| `sfx` | lista | não | padrão vazio. Máx. 3, só arquivo real |
| `lufs` | número | não | volume final (padrão -14) |
| `qualidade` | `"alta"` | não | encode mais lento e melhor |

### `timeline[]`
```json
{"ini": 0.0, "fim": 2.8, "estado": "split", "broll": "broll/01.mp4", "broll_ini": 0.0, "mov": "nenhum"}
```
- `estado`: `fala` (pessoa em tela cheia), `split` (só no formato split), `broll` (tela cheia).
- `broll`: vídeo ou imagem (print). `broll_ini`: segundo de início do clipe.
- `mov`: `nenhum` (padrão das refs pra vídeo real), `zoom_in` lento (só foto/print), `zoom_out`.
- `brilho`/`saturacao`: ajuste fino pra casar a cor do take com o A-roll.

### `legenda`
```json
{"estilo": "sans_vazio", "tamanho": 0.05, "sombra": 3, "posicao": {"x": 0.3, "y": 0.5}}
```
Só `estilo` é necessário.
- `estilo`: `emenda` (S1/S2, padrão do split: light creme, frase inteira; `minimal` no split vira `emenda`) `minimal` `amarela` (S3) `sans_vazio` (W1/W3) `serif_karaoke` / `serif_palavra` (W2) `bold_branca` `palavra_ativa` `nenhuma`
- `tamanho` (fração da altura), `fonte`, `cor`, `sombra` (0–4), `max_palavras`, `max_caracteres`, `maiuscula`, `animacao` (`palavra` = cada palavra entra com fade só quando é falada, frase sai com fade; `fade` `pop` `subir` `karaoke`), `fade_in_ms`/`fade_out_ms` (palavra), `espacamento`.
- `posicoes`: `"variar"` (muda de lugar a cada FRASE: abaixo do queixo, esquerda/direita do rosto, topo, cantos de baixo; calcula pelo `rosto.json`, nunca no rosto; destaques ficam abaixo do queixo) ou lista de nomes (`abaixo` `esquerda` `direita` `topo` `baixo_esq` `baixo_dir`). Só 16:9. Com legenda grande (≥0.09) use `max_caracteres` ≤14 pra caber nas laterais.
- `y_fala` (só split): altura da legenda no estado `fala` quando o meio da tela cai no rosto (calculado sozinho pelo `rosto.json`).
- `halo`: `true` ou força (0.5–1.5): sombra escura difusa em volta do texto, deixa a legenda legível em take claro sem caixa preta.
- `enfase`: lista de índices de palavras que aparecem em outra fonte DENTRO da frase (`fonte_enfase`, padrão `instrument_italic`; `escala_enfase`, padrão 1.3). Ex.: Inter semibold + palavra-chave em serif itálica. Use em 6–10 palavras-chave, nunca em toda frase.
- Posição automática: split = emenda; wide = lado vazio (rosto de lado) ou abaixo do queixo (rosto no centro). Nunca no rosto.
- A legenda quebra no fim de cada frase (`fim_frase` vem da transcrição), mesmo com fala rápida.

### `destaques[]`
```json
{"palavra": 42, "texto": "Fiquei", "pequeno": null, "fonte": "inter_bold", "escala": 2.3, "min_dur": 0.8}
```
`palavra` = índice `i` em `palavras_corte.json`. Sem SFX.

### `headline`
```json
{"linhas": ["O maior veneno pra quem tem rinite", "não é a poeira, não é o ácaro", "e muito menos o mofo."],
 "italico": ["rinite"], "ini": 0, "fim": 3.0, "cor_caixa": "#E5141B", "cor_texto": "#FFFFFF", "y": 0.475, "tamanho": 0.028}
```

### `textos[]`
```json
{"texto": "comenta NINJA", "ini": 52.0, "fim": 54.5, "fonte": "inter_light", "cor": "#FBE7CF", "tamanho": 0.042, "x": 0.5, "y": 0.5, "animacao": "corte"}
```
Na tela dividida, texto segue a cara da legenda `emenda` (acima). Texto grande em bold (Archivo Black/Inter Bold) foi reprovado, inclusive no CTA.

### `musica`
```json
{"arquivo": "musica.m4a", "ini_musica": 12.0, "abaixo_da_voz_db": 18, "ducking": true, "fade_in": 0.4, "fade_out": 1.5}
```
- O render mede a loudness da voz e da música e coloca a música `abaixo_da_voz_db` abaixo (mínimo 12). Depois mede de novo já com ducking; se sair de 14–24 dB, recalibra; se ficar <12 dB, reprova.
- Mais baixa (S1/S2): `abaixo_da_voz_db: 22`. Normal: 18. Nunca menos de 14 sem motivo.
- `ducking`: `"suave"` (padrão, cede ~2–3 dB na fala), `"forte"` (antigo, some no celular) ou `false`.
- Silêncio no começo do arquivo é pulado sozinho: a música toca desde o 1º frame.
- `ajuste_db`: ajuste fino opcional.

### `sfx[]`
```json
{"arquivo": "../../biblioteca/sfx/whoosh_real.wav", "t": 12.4, "volume_db": -18}
```
Arquivo real. Volume máx. -10 dB (o render limita). Mais de 3 → o render recusa.

## Catálogo de fontes (`fonte`)
| chave | cara | uso típico |
|---|---|---|
| `inter_light` / `inter_reg` / `inter_semibold` / `inter_bold` / `inter_bolditalic` | sans neutra | minimal, amarela, headline |
| `intertight_reg` / `intertight_bold` / `intertight_bolditalic` | sans apertada | sans_vazio, destaque |
| `fraunces_bold` / `fraunces_black` | serif bold editorial | serif_karaoke |
| `dmserif` | serif display elegante | destaque elegante |
| `playfair_bolditalic` / `instrument_italic` | serif itálica | palavra emocional, contraste |
| `montserrat_xbold` | sans geométrica pesada | palavra_ativa |
| `archivo_black` / `anton` / `bebas` | impacto / condensada | CTA, números, destaque intenso |
| `space_grotesk` | tech | conteúdo de IA/tech |
| `dmsans_med` | sans amigável | leve/didático |

---


## Exemplo S1 (tela dividida, dica de saúde, de dia)
```json
{"formato": "split", "receita": "S1", "video": "corte.mp4", "palavras": "palavras_corte.json",
 "cortes": "cortes.json", "rosto": "rosto.json", "saida": "../../prontos/2026-11-26_omega_split.mp4",
 "cor": "auto",
 "timeline": [
  {"ini": 0.0, "fim": 2.4, "estado": "split", "broll": "broll/01_mulher_cansada.mp4"},
  {"ini": 6.1, "fim": 8.3, "estado": "split", "broll": "broll/02_salmao.mp4"},
  {"ini": 14.0, "fim": 16.2, "estado": "split", "broll": "broll/03_exame.mp4"}],
 "legenda": {"estilo": "minimal"},
 "musica": {"arquivo": "musica.m4a", "abaixo_da_voz_db": 22},
 "sfx": []}
```

## Exemplo W3 (16:9, história pessoal, noite)
```json
{"formato": "wide", "receita": "W3", "video": "corte.mp4", "palavras": "palavras_corte.json",
 "cortes": "cortes.json", "rosto": "rosto.json", "saida": "../../prontos/2026-11-26_historia_wide.mp4",
 "cor": "auto", "grao": 0.2, "vinheta": true, "abertura": "corte",
 "timeline": [
  {"ini": 0.7, "fim": 1.4, "estado": "broll", "broll": "../../biblioteca/broll/amigos_jantar.mp4"},
  {"ini": 2.0, "fim": 2.6, "estado": "broll", "broll": "../../biblioteca/broll/viagem_noite.mp4"},
  {"ini": 4.9, "fim": 5.5, "estado": "broll", "broll": "../../biblioteca/broll/corredor.mp4"}],
 "legenda": {"estilo": "sans_vazio"},
 "destaques": [{"palavra": 9, "texto": "Fiquei", "pequeno": null, "fonte": "inter_bold"}],
 "musica": {"arquivo": "musica.m4a", "ini_musica": 20, "abaixo_da_voz_db": 18},
 "sfx": []}
```

## Exemplo W2 (16:9, frase forte, pessoa no centro, 1 take)
```json
{"formato": "wide", "receita": "W2", "video": "corte.mp4", "palavras": "palavras_corte.json",
 "rosto": "rosto.json", "saida": "../../prontos/2026-11-26_disciplina_wide.mp4",
 "cor": "auto", "abertura": "letterbox",
 "legenda": {"estilo": "serif_karaoke"},
 "musica": {"arquivo": "musica.m4a", "abaixo_da_voz_db": 18},
 "sfx": []}
```
