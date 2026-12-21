# Denominador Reddit — South Florida 10–11 (r/floridagardening)

Data da coleta: 2026-12-19
Escopo pedido: até 20 threads relevantes ou 200 comentários codificados, o que viesse primeiro.
Sem login, sem browser ao vivo, sem post/gasto/preço/promessa.

## Resultado em uma linha

**Denominador acessível = 0 threads / 0 comentários codificados.**
Não é evidência de ausência de demanda nem de compra. É evidência de rota inacessível nesta coleta: busca indexada não retornou nenhuma thread do Reddit e o fetch direto de old.reddit foi bloqueado por política da ferramenta. Centro de compra continua **não validado** por esta fonte.

## Contagens codificadas

| Métrica | Contagem |
|---|---:|
| Threads r/floridagardening acessadas | 0 |
| Comentários codificados comentário a comentário | 0 |
| Geografia verificada South 10–11 (flair/cidade/zona no texto) | 0 |
| FL-geral | 0 |
| Geografia desconhecida | 0 |
| Compra forte (comprou livro/guia/curso; pergunta qual livro comprar; preço) | 0 |
| Compra fraca (busca conselho grátis; elogio) | 0 |
| Autores independentes repetindo problema | 0 |
| Verbatim de thread/comentário com URL/data/upvotes | 0 — nenhum acessado |

Regra de parada (20 threads / 200 comentários) **não foi atingida**; a coleta parou por inacessibilidade, não por saturação.

## Rotas tentadas e status

### 1. Busca web indexada — 0 threads do Reddit em todas

Consultas executadas (2026-12-19):

1. `site:reddit.com/r/floridagardening South Florida zone 10 tomato December` — **No results found.**
2. `site:reddit.com/r/floridagardening Miami beginner when to plant` — **No results found.**
3. `site:reddit.com/r/floridagardening zone 11 book guide recommendation` — **No results found.**
4. `reddit floridagardening moved from north South Florida plants dying` — resultados não-Reddit (Proven Winners, blogs, Houzz); 0 threads.
5. `"r/floridagardening" "South Florida"` — resultados não-Reddit (Costa Farms, guias/calendários); 0 threads.
6. `"floridagardening" reddit Miami tomato` — resultados não-Reddit (guias de tomate Miami/zona 10b); 0 threads.
7. `Reddit Florida gardening zone 10b beginner book` — resultados não-Reddit (livros/guias à venda, ex. preços em páginas de produto); 0 threads. **Não codificado como compra**: página de vendedor não é fala de comprador no Reddit.
8. `"zone 10" "South Florida" reddit gardening calendar plant December` — resultados não-Reddit (calendários zona 10); 0 threads.
9. `"floridagardening" Broward OR "Fort Lauderdale" reddit` — 1 página de estatísticas do subreddit (RedditList, abaixo) + não-Reddit; 0 threads.
10. `"r/floridagardening" beginner` — não-Reddit; 0 threads.
11. `reddit "South Florida" gardening "what can I grow" December tomato` — não-Reddit; 0 threads.
12. `"floridagardening" "zone 10"` — não-Reddit; 0 threads.
13. `"floridagardening" pullpush OR "arctic shift" OR archive reddit posts` — não-Reddit; apareceu r/floridagarden (subreddit **diferente**, não substituído).
14. `"floridagardening" subreddit top posts Miami` — não-Reddit; 0 threads.

Termos do escopo cobertos nas consultas: South Florida, zone 10/11, Miami, Broward/Fort Lauderdale, tomato December, beginner, moved from north/transplant, calendar/when to plant, book/guide.

### 2. Fetch direto old.reddit — bloqueado

- URL tentada: `https://old.reddit.com/r/floridagardening/`
- Status: `browser.open failed: Domain old.reddit.com is blocked by policy` (sem status HTTP da fonte).
- Por instrução do sistema, a mesma requisição **não foi repetida** com outro domínio/endpoint/ferramenta, e arquivos/mirrors de terceiros (Arctic Shift/PullPush, cuja existência apareceu em busca de documentação) **não foram usados** para contornar o bloqueio.
- Consequência: endpoints `.json`, busca interna do subreddit, flair, upvotes, datas e comentários ficaram inacessíveis nesta rota.

### 3. Página de estatísticas do subreddit — acessível, sem threads

Fonte: https://redditli.st/subreddit/floridagardening (crawl 2026-12-19; página diz "Last updated: 2026-10-28 23:13:45")

- Membros/assinantes: **4.813** (dezembro de 2026, segundo a página)
- Criado: **March 28, 2017**
- Média: **8.7 upvotes/post**, **3.8 comments/post**, comment-to-upvote ratio 0.44
- Descrição citada pela página: "Gardening in Florida is like no other place in the United States. This is a place for new and old Florida gardeners to share information and learn."
- Crescimento reportado: +686 membros nos últimos 30 dias (página; não verificado no Reddit)

Uso correto destes números: dimensionam a comunidade (pequena; média de 3,8 comentários/post implica que 20 threads renderiam ~76 comentários em média, abaixo do teto de 200 — estimativa aritmética, não contagem). **Não** substituem denominador codificado.

## Viés e limites (mesmo se a rota abrir)

- **Cultura de conselho grátis / anti-venda do Reddit**: quem posta tende a buscar resposta gratuita e a resistir a pitch; compra forte (livro/guia/curso/preço) tende a ser subdeclarada. Ausência de compra forte no Reddit ≠ ausência de compra no mercado.
- **Autosseleção**: 4.813 membros, engajamento médio baixo (3,8 comentários/post); quem comenta não representa compradores de South FL 10–11.
- **Geografia mista**: subreddit é Florida inteira (zonas 8–11); sem flair/cidade/zona no texto, thread FL-geral não pode ser promovida a South 10–11.
- **Indexação**: busca web retornou 0 threads — o índice, não necessariamente o subreddit, está vazio para estas consultas. Não inferir que as threads não existem.
- **r/floridagarden ≠ r/floridagardening**: resultados do primeiro foram excluídos para não trocar a fonte pedida.

## Esquema de codificação pronto para quando houver acesso

Por thread: URL, data, upvotes, nº comentários, título verbatim curto.
Por comentário (um a um): autor (para independência), geografia [South 10–11 verificado por flair/cidade/zona no texto | FL-geral | desconhecido], problema [conselho do norte/genérico não serve | o que cresce aqui/quando | planta morrendo | outro], compra [forte: comprou/pergunta qual comprar/preço | fraca: conselho grátis/elogio | nenhuma], verbatim curto.
Parada: 20 threads relevantes ou 200 comentários codificados.

## O que falta para fechar

Rota de acesso ao conteúdo do subreddit que não dependa do fetch bloqueado: por exemplo, browser ao vivo (fora do alcance deste subagente) abrindo r/floridagardening e suas buscas internas pelos termos acima, ou links de threads fornecidos. Com threads em mãos, aplicar o esquema acima até a regra de parada.

## Conclusão para a decisão South primeiro

- Problema (conselho genérico não serve / o que cresce quando / plantas morrendo): **sem contagem nova** desta fonte; mantém-se o status anterior (>=3 independentes, conforme contexto recebido), nem reforçado nem enfraquecido aqui.
- Compra forte South 10–11: **0 observadas em 0 codificadas** — denominador vazio, centro de compra segue não validado por Reddit.
- Nenhum post, gasto, preço ou promessa foi feito.
