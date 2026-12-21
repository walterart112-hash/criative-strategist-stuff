# Onde buscar material

## PROIBIDO
Pexels, Pixabay, Mixkit, Coverr, Envato, Storyblocks e qualquer banco de imagem/música genérica.
Motivo: cara de stock (ator, estúdio, luz perfeita, cor diferente do vídeo) e música genérica. Nenhuma das 6 referências usa isso.
Também proibido: som sintético genérico de "IA" (whoosh/hit/pop gerados).

## Takes / B-roll (nesta ordem)
1. **Do criador**: `biblioteca/broll/` (filmagens dele, viagens, bastidores). É o que a W3 usa. Sempre olhe primeiro.
2. **Clipes reais da internet — caçar SEMPRE nas 3: YouTube, TikTok e Instagram (Reels).** Gente comum filmando de celular, vlog, cena real do assunto. É o que S1/S2 usam (mulher comendo, assoando o nariz, exame real). **Banco de vídeo nunca**, nem disfarçado no YouTube ("Free 4K Stock", "No Copyright B-roll", VideoHive/Envato): a busca descarta e diz quantos descartou.
   ```
   python SKILL/scripts/buscar_midia.py buscar "woman blowing nose" --n 8              (YT + TikTok + Insta)
   python SKILL/scripts/buscar_midia.py info URL URL ...                               (links achados no navegador)
   python SKILL/scripts/buscar_midia.py video URL --ini 14 --fim 17 --out edicoes/E/broll/01.mp4
   ```
   - Busque em inglês E português ("mulher assoando nariz", "pov eating sugar at night", "vlog vet clinic dog sick").
   - Palavras que puxam material real: `vlog`, `pov`, `iphone`, `day in my life`, `real footage`, `bodycam`, `home video`.
   - Baixe só 2–5 s do trecho certo. Evite trecho com texto/legenda/logo de outro canal queimado na tela.
   - TikTok/Instagram: a busca acha os links por buscador web (a busca deles exige login). O DuckDuckGo bloqueia o Python quase sempre (HTTP 202 "anomaly"; Bing/Brave/Startpage também). Rota oficial: `buscar_midia.py navegador "cena 1" "cena 2"` → rode o JS impresso no navegador interno em `https://duckduckgo.com` → `info <links>`. Download de TikTok e Instagram funciona direto (`video URL`).
   - Cena íntima/doméstica (casal na cama, celular na cama, remédio, sofá à noite) mora no TikTok/Instagram, não no YouTube. Descreva como a pessoa posta: "my husband every night", "pov", "storytime", "day in my life".
3. **Print / tela real**: site, app, notícia, número que ele citou → navegador → print → usa como B-roll (S3 faz isso).
4. **Cinematográfico do assunto** (S3/W3): cena de filme/jogo/trailer oficial curta (2–3 s) quando a fala cita aquilo (ex.: GTA). Curto, sem logo de terceiros.

**Teste antes de usar** (folha de contato: `ffmpeg -i X.mp4 -vf "fps=1/3,scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2,tile=5x2" -frames:v 1 g.jpg` → Read): parece filmado por uma pessoa real? Cor e luz combinam com o A-roll (dia com dia, noite com noite)? Se parece propaganda/stock, descarta.

**Erros que já reprovaram take (não repetir):**
- Biblioteca herdada cheia de Pexels: confira a origem em `creditos.md` antes de reusar algo de `biblioteca/broll/`.
- Vlog de estudo com tela do YouTube/UI em outra língua na mesa: descarta ou recorta.
- Take que emenda em outra cena no meio do trecho (ex.: piscina -> mulher na espreguiçadeira): encurte até o corte.
- Resumo animado (desenho) no lugar de filmagem real: não serve; fica no A-roll.
- **Vertical (9:16) dentro do 16:9, mesmo com fundo desfocado: reprovado (27/11).** Confira com `ffprobe` antes de baixar/usar: só largura > altura.
- **Take genérico** (celular rolando feed, cara olhando tela, mão digitando): reprovado (27/11). Só imagem literal e específica do que ele fala.

**Preparar:** `preparar_take.py VIDEO --ini --fim --out broll/NN.mp4 [--formato wide]`: acha a legenda queimada sozinho, recorta fora dela no tamanho do formato, tira o áudio, avisa corte de câmera e grava `_PREVIEW.jpg` pra conferir. Selo/logo de canal no canto que ele não pegar = `crop` manual fora dele.

Anote origem (URL) de tudo em `edicoes/E/creditos.md`.

## Música
1º **o áudio padrão do criador** (`perfil.musica.padrao`), se existir: ele escolheu, é o que menos erra. Senão, escolhida pela **atmosfera da fala de hoje** (ver vibes.md).
1. `biblioteca/musicas/` do criador (se tiver uma que bate com a atmosfera).
2. **Áudio viral / em alta**: TikTok (aba de sons em alta, áudios de "edit"), YouTube (busca + ordena por views).
   ```
   python SKILL/scripts/buscar_midia.py buscar "sad piano edit audio" --n 15
   python SKILL/scripts/buscar_midia.py audio URL --ini 0 --fim 70 --out edicoes/E/musica.m4a
   ```
   - Prefira instrumental ou versão "slowed/instrumental" (voz cantada briga com a fala).
   - Comece a música no trecho que tem a energia certa (`ini_musica` no plano), não necessariamente no 0.
3. Ouça o trecho antes (ou meça: o render mede loudness).

**Direito autoral (verdade, sem susto):** o Instagram identifica música licenciada no vídeo e pode silenciar o áudio ou limitar o alcance. Por isso o render SEMPRE gera `_sem_musica.mp4`: se o Insta silenciar, posta essa e coloca a mesma música pelo próprio app (biblioteca de áudio do Instagram), que é liberado.

## SFX
Padrão = nenhum (medido nas referências). Se um momento REALMENTE pedir (ex.: S3, troca para uma tela de oferta), baixe um som real e curto (`buscar_midia.py audio`), salve em `biblioteca/sfx/` e use no plano com volume ≤ -16 dB. Máximo 3 por vídeo.

## Fontes de letra
Já instaladas (Google Fonts, OFL). Catálogo em `plano-schema.md`. Fonte nova: adicione em `FONTES` (`scripts/ninja_lib.py`) e rode `setup_ninja.py`.
