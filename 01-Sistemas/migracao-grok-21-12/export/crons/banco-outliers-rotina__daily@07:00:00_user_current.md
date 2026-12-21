---
id: banco-outliers-rotina
title: Banco Outliers — rotina diária às 7h
enabled: true
owner: goal:banco-outliers-de-v-deos-e-an-ncios
execution:
  kind: space_action
  slug: banco-outliers
  action: startNextSearches
  args: {"count":9}
mode: task
schedule:
  kind: daily
  timezone: '@user.current'
  time: 07:00:00
metadata:
  tags: [cron:exact-time]
  originating_chat_context_json: '{"chat_id":"[REDACTED-UUID]","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"[REDACTED-UUID]"}'
  presentation_locale: pt-BR
---
Rotina silenciosa do Banco Outliers autorizada pelo Walter: todo dia às 7h, rodízio de 9 tópicos (count 9), chamando startNextSearches do artefato banco-outliers. Só procura e salva no banco: vídeos ≥2x a média do perfil, últimas 92h, Instagram/Facebook, gente real; e ofertas da Biblioteca de Anúncios da Meta (BR e EUA), ativo há 30+ dias (forte: 90+) ou em escala de volume. Nunca posta, nunca comenta, nunca muda promessa nem preço.

Decisão de foco (18/12, Walter): horta em casa é a concentração principal e tem prioridade máxima de busca, leitura e uso neste Banco; limpeza doméstica é secundária, somente como Teste B claramente rotulado, sem deslocar a horta nem virar concentração/produto paralelo. Preservar os filtros acima (≥2x, 92h, gente real, número exato; anúncio 30+/forte 90+ ou escala) e a trava de uso imediato: achado só conta com uso imediato nomeado (peça a gerar com framework existente, primo alimentado hoje ou melhoria no ar); acúmulo sem uso perde prioridade. Nada postar/comentar sem aprovação de Walter; parar só em promessa, preço e gasto. Nota de execução: este job é space_action (banco-outliers/startNextSearches) e o corpo é contexto de histórico, não instrução executada — a prioridade horta/Teste B limpeza só passa a mandar de fato quando a ação do artefato a aplicar; até lá, vale como registro da ordem de Walter ligado a este job.
