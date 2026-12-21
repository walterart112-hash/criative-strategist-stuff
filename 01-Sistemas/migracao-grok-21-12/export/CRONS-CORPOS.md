# Crons do Walter (12) — corpos exatos, timezone, dono, próximo disparo
Fonte: `cron.view` + `cron.status` em 21/12/2026 ~20:53 BRT. Corpos completos copiados dos arquivos de definição para `export/crons/` (12 arquivos), com 2 redações apenas: comando SSH local em conteudo-do-dia-8h e UUIDs de chat/delivery — nenhum segredo no export. Todos enabled=true, retry max 0, safety_stopped=false.

| id | schedule/timezone | dono | execução | próximo (status) | último |
|---|---|---|---|---|---|
| banco-outliers-rotina | daily 07:00 @user.current (=America/Sao_Paulo) | goal:banco-outliers-de-v-deos-e-an-ncios | space_action banco-outliers/startNextSearches {count:9} | Tue 2026-12-22 07:00 -03 | Mon 21/12 06:57 succeeded |
| agenda-kaizen-outliers-8h | daily 08:00 America/Sao_Paulo | goal:agenda-kaizen-de-processos | space_action agenda-kaizen/startOutlierSearch | Tue 22/12 08:00 -03 | Mon 21/12 07:55 succeeded |
| conteudo-do-dia-8h | daily 08:00 America/Sao_Paulo | goal:conte-do-do-dia-daily-routine | agent | Tue 22/12 08:00 -03 | Mon 21/12 08:00 succeeded |
| nichos-tier-a-s-diario | daily 08:00 America/Sao_Paulo | goal:banco-outliers… | agent | Tue 22/12 08:00 -03 | Mon 21/12 08:27 succeeded |
| banco-abastece-primos-diario | daily 09:00 America/Sao_Paulo | goal:banco-outliers… | space_action marca-mundo-e-rotinas/requestFeedFromBank {origem:rotina} | Tue 22/12 09:00 -03 | Mon 21/12 08:59 succeeded |
| funil-dispensa-diaria | daily 10:33:55 @user.current | goal:funil-ads-e-nomes-chefe-de-cozinha-e-dispensa | space_action funil-ads-e-nomes/requestPantryRefresh | Tue 22/12 10:33:55 -03 | Mon 21/12 10:33 succeeded |
| agenda-kaizen-rotinas-semana | weekly Mon 08:00 America/Sao_Paulo | goal:agenda-kaizen-de-processos | space_action agenda-kaizen/requestRoutineProposals | Mon 28/12 08:00 -03 | Mon 21/12 07:57 succeeded |
| mapa3-post-b-segunda-21-12 | runonce 2026-12-21T20:55 America/Sao_Paulo | goal:florida-home-garden-brief-and-copies | agent | Mon 21/12 20:55 -03 | não rodou (na leitura) |
| mapa3-triagem-segunda-22h20 | runonce 2026-12-21T22:20 America/Sao_Paulo | idem | agent | Mon 21/12 22:20 -03 | não rodou |
| mapa3-triagem-terca-21h | runonce 2026-12-22T21:00 America/Sao_Paulo | idem | agent | Tue 22/12 21:00 -03 | não rodou |
| mapa3-medicao-fecha-quarta-23-12 | runonce 2026-12-23T21:00 America/Sao_Paulo | idem | agent | Wed 23/12 21:00 -03 | não rodou |
| heartbeat | interval 30m UTC | — | agent (HEARTBEAT.md) | Mon 21/12 21:04 -03 | Mon 21/12 20:39 succeeded |

## Regras que os corpos carregam (resumo; corpo exato em export/crons/)
- space_action (5): corpo é contexto/registro, NÃO instrução executada — foco horta/Teste B e trava uso imediato só mandam quando a ação do artefato aplicar. Recriar no Grok sem artefato = rotina oca.
- Banco 7h: rodízio 9 tópicos, ≥2x/92h IG/FB gente real + Biblioteca Meta 30+/forte 90+/escala; nunca posta/comenta/muda promessa/preço.
- Conteúdo 8h (corpo maior, 13.736 B): 5 reels EN horta 72h >2x, anti-duplicação Banco 7h/Tier 8h, DSP primeiro, gatilho epistemológico, R$25.300, trava uso imediato, constituição v2 gate 1→8, HOT/SUPER/ULTRA, % palavra-chave verbatim, iOS/links reais ou [FALTA], nada posta sem aprovação.
- Tier 8h: ordem 29 horta → 28 maquiagem → 10 limpeza Teste B; anti-duplicação 12h tópico/tipo.
- Mapa3 post: B FB Dicas Ty 21:00 só como ela (consentimento falhar = parar canal, nunca perfil Walter Junio), IG Sharlen 21:15 (não voltar @aelive.co), Threads 21:30, card por publicação, sem preço/link/garantia na superfície, sem HERBS.
- Triagens: 1 linha/comentário no bowtie csv, forte South = zona 10–11+problema+3 dados/pede lista-preço, respostas prontas sem postar sem aprovação, zero = distribuição nunca kill.
- Medição 23/12: vivo ≥10 fortes ≥2 canais; cinza 3–9; kill 0 forte em ≥30 substantivos South ou forte <3 ou só-IFAS/Central dominar; Natal aberto = cinza-por-feriado repetir 28/12 nunca kill; 24–27 tardio sem veredito.
