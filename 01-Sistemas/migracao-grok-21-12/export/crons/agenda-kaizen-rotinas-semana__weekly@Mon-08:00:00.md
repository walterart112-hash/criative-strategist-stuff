---
id: agenda-kaizen-rotinas-semana
enabled: true
owner: goal:agenda-kaizen-de-processos
execution:
  kind: space_action
  slug: agenda-kaizen
  action: requestRoutineProposals
  args: {}
mode: task
schedule:
  kind: weekly
  timezone: America/Sao_Paulo
  time: 08:00:00
  dow: [Mon]
metadata:
  tags: [cron:timing-window-start:08:00:00, cron:timing-window:3600s]
  originating_chat_context_json: '{"chat_id":"[REDACTED-UUID]","origin_provider":"main","chat_kind":"direct","event_kind":"message","require_mention":false,"device_id":"[REDACTED-UUID]"}'
  presentation_locale: pt-BR
---
Invoke the web artifact's published scheduled action and retain its run history.

Trava de uso imediato (18/12, ordem de Walter): informação só amarrada ao uso consistente mais rápido possível; prioridade máxima usar os frameworks de conteúdo existentes pra gerar peça pronta pra publicar (aguardando aprovação de Walter, nada posta sem ele) e melhorar o que já está no ar; acúmulo sem uso rejeitado/despiorizado. Nesta proposta semanal de rotinas (seg 8h): rotina proposta só entra se nascer amarrada a uso imediato — gerar com framework existente, alimentar primo hoje ou melhorar o que está no ar — nomeando uso, peça e próximo passo; proposta de só coletar/acumular informação sem uso nomeado perde prioridade e não vira rotina. Parar só em promessa, preço e gasto. Nota de execução: este job é space_action (agenda-kaizen/requestRoutineProposals) e o corpo é contexto de histórico, não instrução executada — a trava só passa a mandar de fato quando a ação do artefato a aplicar; até lá, vale como registro da ordem de Walter ligado a este job.

Decisão de foco (18/12, Walter): rotina proposta nesta revisão nasce com horta em casa como concentração principal e prioridade máxima; limpeza doméstica só como Teste B secundário claramente rotulado, sem deslocar a horta nem virar concentração/produto paralelo. Preservar o filtro ≥2x a média do perfil (número exato) onde a rotina envolver outlier. Nada postar sem aprovação de Walter; parar só em promessa, preço e gasto. Vale a mesma nota de execução acima: corpo é registro, a ação do artefato precisa aplicar a prioridade para ela mandar de fato.
