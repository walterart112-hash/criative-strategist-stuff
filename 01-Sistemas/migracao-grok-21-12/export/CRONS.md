# Crons/rotinas — definições lidas, nada alterado
Fonte: cron.list (include_disabled=true) 21/12 noite. 37 ativos, 0 inválidos, 0 desativados na lista. Arquivos .md em `workspace/goals/<goal>/crons/`, `workspace/cron.d/`, `workspace/system-cron.d/` são cópias de leitura — editar arquivo NÃO muda agendamento.

## Do Walter (12, incl. heartbeat)
| id | quando | dono | título |
|---|---|---|---|
| banco-outliers-rotina | diário 07:00 | goal:banco-outliers-de-v-deos-e-an-ncios | Banco Outliers — rotina diária às 7h |
| agenda-kaizen-outliers-8h | diário 08:00 | goal:agenda-kaizen-de-processos | Agenda 8h: puxar outliers do Banco |
| conteudo-do-dia-8h | diário 08:00 | goal:conte-do-do-dia-daily-routine | Conteúdo do dia às 8h |
| nichos-tier-a-s-diario | diário 08:00 | goal:banco-outliers… | Nichos Tier A/S — disparo automático |
| banco-abastece-primos-diario | diário 09:00 | goal:banco-outliers… | (primos 9h) |
| funil-dispensa-diaria | diário 10:33:55 | goal:funil-ads-e-nomes-chefe-de-cozinha-e-dispensa | (dispensa) |
| agenda-kaizen-rotinas-semana | semanal seg 08:00 | goal:agenda-kaizen-de-processos | — |
| mapa3-post-b-segunda-21-12 | runonce 2026-12-21 20:55 | goal:florida-home-garden-brief-and-copies | Mapa 3: postar variante B (FB+IG+Threads) |
| mapa3-triagem-segunda-22h20 | runonce 2026-12-21 22:20 | idem | triagem comentários segunda |
| mapa3-triagem-terca-21h | runonce 2026-12-22 21:00 | idem | triagem terça |
| mapa3-medicao-fecha-quarta-23-12 | runonce 2026-12-23 21:00 | idem | fechar medição B |
| heartbeat | intervalo 30m | — | sistema de presença |

Corpos completos: ler via cron.view por id ou nos .md dos goals (caminhos na lista). Não copiados aqui para não duplicar/divergir — Agente 2/3 exporta corpo exato se Grok for recriar rotina.

## Sistema (25, não migrar)
feed-pulse-00…23 (diário a cada hora) + profile-image (168h). Runtime-managed.

## Regra Natal ligada à medição
Fecha qua 23/12 noite; 24–27 só tardio; denominador aberto = cinza-por-feriado, repetir 28/12, nunca kill. Kill/distribuição ainda pendente de decisão (ver DECISOES-CONTAS.md) — cron de medição não deve ler silêncio de conta vazia como kill de demanda sem decisão do Walter.
