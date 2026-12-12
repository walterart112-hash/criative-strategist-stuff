---
name: keyword-ads-scaling
description: Achar produto/ângulo escalando por keyword search nos anúncios ativos, não por product search — gerar 50 keywords amplas de alto sinal (1–3 palavras) em 6 categorias (core, dor, mecanismo, produto, demográfico, ângulos emergentes), links Facebook Ad Library + GetHookd winning/optimized, ler dias ativos 90+, mesmo ângulo em marcas independentes e landing/oferta. Donos Peter (pesquisa), Meca (minerar low), Luus (tráfego/escala).
---
# Keyword Ads Scaling — keyword search nos ads que já escalam

Origem: texto que Walter trouxe em 12/12/2026 ("The fastest way to find a winning product is not a product search...") e perguntou se dá pra usar como base. Mecanismo extraído integral, comunicação reescrita. Proveniência separada abaixo: fonte ≠ sistema de Walter ≠ aplicação nossa.

## É / NÃO É / NÃO SONHAR / NÃO TIRAR
É: método de **descoberta** — montar lista de keywords do jeito que comprador de direct response pensa (dor, mecanismo, produto, demográfico, ângulo emergente) e ler anúncio ativo que sobreviveu. NÃO É: prova de venda/lucro (anúncio ativo ≠ faturamento verificado), não é product search, não é copiar criativo/oferta alheia, não substitui pesquisa de público verbatim nem Conteúdo do dia. NÃO SONHAR anúncio, dia ativo, marca ou resultado sem abrir a biblioteca; sem acesso, `[FALTA acesso]` e para. NÃO TIRAR categoria porque "não achou nada" numa rodada; pular com critério registrado, nunca apagar do mapa.

## Crença principal (fonte)
O caminho rápido pra produto vencedor não é procurar produto: é keyword search nos anúncios que já estão escalando. Keyword genérica solta ("bloating" sozinho no exemplo da fonte) devolve ruído; lista construída por dor/mecanismo/produto/demográfico/ângulo emergente devolve anúncio rodando há meses. Anúncio longevo se agrupa em poucas palavras simples: keyword ampla de 1–3 palavras pega, frase longa perde.

## Passo 1 — Gerar a lista: 50 keywords, 6 categorias
Entrada: nicho (+ país/mercado; padrão da fonte US). Saída: **50 keywords, 8 ou 9 por categoria**, agrupadas pelo nome da categoria.

Regras de keyword (fonte, sem afrouxar):
1. Cada keyword com **1 a 3 palavras**, nas palavras simples que anunciante e cliente realmente usam.
2. Ampla, mas claramente do nicho. Palavra que pode significar outra coisa ganha a palavra do nicho junto (exemplo da fonte: "dog joint pain", não "joint pain").
3. Sem pergunta, frase ou long-tail.
4. Só letras, números e espaço. Sem símbolo (`+ & /`) nem aspas dentro da keyword.
5. Sem duplicata.

Categorias (combinar palavras com espaço):
1. **CORE** — o nicho em si.
2. **PAIN / OUTCOME** — o problema, ou palavra do nicho + problema.
3. **MECHANISM / ROOT CAUSE** — a causa, ou causa + problema.
4. **PRODUCT / SOLUTION** — o tipo de produto, ou nicho + tipo de produto.
5. **DEMOGRAPHIC** — pra quem é + nicho ou problema.
6. **EMERGING ANGLES** — tendência ou ingrediente novo, sozinho ou + nicho.

Princípio de nomeação (fonte, exemplo gut health): **nomear o sintoma, não o suplemento** — "bloating" para o scroll, "probiotic" não. Traduzindo sem inventar: na categoria dor, palavra que a pessoa sente/diz vence nome técnico do produto.

## Formato de saída e links (fonte)
Pra cada keyword, exatamente 3 linhas e uma linha em branco:
```
KEYWORD: [keyword]
https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&is_targeted_country=false&media_type=all&q=[ENCODED]&search_type=keyword_unordered&sort_data[direction]=desc&sort_data[mode]=total_impressions
https://app.gethookd.ai/explore?query=[ENCODED]&performance_scores=winning%2Coptimized
```
`[ENCODED]` = keyword em minúsculas, cada espaço vira `+`; nada mais muda nos links. Link do Facebook: anúncio ativo ordenado por impressões. Link do GetHookd: só anúncio pontuado **Winning ou Optimized**. Quando a entrega pedida é só a lista, imprimir só isso — sem explicação, bullet ou numeração (regra da fonte pro prompt). País diferente de US: trocar `country=US` pelo mercado da pesquisa e registrar a troca; não fingir que é o link original.

Prompt reutilizável (fonte, estrutura): papel "direct response marketer building a keyword list for Facebook Ad Library and GetHookd research" + `NICHE: [nicho]` + objetivo (keyword ampla de alto sinal que expõe anúncio ativo escalando) + 5 regras + 6 categorias + formato acima + exemplo "anti aging". A skill executa esse prompt direto; não precisa colar em outra IA.

## Passo 2 — Ler o resultado (fonte: 3 leituras)
1. **Ordenar por dias ativos.** Anúncio rodando há **90+ dias** está se pagando. Abaixo disso é teste, não escala — registrar dias exatos, não arredondar pra "escalando".
2. **Mesmo ângulo em várias marcas = mercado, não acaso.** Ângulo repetido em marca independente vale mais que um anúncio isolado bonito.
3. **Clicar até a landing page.** A oferta é metade do produto: ler promessa, mecanismo nomeado, preço, garantia, formato e CTA da página, não só o criativo.

Registro por anúncio achado: keyword que achou, marca, dias ativos, ângulo em 1 frase, gancho, mecanismo nomeado, oferta/preço/garantia da landing, link. Sem esses campos, não vira swipe nem decisão.

## Ligação com o sistema de Walter [sistema prévio, não é da fonte]
- **Repetição = HOT:** ângulo repetido em marcas independentes conta na classificação aprovada 12/12 — HOT 2, SUPER HOT 3–5, ULTRA HOT 6+, contagem bruta ao lado. Crosspost/mesma marca não conta como independente.
- **Swipe:** anúncio 90+ dias com ângulo repetido entra no Pabe como estrutura invisível (gancho, crença principal, micro-crenças em ordem, força de validação), nunca cópia de superfície.
- **Pesquisa:** keyword de dor que retorna anúncio longevo vira hipótese de dor latente pra Peter confirmar em comentário verbatim — biblioteca mostra o que anunciante diz, comentário mostra como prospect pensa. Um não substitui o outro.
- **Oferta:** landing lida alimenta Meca (oferta incomparável, âncora só real) e Luus (matemática de gargalo); preço/gasto continuam pedágio de Walter.
- **Acesso:** Ad Library/GetHookd podem exigir login/consentimento/conta. Sem acesso confirmado, entregar lista + links e marcar `[FALTA acesso]`; nunca inventar anúncio, dia ativo ou score. (Contexto: consentimento Meta Ads Library ficou pendente em 09/12; não repetir chamada sem ok.)

## Exemplo da fonte — gut health (biblioteca pronta)
Fonte anuncia biblioteca GetHookd pra **8 nichos de saúde**, mas o texto que Walter trouxe só mostra **gut health** — os outros 7 são `[FALTA — não vieram no texto]`, não inventar. Keywords de gut health como vieram (20): bloating after eating · constant bloating · stomach bloating · gas and bloating · slow digestion · poor digestion · leaky gut · gut health · gut inflammation · bad gut bacteria · constipation relief · irregular bowel movements · digestive enzymes · probiotic benefits · stomach discomfort · food sensitivity · food intolerance · gut microbiome · gut repair · stomach inflammation. Nota de auditoria: lista pronta é de sintoma (20 keywords, até 3 palavras cada), não está dividida nas 6 categorias do prompt; ao gerar lista nova, vale o prompt completo.

## Exemplo aplicado — cleaning guide [aplicação nossa, hipótese]
Nicho vivo: casa, limpeza e organização, EUA, mulheres 35–55, guia de limpeza (dor latente visita de sábado). Lista completa de 50 com links em `referencias/exemplo-limpeza-50.md`. Agrupada:
- **CORE (8):** cleaning guide · home cleaning · house cleaning · cleaning tips · cleaning hacks · deep cleaning · cleaning routine · cleaning checklist
- **PAIN / OUTCOME (9):** messy house · dirty house · overwhelmed cleaning · guest ready home · clean house fast · house always messy · behind on cleaning · saturday cleaning · cleaning burnout
- **MECHANISM / ROOT CAUSE (9):** hard water stains · mold in bathroom · soap scum · grease buildup · limescale buildup · dust buildup · grime buildup · mildew smell · cleaning mistakes
- **PRODUCT / SOLUTION (8):** cleaning ebook · cleaning planner · cleaning system · room cleaning guide · cleaning recipes · natural cleaning recipes · cleaning chart · cleaning binder
- **DEMOGRAPHIC (8):** cleaning for moms · busy mom cleaning · cleaning for women · homemaker cleaning · working mom cleaning · cleaning over 40 · cleaning over 50 · grandma cleaning tips
- **EMERGING ANGLES (8):** viral cleaning hacks · dollar tree cleaning · amazon cleaning finds · tiktok cleaning hacks · non toxic cleaning · chemical free cleaning · 15 minute cleaning · vinegar cleaning hacks

Leitura esperada [hipótese, não resultado]: keyword de dor ("messy house", "guest ready home", "saturday cleaning") deve expor ângulo de vergonha/visita se ele escala; keyword de produto ("cleaning guide", "cleaning planner") expõe quem já vende guia e a landing dele. Confirmar só abrindo: 90+ dias + mesmo ângulo em marcas independentes + landing. Guardrail de Walter continua: anúncio que ensina mistura no tanque/peróxido+vinagre é afirmação a desmontar, não receita a modelar.

## Auditoria antes de entregar
- [ ] 50 keywords, 8–9 por categoria, 6 categorias nomeadas, sem duplicata
- [ ] Toda keyword 1–3 palavras, só letra/número/espaço, ampla mas do nicho
- [ ] Link Facebook (ativo, impressões) + GetHookd (winning/optimized) por keyword, `[ENCODED]` minúsculo com `+`
- [ ] País registrado; troca de país declarada
- [ ] Leitura: dias ativos exatos (90+ = se pagando), ângulo repetido em marca independente com HOT + contagem bruta, landing/oferta lida
- [ ] Proveniência separada: fonte / sistema de Walter / aplicação-hipótese; `[FALTA]` onde não abriu, não acessou ou não veio no texto
- [ ] Nenhum anúncio/dia/score inventado; pedágios promessa/preço/gasto intactos

## Mapa de cobertura da fonte
Tese (keyword > product search) ✓ integral · prompt (papel, objetivo, 5 regras, 6 categorias, formato, encoding, exemplo anti aging) ✓ integral · por que funciona ✓ · 3 leituras (90+ dias, mesmo ângulo, landing) ✓ integral · biblioteca GetHookd 8 nichos: só gut health veio no texto, 20 keywords ✓, outros 7 `[FALTA]` · links live por nicho da biblioteca: não vieram, regeneráveis pelo formato ✓ · aplicação limpeza: nossa, marcada hipótese.
