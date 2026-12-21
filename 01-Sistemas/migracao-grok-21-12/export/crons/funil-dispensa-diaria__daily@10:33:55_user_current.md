---
id: funil-dispensa-diaria
enabled: true
owner: goal:funil-ads-e-nomes-chefe-de-cozinha-e-dispensa
execution:
  kind: space_action
  slug: funil-ads-e-nomes
  action: requestPantryRefresh
  args: {"motivo":"rotina diária: pesquisa nova dos artefatos e do GitHub entra na dispensa"}
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 10:33:55
metadata:
  tags: [cron:timing-window-start:10:30:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"[REDACTED-UUID]","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"[REDACTED-UUID]"}'
  presentation_locale: pt-BR
---
Invoke the web artifact's published scheduled action and retain its run history.

Decisão de foco (18/12, Walter): na dispensa/funil, horta em casa é a concentração principal e tem prioridade máxima de ingrediente, leitura e uso; limpeza doméstica é secundária, somente como Teste B claramente rotulado, sem deslocar a horta nem virar concentração/produto paralelo. Preservar o filtro ≥2x a média do perfil (número exato) onde o ingrediente vier de outlier e a trava de uso imediato: ingrediente só entra com uso imediato nomeado (peça a gerar com framework existente, primo alimentado hoje ou melhoria no ar); acúmulo sem uso perde prioridade. Nada postar sem aprovação de Walter; parar só em promessa, preço e gasto — nunca mudar promessa/preço nem gastar sem ele. Nota de execução: este job é space_action (funil-ads-e-nomes/requestPantryRefresh) e o corpo é contexto de histórico, não instrução executada — a prioridade horta/Teste B limpeza só passa a mandar de fato quando a ação do artefato a aplicar; até lá, vale como registro da ordem de Walter ligado a este job.
