---
name: screen-pack-edicoes
description: Screen Pack — 6 edições sobre vídeo falando (search-hook, lyric-captions, mind-map, show-proof, logo-drop, video-wall), rodando aqui no neto, sem Mac/Claude Code do Walter. Backend: usar na hora de editar, não despejar na tela.
---

# Screen Pack — edições (backend)

Fonte: `screen-pack.zip` que o Walter achou e mandou em 2026-12-16 ("achei um pack pra edições").
Pack integral em `~/workspace/screen-pack/` (README.txt, PROMPTS.txt, CLAUDE.md, `.claude/commands/*.md`,
`starters/*.html`, `engine/`, `previews/`). Autor no README: Karam Mahaan, feito com Claude Code.
Na tela: vista Edições do Sistema Limpeza (Conteúdo) — só Ideia:/Ref.:/comando, backend fica aqui.

## É / NÃO É
- É: camada de edição sobre vídeo real falando (em pé, uma pessoa, espaço ao lado da cabeça e abaixo do queixo, sem corte nesses segundos).
- NÃO É: filtro, vídeo de IA, prova inventada. Regra do pack = regra do Walter: só coisa verdadeira — palavra dela/dele, página real, logo real, número real. Nunca inventar contagem, citação, claim ou resultado.
- NÃO despejar esta engenharia no frontend (correção do Walter 2026-12-16 nos avatares: backend é pra decidir/construir).

## Roda aqui (provado 2026-12-16, não no Mac dele)
Walter é iOS; ele não precisa instalar nada nem pagar Claude Code. Ele manda o vídeo falando; neto roda.
- ffmpeg 8.1.2 e Node v24 já na máquina; `npm install` feito em `~/workspace/screen-pack` (puppeteer-core, three).
- Chromium próprio do pack em `~/workspace/screen-pack/.tools/chromium` (@sparticuz/chromium via npm; o Chrome da máquina bloqueia render externo).
- uv em `~/workspace/screen-pack/.tools/uv` (0.13.16).
- Adaptação local mínima, atrás de variável: `SCREEN_PACK_NO_SANDBOX=1` adiciona `--no-sandbox --disable-dev-shm-usage` em `engine/render.mjs` e `engine/capture.mjs`. Sem a variável, comportamento original.
- Comando de render aqui: `cd ~/workspace/screen-pack && CHROME_PATH=$HOME/workspace/screen-pack/.tools/chromium SCREEN_PACK_NO_SANDBOX=1 node engine/render.mjs work/<nome>/effect.html [--stills ...]`
- Prova feita: clipe sintético rotulado TESTE → `prep.py --no-matte` → search-hook com pergunta verbatim de comentário ("does it clean dirty tiles") → stills + MP4 1080x1920, 3,0s, h264+aac. Layout sem head.json é chute — com pessoa real, matte/head entram.
- Ainda não provado aqui: `words.py` (faster-whisper, modelo ~480MB na 1ª vez) e `matte_any.py` (rembg, modelo ~170MB, ~1 frame/s). Primeira edição real baixa os dois; avisar que a primeira demora mais.
- iPhone: HDR Video desligado antes de filmar (Ajustes > Câmera > Gravar Vídeo); HDR pode sair cinza. 5–10 min por edição.

## As 6, e onde cada uma entra no nosso funil
1. **search-hook** — pergunta que ela digita, embaixo do queixo, resposta grande. Entra: gancho/atrito, pergunta repetida dos comentários (verbatim, com fonte). Pergunta minúscula, 5–9 palavras, sem "?"; resposta ≤5 palavras, verdadeira no vídeo, sem promessa que o vídeo não faz.
2. **lyric-captions** — legenda grande palavra a palavra, linha acende falando. Entra: estrutura já aprovada (legenda sincronizada palavra a palavra, palavra atual destacada). Linhas 2–5 palavras, quebrar onde respira; conferir palavra acesa = palavra falada em words.json.
3. **mind-map** — 2–3 coisas listadas desenham ao redor dela. Entra: tríade superfície × medida × tempo, ou os 3 ingredientes — só se forem ditos perto (≤5s). Sem lista no vídeo: não inventar, usar lyric-captions.
4. **show-proof** — página real abre acima, linha destacada com marca-texto. Entra: prova/nome/authority com fonte aberta. Página pública, linha exata; se a página diz menos que a fala, parar e avisar. Nunca editar a página.
5. **logo-drop** — marcas citadas caem como logo real, até 4. Entra: produtos caros da prateleira (conceito C) / nomes. Logo real ou nada; nunca desenhar nem usar parecido. Em post pago, regra da marca.
6. **video-wall** — parede dos próprios vídeos tocando. Entra: bastidor/prova de volume, só com vídeos próprios e views reais que ele passar. Sem número dado = sem número na tela. Nunca chutar view.

## Fluxo de cada edição (CLAUDE.md do pack, integral)
1. `uv run engine/words.py "<video>" --lines` — ler o que é dito, escolher o momento (ou o segundo que ele der).
2. `uv run engine/prep.py "<video>" --start <s> --seconds <s> --name <nome>` — frames 1440x2560, matte, audio.wav, head.json. Corte dentro da janela: mover o start.
3. `uv run engine/words.py work/<nome>` — words.json; corrigir grafia errada à mão, manter tempos.
4. `cp starters/<comando>.html work/<nome>/effect.html` e mudar SÓ o bloco CONFIG. Não escrever página do zero nem reestilizar.
5. Stills, abrir todos, corrigir, olhar de novo (checklist do comando em `.claude/commands/<comando>.md`).
6. Render MP4; se quiser, `splice.py` volta pro vídeo inteiro com o som intacto.
7. Entregar: o que foi feito, de que segundo a que segundo, arquivo, o que ainda não está certo. Nada posta sem aprovação dele.

## Regras da tela (pack)
- Imagem nunca recolorida/reluzida/redesenhada/ampliada. Nada cobre olhos, boca, cabelo ou cobertura de cabeça.
- Primeiros 0,1s: imagem limpa. Depois acontece, pousando na palavra.
- Uma ideia e uma cor de destaque por edição. Legível no celular a um braço.
- Sem bounce/spring/shake. Texto de leitura dentro de x 100–980, y 220–1500 (1080x1920): Instagram cobre o resto.
- Halo/falta ao redor da cabeça: olhar matte/f0000.png; outro momento ou refilmar. Palavra atrasada: conferir words.json.

## Eval antes de entregar
1. A edição escolhida nasceu do que é dito no vídeo (não inventei lista/marca/número)?
2. Pergunta/resposta/prova têm fonte real e conferível (comentário verbatim, página, logo, views dele)?
3. Stills abertos e olhados no tamanho do celular, checklist do comando cumprido?
4. Nada cobre rosto/boca/cabelo; texto dentro da área segura?
5. Entrega diz segundos, arquivo e limite honesto — sem afirmar que postou ou que ele aprovou?
