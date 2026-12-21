# Swipe10 — Agente A — Info / Eden — Auditoria 5 funis (fetch only)

Data fetch: 2026-12-19 16:15 UTC (crawl "less than a minute ago" em todos).
Método: `browser.open` apenas. Sem browser vivo, sem compra/post/gasto, sem submit de formulário, sem clique em checkout/upsell.
Lente: 5 Leis/AIDA (Walter, 9/10 copywriters) — Atenção novo?/pra mim? em 3s; Ideia única em 1 frase; Benefício/resultado nos primeiros segundos; Prova na brecha de desconfiança (reason why/especificidade); Ação exata. AIDA: Interesse = problema, Desejo = solução. Spy pago = estrutura invisível; orgânico = não parecer anúncio. Matriz: AD01 hook, AD02 formato, AD03 nome chiclete, AD04 combinado.
Regra de leitura: só estrutura invisível, sem copiar superfície. Alegação de renda/saúde/prosperidade = alegação do vendedor, não fato. Onde o fetch só trouxe casca de vídeo/JS + rodapé legal, marco **[FALTA — não extraído]** e não invento transcrição, preço, bundle ou upsell.

## Resumo executivo

| # | Funil | Fetch | O que o fetch realmente entregou | Blocos visíveis | Veredito 5 Leis (só visível) |
|---|---|---|---|---|---|
| 1 | SIMPROFITS (info) | 2/2 fetched, 0 blocked | Presell quiz 2 linhas; VSL = título + 740 linhas de Privacy/Terms/FTC/Earnings (sem headline/oferta/preço da VSL) | presell-quiz → VSL(casca) → rodapé legal; checkout/bundle/upsell só via Terms | Atenção/Benefício fortes na presell; Prova/Ação da oferta [FALTA] |
| 2 | The 7 Amens (prosperity info) | 1/1 fetched | Título genérico + 1 frase de promessa devocional | VSL(casca) 1 bloco | Atenção por identidade fé; resto [FALTA] |
| 3 | The Eden Protocol | 2/2 fetched | Presell = título + rodapé; VSL = título "free copy" + disclaimer advertorial/saúde | presell(casca) → VSL(casca) → disclaimer; oferta/checkout [FALTA] | Nome chiclete forte; benefício/prova/ação [FALTA] no fetch |
| 4 | Push Button System (info) | 1/1 fetched | Título apresentação + 1 CTA | VSL(casca) + CTA | Ação visível; atenção/benefício/prova [FALTA] |
| 5 | AICA-247 (info) | 1/1 fetched | Título payout + disclaimers renda/Facebook + gateway | VSL(casca) + rodapé; checkout só nomeado no disclaimer | Atenção/Benefício no título; prova contradita pelo próprio disclaimer |

Padrão comum (estrutura invisível, não superfície): todos são **VSL-first / video-shell** — a persuasão mora no vídeo/JS que o fetch não extrai; a página HTML visível é título + CTA/disclaimer. Logo, qualquer score de Interesse/Desejo do miolo seria invenção. O que dá para auditar com honestidade é: (a) a promessa do título/presell, (b) a arquitetura de blocos e rodapé, (c) a codificação de variação na URL, (d) onde a prova deveria entrar e o que o disclaimer entrega no lugar dela.

---

## 1. SIMPROFITS — info

URLs base (tracking removido): `https://tt-t-sp-1.lovable.app/` (presell) · `https://activesimsystem.com/vsl6-h3-v2-57-exp/` (VSL)
Fetch: **fetched 2/2, blocked 0**. Presell 4 linhas; VSL 740 linhas, das quais ~735 são Privacy Policy + Terms + FTC Compliance + Earnings Disclaimer.

### Ordem de blocos visível
1. **Presell (quiz/qualificação, formato notícia):** masthead de rede de notícias (empréstimo de autoridade/formato) → headline-pergunta de qualificação com valor diário específico em centavos (alegação do vendedor) ligada a um suposto acordo/pagamento por dados de chip → pergunta filtro binária de posse de telefone. Sem texto de corpo, sem botão extraído.
2. **VSL:** título de página "live training" (formato ao vivo/aula) → **[FALTA: player, headline, lead, mecanismo, oferta, preço, garantia, CTA — nada extraído]**.
3. **Rodapé legal (extraído integral):** Privacy (coleta, soft credit inquiry/FCRA, cookies/remarketing, CCPA/GDPR) → Terms → FTC/Compensation/Testimonials → Earnings Disclaimer.
4. **Checkout/bundle/upsell:** não visíveis como página; só inferíveis dos Terms (ver abaixo). Não cliquei, não submeti.

### O que os Terms revelam da arquitetura de oferta (estrutura, não promessa)
- Produto digital + **membership recorrente automática**: US$9,99/mês a partir de 15 dias após a compra, cancelamento por e-mail, sem reembolso proporcional; compras "non-refundable" por acesso imediato (Terms §10, §15).
- **Promotional inclusions / bundle-bônus:** série de revista mensal a US$19,93 + 1 mês grátis de três programas nomeados por sigla (FXR, USADC, Monthly Lift) (Terms §9) — clássico empilhamento de bônus com nomes chiclete próprios, cada um potencial upsell/continuity.
- Preço do produto principal: **[FALTA]** — Terms dizem só "as disclosed at checkout".
- Entidade no rodapé: empresa em Dubai, UAE; lei de Dubai; liability cap US$1; testimonials podem ser atores compensados; **mediana de ganhos declarada US$0 nos últimos 12 meses, maioria sem lucro** (Earnings Disclaimer). Isto é a prova real disponível no fetch — e ela contradiz a headline da presell.

### 5 Leis (evidência visível)
- **Atenção (novo?/pra mim? 3s): FORTE na presell.** Pergunta de qualificação + valor específico + objeto que todo mundo tem (telefone/chip) = novo + pra mim em uma linha. Formato notícia emprestado reduz cara de anúncio (spy: presell disfarçada).
- **Ideia única (1 frase): FORTE.** "Você se qualifica para um pagamento diário ligado ao seu chip?" — uma ideia, sem segunda promessa competindo.
- **Benefício primeiros segundos: FORTE (alegação).** Resultado monetário diário já na headline, antes de qualquer mecanismo.
- **Prova na brecha: FRACA/INVERTIDA no visível.** Especificidade do valor (centavos) simula prova; mas a única prova documental extraída (disclaimer) diz mediana US$0 e atores pagos. Reason why do mecanismo: [FALTA — estaria na VSL].
- **Ação exata: PARCIAL.** Presell pede responder filtro (ação micro, boa); CTA de compra/preço: [FALTA].

### AIDA (distribuição estimada, só blocos visíveis; denominador = 3 blocos presell + título VSL)
Atenção ~50% (masthead+headline) · Interesse/problema ~25% (qualificação/filtro — problema implícito: dinheiro parado/dados usados) · Desejo/solução ~25% (valor diário prometido) · Ação ~0% extraída na VSL [FALTA]. Miolo da VSL (onde Interesse→Desejo deveria morar): **[FALTA]**.

### Matriz
AD01 hook: pergunta-qualificação + valor específico + objeto universal. AD02 formato: presell notícia/quiz → VSL "live training". AD03 nome chiclete: SIMPROFITS / Sim Profits (+ bônus FXR/USADC/Monthly Lift). AD04 combinado: notícia emprestada × quiz × VSL ao vivo × continuity escondida nos Terms.
### Codificação de variação na URL
Presell `tt-t-sp-1`: canal/fonte (`tt`) + template (`t`) + produto (`sp` = SimProfits) + versão `1`, hospedado em subdomínio descartável de builder (lovable.app) — presell trocável sem tocar domínio da oferta. VSL `vsl6-h3-v2-57-exp`: VSL nº 6, headline `h3`, versão `v2`, variante `57`, `exp` = experimento/teste. Leitura: matriz de teste pesada em headline (h) e versão — exatamente AD01 sendo iterado.

---

## 2. The 7 Amens — prosperity info

URL base: `https://morningfocusdaily.com/watch-us/`
Fetch: **fetched 1/1, blocked 0**. 2 linhas: título placeholder ("Título", em português — resíduo de template) + 1 frase.

### Ordem de blocos visível
1. **VSL (casca):** 1 frase de instrução devocional — ouvir a oração completa e assistir à entrega de bênçãos já nomeadas para a pessoa (alegação do vendedor, enquadramento fé/prosperidade). Player/headline/oferta/preço/CTA: **[FALTA]**.
2. Presell/offer/checkout/bundle/upsell: **nenhum visível**. Sem rodapé legal extraído.

### 5 Leis
- **Atenção: MÉDIA-FORTE por identidade, fraca por novidade.** "Pra mim?" sim (bênção já com seu nome = personalização predestinada); "novo?" depende do nome do produto (7 Amens — número + palavra sagrada repetida), que **não aparece** na frase extraída.
- **Ideia única: FORTE.** Um ritual, um resultado. Nada compete.
- **Benefício primeiros segundos: FORTE (alegação).** Benefício na mesma frase da instrução; zero mecanismo antes do benefício.
- **Prova na brecha: [FALTA].** Nenhum reason why, especificidade ou autoridade extraída; a prova provável é testemunho/escritura dentro do vídeo.
- **Ação exata: PARCIAL.** Ação ritual clara (ouvir/assistir); ação comercial [FALTA].

### AIDA (1 bloco visível)
Atenção+Benefício fundidos ~100% do visível; Interesse/problema implícito (bênção retida/não entregue) sem bloco próprio; Desejo = a entrega prometida; Ação comercial [FALTA]. Distribuição do miolo: **[FALTA]**.

### Matriz
AD01 hook: bênção já nomeada/predestinada (perda se não ouvir). AD02 formato: VSL devocional "watch" (domínio morning-focus-daily = rotina matinal, hábito diário embutido no nome do domínio). AD03 nome chiclete: The 7 Amens (número + gesto verbal repetível). AD04 combinado: rotina da manhã × ritual contado × promessa personalizada.
### Codificação de variação
`watch-us`: ação (`watch`) + geo/idioma (`us`) — variação por mercado, não por headline. Domínio genérico de hábito (não nome do produto) = reutilizável para outros rituais/ofertas da mesma audiência.

---

## 3. The Eden Protocol

URLs base: `https://special.biblereports.com/free-eden-health-book` (presell) · `https://special.biblereports.com/vsl-the-eden-protocol1766420858437` (VSL)
Fetch: **fetched 2/2, blocked 0**. Presell 8 linhas (título + rodapé); VSL 8 linhas (título + disclaimer). Conteúdo de venda: **[FALTA — vídeo/JS]**.

### Ordem de blocos visível
1. **Presell:** título com marca de mídia bíblica ("Special Bible Reports") + nome do protocolo → rodapé (copyright 2020-2025, links Disclaimer/Privacy/Terms/DMCA/Support apontando para domínios de homesteading/helpdesk — rede de sites irmãos) → não-afiliação Facebook.
2. **VSL:** título de oferta de cópia gratuita do livro/protocolo → disclaimer: advertorial, histórias dramatizadas/fictícias, receitas/preservação/remédios naturais/autossuficiência = educação geral, **não é conselho médico** → não-afiliação Facebook.
3. **Offer/checkout/bundle/upsell:** nenhum visível. "Free copy" sugere front-end grátis/livro como isca com monetização posterior (frete, bundle, upsell) — **hipótese de estrutura, não fato extraído [FALTA]**.

### 5 Leis
- **Atenção: MÉDIA.** "Novo?" pelo nome (Éden = origem/pureza + Protocol = método); "pra mim?" fraco no visível — nenhum sintoma/público nomeado no fetch.
- **Ideia única: FORTE.** Um protocolo, um livro. Nome carrega a ideia inteira.
- **Benefício primeiros segundos: FRACO no visível.** Benefício é "cópia grátis" (oferta), não resultado de saúde (alegação estaria no vídeo). Grátis baixa atrito, mas não diz o resultado.
- **Prova na brecha: INVERTIDA no visível.** O disclaimer admite dramatização/ficção e nega conselho médico — a brecha de desconfiança (saúde) é respondida legalmente, não com prova. Reason why/especificidade: [FALTA].
- **Ação exata: PARCIAL.** Pegar a cópia grátis é ação clara; formulário/preço/frete [FALTA] (não submeti).

### AIDA (blocos visíveis: 2 títulos + 2 disclaimers)
Atenção (marca+nome) ~40% · Desejo (grátis) ~20% · Prova/desconfiança tratada via disclaimer ~40% · Interesse/problema 0% visível [FALTA — mora no vídeo]. É o funil onde o rodapé legal ocupa a maior fatia do HTML.

### Matriz
AD01 hook: origem bíblica + protocolo (pureza antiga × método moderno). AD02 formato: advertorial de mídia bíblica → VSL livro grátis. AD03 nome chiclete: **The Eden Protocol** — o mais forte dos 5 (2 palavras, imagem + sistema). AD04 combinado: autoridade escritural emprestada × homesteading/autossuficiência × isca livro.
### Codificação de variação
Presell `free-eden-health-book`: oferta (`free`) + produto (`eden`) + categoria (`health`) + formato (`book`) — slug legível/SEO. VSL `vsl-the-eden-protocol` + sufixo numérico longo `1766420858437` (timestamp/ID de build): página gerada/clonada por campanha, sem versionamento legível (≠ SIMPROFITS). Subdomínio `special.` = edição especial/reportagem, reforça formato mídia.

---

## 4. Push Button System — info

URL base: `https://pushmysystem.io/vv/`
Fetch: **fetched 1/1, blocked 0**. 2 linhas: título "Presentation" + CTA de acesso imediato.

### Ordem de blocos visível
1. **VSL/apresentação (casca):** título + 1 botão CTA. Headline, lead, mecanismo, prova, oferta, preço, garantia: **[FALTA]**.
2. Presell/checkout/bundle/upsell/rodapé: nenhum extraído.

### 5 Leis
- **Atenção: [FALTA] no visível** — depende 100% do criativo/vídeo; o nome promete facilidade extrema (apertar botão = sistema faz).
- **Ideia única: FORTE no nome.** Um gesto, um sistema.
- **Benefício primeiros segundos: [FALTA]** — "acesso imediato" é benefício de entrega, não resultado.
- **Prova na brecha: [FALTA].** Nenhuma especificidade/reason why extraída.
- **Ação exata: FORTE.** Único dos 5 com CTA comercial extraído, verbo + imediatismo, sem ambiguidade.

### AIDA (2 linhas visíveis)
Ação 50% · Atenção (nome) 50% · Interesse/Desejo 0% visível [FALTA]. Página é só moldura do vídeo + botão — distribuição real mora no vídeo.

### Matriz
AD01 hook: facilidade absoluta (botão). AD02 formato: apresentação/VSL enxuta (`.io` = tech/SaaS). AD03 nome chiclete: Push Button System (gesto + sistema, repetível). AD04 combinado: promessa de zero esforço × CTA imediato.
### Codificação de variação
`/vv/`: sigla curta de formato (provável video/vsl variant) — variação mínima/opaca, domínio carrega o produto (`pushmysystem` = posse "meu sistema").

---

## 5. AICA-247 — info

URL base: `https://aica247.com/direct-vsl-1`
Fetch: **fetched 1/1, blocked 0**. 17 linhas: título + disclaimers + gateway.

### Ordem de blocos visível
1. **VSL (casca):** título em caixa alta com payout confirmado + resgate de dinheiro grátis agora (alegação do vendedor). Player/headline/oferta/preço: **[FALTA]**.
2. **Rodapé:** não-endosso Facebook → earnings aspirational/não típicos/sem garantia → disclaimer de renda → gateway de pagamento nomeado (Explodely, Orlando FL) com suporte — único funil com **checkout/gateway identificado** no fetch.
3. Bundle/upsell: nenhum visível.

### 5 Leis
- **Atenção: FORTE e agressiva.** Payout "confirmado" (fato consumado, não possibilidade) + grátis + agora = novo/pra mim/urgência em 1 linha. Cara de anúncio máxima (oposto do orgânico).
- **Ideia única: FORTE.** Dinheiro já liberado, só resgatar.
- **Benefício primeiros segundos: FORTE (alegação).** Resultado no título, antes de mecanismo.
- **Prova na brecha: INVERTIDA.** "Confirmado" simula prova; o disclaimer logo abaixo diz aspirational, não típico, sem garantia. Especificidade/reason why: [FALTA].
- **Ação exata: FORTE no título** (resgatar agora), mas destino/preço [FALTA].

### AIDA (título + 3 blocos disclaimer)
Atenção+Benefício+Ação fundidos no título ~25% das linhas · desconfiança/prova legal ~75%. Interesse/problema e Desejo/solução do miolo: **[FALTA — vídeo]**.

### Matriz
AD01 hook: payout confirmado/resgate (perda do que já é seu). AD02 formato: direct VSL (sem presell — slug diz). AD03 nome chiclete: AICA-247 (sigla tech/IA-sounding + 247 = sempre ligado; opaco, memorável por estranheza). AD04 combinado: urgência × grátis × gateway terceiro.
### Codificação de variação
`direct-vsl-1`: rota (`direct`, sem presell/quiz) + formato (`vsl`) + versão `1`. Domínio = nome do produto + 247.

---

## Síntese — estrutura invisível transferível (sem superfície)

1. **Casca VSL + rodapé legal é a arquitetura padrão pago info/prosperidade/saúde:** persuasão no vídeo, HTML só título/CTA/disclaimer. Auditar funil pago por fetch = auditar promessa do título + arquitetura de oferta nos Terms, não o miolo.
2. **Atenção/Benefício/Ação moram no título/presell; Interesse (problema) é implícito** (dinheiro parado, bênção retida, saúde perdida) e Desejo (solução) é nomeada, não explicada — explicação é o vídeo. Nos 5, nenhum bloco visível gasta linha com problema antes do benefício.
3. **Prova na brecha é substituída por especificidade simulada** (valor em centavos, "confirmado", nome bíblico) **e o disclaimer entrega o oposto** (mediana US$0, atores, ficção, aspirational). Para horta: a brecha equivalente (funciona no meu clima/espaço?) pede reason why real e específico — é onde dá para ser melhor que o swipe, não igual.
4. **Nome chiclete carrega ideia única** nos 5 (número+ritual, origem+protocolo, gesto+sistema, sigla+247, chip+lucro). AD03 é o ativo mais visível e mais copiável como estrutura.
5. **Monetização escondida é padrão:** continuity automática + bônus nomeados (SIMPROFITS Terms), livro grátis como isca (Eden, hipótese), gateway terceiro (AICA). Preço/bundle/upsell reais: **[FALTA nos 5]** — exigiriam clique/checkout, fora do escopo.
6. **Codificação de variação revela maturidade de teste:** SIMPROFITS itera headline/versão/experimento na URL; 7 Amens varia geo; AICA rota; Eden gera página por build; Push Button opaco. Para teste reversível horta: adotar padrão `vsl-hN-vN-exp` desde o dia 1.
7. **Spy pago × orgânico:** presell-notícia/quiz (SIMPROFITS) e advertorial-mídia (Eden) disfarçam anúncio; direct VSL caixa-alta (AICA) é anúncio puro. Orgânico horta deve pegar a estrutura (qualificação, nome, ideia única) sem o disfarce de autoridade emprestada.

## Limites desta auditoria
- Vídeo/JS não extraído em nenhum dos 5: lead, mecanismo, história, prova social, oferta, preço, garantia, bundle, upsell, downsell = **[FALTA]** salvo onde Terms/disclaimer revelaram (SIMPROFITS continuity/bônus; AICA gateway).
- Nenhum formulário submetido, nenhum checkout aberto, nenhuma compra/post/gasto.
- Scores são do visível; um VSL forte pode inverter Prova/Ação — mas isso é hipótese até alguém assistir/transcrever.
