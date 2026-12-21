---
id: banco-abastece-primos-diario
enabled: true
owner: goal:banco-outliers-de-v-deos-e-an-ncios
execution:
  kind: space_action
  slug: marca-mundo-e-rotinas
  action: requestFeedFromBank
  args: {"origem":"rotina"}
mode: task
schedule:
  kind: daily
  timezone: America/Sao_Paulo
  time: 09:00:00
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"[REDACTED-UUID]","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"[REDACTED-UUID]"}'
  presentation_locale: pt-BR
---
Invoke the web artifact's published scheduled action and retain its run history.

Decisão de foco (18/12, Walter): ao abastecer os primos a partir do Banco Outliers (fonte única), horta em casa é a concentração principal e recebe prioridade máxima de alimentação, leitura e uso; limpeza doméstica é secundária, somente como Teste B claramente rotulado, sem deslocar a horta nem virar concentração/produto paralelo. Preservar o filtro ≥2x a média do perfil (número exato) para qualquer outlier alimentado e a trava de uso imediato: item só entra no primo com uso imediato nomeado (peça a gerar com framework existente, primo alimentado hoje ou melhoria no ar); acúmulo sem uso perde prioridade. Nada postar sem aprovação de Walter; parar só em promessa, preço e gasto. Nota de execução: este job é space_action (marca-mundo-e-rotinas/requestFeedFromBank) e o corpo é contexto de histórico, não instrução executada — a prioridade horta/Teste B limpeza só passa a mandar de fato quando a ação do artefato a aplicar; até lá, vale como registro da ordem de Walter ligado a este job.
