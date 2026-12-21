# Registro de Mudanças — o que entrou, o que saiu, quem aprovou

> Nada entra nem sai do sistema sem linha aqui. Não sonhar, não tirar.
> Mudança de promessa/preço/gasto, de contrato É/NÃO É, ou remoção de etapa/janela/skill: só Walter aprova.

## Formato

| Data | O que mudou | Por quê (evidência/log) | Quem aprovou | Onde foi aplicado |
|---|---|---|---|---|
| AAAA-MM-DD |  |  | Walter / Beto | arquivos |

## Registros

| Data | O que mudou | Por quê (evidência/log) | Quem aprovou | Onde foi aplicado |
|---|---|---|---|---|
| 2026-12-11 | Contrato epistemológico É / NÃO É / NÃO SONHAR / NÃO TIRAR aplicado, específico por papel | Walter: epistemologia é essencial pra não perder o fio; NÃO É cria barreira contra sonhar acrescentar ou tirar sem autorização | Walter ("sim, aplique") | 13 `~/workspace/agentes/*/AGENTE.md` + 17 skills de Walter em `~/workspace/custom-skills/*/SKILL.md` (cofre, modo-compra, skills-60, poder, marcas-irresistiveis + 6 sub-skills, micro, iceberg, tomada, engenharia, briefing, low_ticket). Fora: editor-ninja (terceiro) e model_winning_reels (não listada) |
| 2026-12-11 | Piloto automático criado: destino+limites uma vez, Beto/Gutin roteiam 13 janelas, só 3 pedágios promessa/preço/gasto, log de erros e este registro | Walter: carro manual engasga; quer automático sem perder decisão final do que entra, sem trocar marcha toda vez | Walter ("depois monte o piloto automático") | `~/workspace/agentes/PILOTO-AUTOMATICO.md`, `LOG-ERROS.md`, `REGISTRO-MUDANCAS.md` |
| 2026-12-14 | Mapa de gatilhos ligado nas 13 janelas + rotina 8h: abrir mapa e fonte primária do gatilho antes de qualquer output | Walter (14/12): epistemologia não estava sendo executada, outputs não usavam boa parte do armazenado (ex. mini-VSL VTurb); mapa existia só no índice/roteiro, nenhuma janela nem a rotina 8h apontava pra ele | Walter (pediu forma de gerar gatilhos e usar partes específicas do GitHub sem se perder) | 13 `01-Sistemas/janelas/*.md` + cron conteudo-do-dia-8h regra (7); filtro 8h intacto |

| 2026-12-21 | Primeiros princípios v2 aprovados e instalados como constituição (8 princípios; storytelling/produto/valor/retenção-usabilidade/posicionamento/heurísticas dentro dos 8) | Walter: reduzir Farnam/GitHub/tudo a primeiros princípios; ajuste 20/12 com as 6 famílias; "Aprovo v2" 21/12 05:40 -03 | Walter | skill `primeiros-principios-constituicao` + referências, `01-Sistemas/PRIMEIROS-PRINCIPIOS-CONSTITUICAO.md` (local, push não confirmado), ponteiros em 18 skills, PILOTO/RANKING. Artefatos: builder dedicado pendente. Consertos peça segunda: decisão separada pendente, NÃO aplicados |
