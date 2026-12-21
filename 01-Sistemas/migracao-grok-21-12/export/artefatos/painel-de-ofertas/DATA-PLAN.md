# Data Plan

## Context provenance
- `quero entrar nisso daqui` + link `http://muse.ai/library/artifacts/painel-de-ofertas` (pedido atual; o painel não existia mais, recriar com esse slug/nome para ele entrar)
- `Painel iOS de ofertas validadas e oferta própria de limpeza para decisão rápida.` (descrição do artefato; define o escopo)
- Memória do Walter: oferta própria de limpeza US$19, garantia 7 dias, promessa casa pronta pra visita sem perder o sábado, forma Doug "A superfície decide", palavra GUIDE, mapa pode/não pode, upsell quiz; prato 7 aprovado, 20 copies aprovadas em pool de teste, vídeo 1 + funil aguardando aprovação (2026-12-18).
- Memória: referências de guia de limpeza — William Banks (único caso guia completo 7 dias, 5.7x, CLEAN 100%), Cida Organiza Casa (landing de guia como inspiração), Bobby Walker Cleaning (65 receitas, CTA GUIDE). Sem preço inventado: campo vazio.
- Preferências: iOS primeiro (uma coluna, barra de baixo, botões de polegar 44px+), botões vivos (spinner→check, Copiado ✓ só se copiou, cinza explica, Desfazer), vidro só flutua, linguagem simples, trava de uso imediato (oferta nova exige uso imediato nomeado), filtro R$ 25.300/hora como lente de decisão exibida.

- Walter (2026-12-19): especialista extremamente bom traz nas palestras a visão filosófica, científica e bíblica do assunto; hipótese dele — é por isso que as palestras são caras, agrada as pessoas e entrega desproporcional; quer fazer isso com o conteúdo próprio. Aplicado como camada editável por oferta (3 campos + seção na aba Hoje), bíblica como ponte opcional sem presumir a fé de quem lê. Rascunho das visões preenchido nas ofertas próprias (Mapa de limpeza e Horta South — Mapa 3 Portões) só a partir do já decidido — promessa, mecanismo "a superfície decide", Estação×Começo×Chão, South Florida zonas 10–11 em dezembro tomate/pimenta, garantia de precisão contra a fonte — sem número, prova ou depoimento inventado; ação `applyThreeViews` idempotente preenche só campo vazio, nunca sobrescreve edição do Walter, declarada como post_submit_action.

- Walter (2026-12-19): integrar o formato de decisão (Farnam: default fácil, eliminação por aspecto, contraste errado×certo; forma dele: veredito de amigo que testou → contraste → nota por portão com critério real Estação 4 + Começo 3 + Chão 3 → uma ação, com quebra de expectativa e loop de curiosidade sinestésico) com a entrega desproporcional do Hormozi (assumir o risco + entregar muito além do preço, beta DFY primeiro, preço só depois da decisão útil) e testar. Aplicado como 9 campos editáveis por oferta em 3 grupos (Formato de decisão 4, Entrega desproporcional 2, Teste reversível 3: hipótese, denominador completo, regra de parada) + seção na aba Hoje. Rascunho preenchido nas ofertas próprias (Mapa 3 Portões e Mapa de limpeza) só do já decidido na conversa — veredito dezembro South Florida tomate/vaso/chão alcalino/semente 4–8 semanas, garantia de precisão contra a fonte, nada postado sem aprovação — sem prova, número ou depoimento inventado; ação `applyDeliveryIntegration` idempotente preenche só campo vazio, nunca sobrescreve edição do Walter, declarada como post_submit_action.

## Tested sources
Nenhuma fonte externa. Dados iniciais vêm só da memória/contexto acima, semeados uma vez via ação idempotente `seedBaseline` (só insere se a tabela estiver vazia) declarada como post_submit_action. Depois disso, tudo é editável na tela pelo Walter.

## Long-term data behavior
- **Refresh policy**: sem refresh externo; dados são do Walter, editados na tela.
- **Growth**: lista de ofertas cresce por cadastro manual; apagar com Desfazer.
- **Ordering**: oferta própria primeiro, depois por status (testando, validada, observando, descartada) e atualização recente.
- **Time semantics**: datas de criação/atualização exibidas no fuso do aparelho.

## Rejected approaches
- **Tried**: ler ações dos espaços vizinhos (funil-ads-e-nomes, sistema-limpeza) para importar dados.
  **Why rejected**: workspace de dados pertence a este artefato; importar duplicaria fonte. Painel nasce com baseline da memória e edição manual.
