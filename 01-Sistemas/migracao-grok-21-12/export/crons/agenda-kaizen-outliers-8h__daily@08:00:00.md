---
id: agenda-kaizen-outliers-8h
title: 'Agenda 8h: puxar outliers do Banco (fonte única)'
enabled: true
owner: goal:agenda-kaizen-de-processos
execution:
  kind: space_action
  slug: agenda-kaizen
  action: startOutlierSearch
  args: {}
mode: task
schedule:
  kind: daily
  timezone: America/Sao_Paulo
  time: 08:00:00
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"[REDACTED-UUID]","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"[REDACTED-UUID]"}'
  presentation_locale: pt-BR
---
Invoke the web artifact's published scheduled action and retain its run history.

Trava de uso imediato (18/12, ordem de Walter): informação só amarrada ao uso consistente mais rápido possível; prioridade máxima usar os frameworks de conteúdo existentes pra gerar peça pronta pra publicar (aguardando aprovação de Walter, nada posta sem ele) e melhorar o que já está no ar; acúmulo sem uso rejeitado/despiorizado. Nesta puxada de outliers do Banco pra Agenda Kaizen: outlier puxado só vira item se tiver destino de uso imediato nomeado (peça a gerar com framework existente, primo alimentado hoje ou melhoria no ar) — sem uso nomeado, não acumular item na agenda, marcar aguardando uso com o motivo. Parar só em promessa, preço e gasto. Nota de execução: este job é space_action (agenda-kaizen/startOutlierSearch) e o corpo é contexto de histórico, não instrução executada — a trava só passa a mandar de fato quando a ação do artefato a aplicar; até lá, vale como registro da ordem de Walter ligado a este job.

Decisão de foco (18/12, Walter): nesta puxada, horta em casa é a concentração principal e tem prioridade máxima de item, leitura e uso na Agenda; limpeza doméstica é secundária, somente como Teste B claramente rotulado, sem deslocar a horta nem virar concentração/produto paralelo. Preservar o filtro ≥2x a média do perfil (número exato) para outlier puxado. Nada postar sem aprovação de Walter; parar só em promessa, preço e gasto. Vale a mesma nota de execução acima: corpo é registro, a ação do artefato precisa aplicar a prioridade para ela mandar de fato.
