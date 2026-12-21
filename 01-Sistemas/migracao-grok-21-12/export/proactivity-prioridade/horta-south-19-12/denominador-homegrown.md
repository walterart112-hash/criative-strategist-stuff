# Homegrown Florida — denominador codificado South 10-11

Data da coleta: 2026-12-19. Sem post, comentário, gasto, preço ou promessa.

## Veredito em uma linha

Codificados **200/200 comentários de audiência de topo** (teto pré-definido) do reel de setembro da Homegrown Florida: **compra forte 2/200 (1,0%)**, **keyword/ebook fraco 166/200 (83,0%)**, outro 32/200 (16,0%). **South 10-11 verificado por cidade declarada: só 3/200 (1,5%)** — Naples, Bonita Springs, Punta Gorda — com **compra forte 0/3** e keyword fraco 2/3. Isto **não valida centro de compra South 10-11**; valida interesse por ebook genérico Florida + pergunta de calendário/região. O problema repetido neste denominador é **quando/o que plantar aqui (timing/calendário/região)**, não transplante, iguana ou overwhelm de iniciante.

## Fonte codificada (denominador)

- Post: Homegrown Florida, reel Facebook, 2026-09-01, “September is when Florida gardening gets REALLY good again… Comment EBOOK and I'll send a link directly to your inbox to grab my eBook”.
- URL: https://www.facebook.com/reel/1082638624107711/
- Perfil retornado pelo conector: https://facebook.com/PetrinaHomegrownFlorida
- Contagens visíveis divergem por fonte: busca indexada **510 comentários** (1,3K likes, 170K followers); conector Facebook `post read` **248 comentários**. O denominador codificado é o que o conector devolveu comentário a comentário: comentários de topo, 10 páginas × 20, ordem retornada (mais recentes primeiro). Diferença 510 × 248 não foi provada; hipótese compatível: índice inclui respostas aninhadas (resposta automática da criadora a quase todo keyword), conector devolve topo + `reply_count`. Não tratar 510 como denominador de audiência.
- Comentários codificados: os **200 primeiros retornados**, datas de **2026-09-01 a 2026-10-05**. Ficaram fora pelo teto os 48 restantes retornáveis (os mais antigos, rajada inicial de 2026-09-01 de manhã).
- Audiência × criadora: **200 de topo codificados como audiência; 0 comentários da criadora no retorno**. Respostas da criadora são aninhadas e não foram devolvidas (só `reply_count`, presente na maioria). `author_name`/`author_id` **não vieram em nenhuma página**: contagem é de comentários, teto superior de pessoas; autores independentes não podem ser deduplicados. Onde digo “independente” abaixo = comentários distintos, não pessoas provadas.

## Regra de parada e rotas tentadas

Regra pré-definida aplicada: codificar até 200 comentários de audiência ou todos os posts acessíveis com CTA ebook/guia, o que viesse primeiro. O post de setembro sozinho passou do teto (248 retornáveis), então parou nele; os demais posts abaixo foram localizados e lidos só em metadado, **não codificados**.

Rotas:
1. `social.search` Facebook, autora “Homegrown Florida”, queries ebook/guia/South: retornou resultados mantidos (7) sem lista utilizável de comentários; não serviu de denominador.
2. Busca web pública: achou os reels abaixo com resumos indexados e contagens.
3. Conector Facebook (`facebook-cli post read` + `post comments read`, páginas de 20 com cursor): funcionou; foi a rota do denominador.

Posts com CTA ebook/guia localizados, fora do denominador pelo teto:
- 2026-06-01, junho/heat-tolerant, “Comment EBOOK”: https://www.facebook.com/reel/1533676231433711/ — indexado 200 comentários; conector 108.
- 2025-04-13, lançamento do guia, “Order your ebook copy”: https://www.facebook.com/reel/1180039603579445/ — indexado 69; conector 31. Resumo indexado menciona compradores elogiando e pedindo versão física, mas **não codificado aqui**; não usar como contagem.
- 2026-04-21 e 2026-03-18, ebook de frutas, keyword ORCHARD: https://www.facebook.com/reel/1668806897731504/ (indexado 82) e https://www.facebook.com/reel/2118716168969065/ (indexado 200). Não lidos em comentários.
- Instagram 2026-08-01, agosto por região, 540 comentários indexados: https://www.instagram.com/reel/DbfyfvTBJO2/ — fora do escopo Facebook desta coleta.

## Tabela codificada — compra × interesse (n=200)

| Código | Definição | n | % de 200 |
|---|---|---:|---:|
| Compra forte | já tem/comprou o livro, pediu preço/link de compra do guia, versão física | 2 | 1,0% |
| Fraco (keyword) | só “Ebook”/variação, com ou sem região; é a palavra do CTA | 166 | 83,0% |
| Outro | pergunta, elogio, tag, objeção, experiência, sem keyword nem compra | 32 | 16,0% |

Detalhe da compra forte (2): os dois são “já tenho o livro”, nenhum é pedido de preço/link novo neste denominador. Preço perguntado apareceu 1×, mas era preço de **alho** (insumo), não do guia — não conta como compra forte do guia.

## Tabela codificada — geografia declarada (n=200)

“South declarado” = escreveu South/Southern/SW/SoFl/S Florida, sem cidade/zona 10-11. Não é verificação 10-11.

| Geografia no comentário | n | % |
|---|---:|---:|
| Desconhecida (nenhuma região/cidade/zona) | 136 | 68,0% |
| Central Florida declarado | 33 | 16,5% |
| South Florida declarado (inclui 2 cidades verificadas abaixo) | 16 | 8,0% |
| North / Northwest / Panhandle declarado | 8 | 4,0% |
| Outra cidade/zona declarada fora de South 10-11 (Ocala ×2, Edgewater, Mascotte 9b, “zone 9b”, “zone 9”, Punta Gorda) | 7 | 3,5% |
| **Total** | **200** | **100%** |

South 10-11 **verificado** (cidade declarada em zona 10): **3/200 (1,5%)**
- Naples (10a/10b): keyword fraco.
- Bonita Springs (10a/10b): keyword fraco.
- Punta Gorda (10a): pergunta “am I in the south zone?” — sem keyword, sem compra.
- Nenhum comentário declarou “zone 10” ou “zone 11” por escrito nos 200.
- Cruzamento: South declarado 16 → compra forte **1/16** (“I have you book”, sem cidade), keyword fraco na maioria; South verificado 3 → compra forte **0/3**.
- Central declarado (33) é o dobro do South declarado (16) neste post: a audiência que se identifica é mais Central que South. A criadora é de Spring Hill/Central (resumo indexado do post de 2025-04-13), o que combina com esse viés.

Zonas das cidades conferidas em busca pública (USDA 2023): Punta Gorda 10a, Bonita Springs 10a/10b, Naples 10a/10b. Fontes: https://plantingzonemap.com/city/fl/punta-gorda/ , https://www.plantmaps.com/34135 , https://plantzonefinder.com/fl/zone/10b/

## Problemas repetidos (multi-tag; um comentário pode ter mais de um)

Denominador 200; só 34 comentários trazem qualquer conteúdo além de keyword puro (32 “outro” + 2 keyword com problema embutido), então frequência de problema é piso, não medida de desejo.

| Problema | n comentários |
|---|---:|
| Timing/calendário: quando plantar, tarde demais, o que plantar neste mês, data por região | 15 |
| Variedade/método por zona (cebola 9b, batata North, semente × muda) | 3 |
| Incerteza de micro-região (“sou South?”, “north central I guess”, datas 2 semanas atrás do grupo NE FL) | 3 |
| Praga/animal (cobra/peste, root-knot, animais, deer) | 4 |
| Calor/sombra (shade cloth, sunn hemp como sombra) | 2 |
| Transplante/perda de habilidade (“moved… I miss gardening”, “still trying to figure out FL gardening”) | 2 |
| Planta falhando/apodrecendo (“garden looks pathetic”, cauliflower rotted) | 2 |
| Sourcing/preço de insumo (alho: onde/preço) | 2 |
| Objeção ao formato promocional (“Why not just tell us in this video?”) | 1 |
| Iguana | 0 |
| Beginner overwhelm explícito | 0 |
| Dinheiro perdido explícito | 0 |
| Tag de amigo (sem conteúdo) | 4 |

Leitura: neste denominador, só timing/calendário passa de 3 com folga. Transplante = 2, falhando = 2 — abaixo do corte ≥3 aqui dentro (a validação ≥3 anterior veio de outras fontes, não desta). O CTA keyword suprime narrativa: quem tem problema escreve a palavra e sai; ausência de problema no comentário não é ausência de problema na pessoa.

## Verbatim curtos (com fonte e data do comentário)

Post de todos: https://www.facebook.com/reel/1082638624107711/ (2026-09-01). Datas abaixo são do comentário, fuso retornado pelo conector (America/Sao_Paulo).

Compra forte:
- “Already have your AWSOME book” — 2026-09-03, geografia desconhecida.
- “I'm in south Florida when to plant carrots beets and turnip? I heard you tell central FL but not south. I have you book I'll check it also” — 2026-09-01, South declarado, sem cidade. É o único forte com South, e embute a queixa central: ouviu Central, não ouviu South.

South verificado 10-11:
- “Ebook S Florida Naples” — 2026-09-02.
- “Ebook S Florida Bonita Springs” — 2026-09-01.
- “Hello I'm in Punta Gorda, FL which is north of Fort Myers and south of Sarasota. Looking at the map you posted, am I in the south zone?” — 2026-09-01.

Problema (timing/região/transplante):
- “Real question- we moved to central Florida and I miss gardening- we are from Michigan- I'm so scared of snakes——how do we keep pests out- including snakes” — 2026-09-14, Central.
- “I'm North central I guess. Ocala/9a. I think I made the mistake starting stuff last month, it was so hot and all the rain, my garden looks pathetic. I'm still trying to figure out FL gardening.” — 2026-09-04.
- “Waiting a litt longer South Florida still baking” — 2026-09-01, South declarado.
- “Central Florida, near Sarasota, is it too late to plant the Puerto Rican black beans?” — 2026-09-01.
- “When can central Florida grow tomatoes?” — 2026-09-02.
- “I know everyone has variations but just FYI I'm in Chipley & PC areas and I was in a NE FL gardening group and my dates were always 2 weeks behind them in planting … I love your info and just adjust as I need to!” — 2026-09-01, Panhandle.
- “Why not just tell us in this video?” — 2026-09-07, objeção ao CTA.

## Viés da fonte

1. **CTA keyword fabrica o fraco**: 83% keyword é desenho do funil dela (comente EBOOK → link no inbox), não medida espontânea de desejo. Comparar com posts sem keyword antes de concluir demanda.
2. **Ordem retornada, não most-liked**: conector devolveu recentes primeiro; sem likes por comentário no retorno. Os 48 fora do teto são a rajada inicial.
3. **Sem autor**: sem nome/id, não dá para provar independência nem cruzar a mesma pessoa entre posts.
4. **Audiência Central > South** (33 × 16 declarados; criadora Central): denominador fraco para South 10-11 — só 3 verificados. Serve para negar validação, não para estimar tamanho South.
5. **510 × 248**: usar só o denominador codificado (200 de 248 retornáveis de topo). Quem citar 510 está citando índice com respostas, sem código.
6. **Compra forte subcontada por desenho**: quem já comprou não precisa comentar keyword; compradores aparecem por acaso (2). O post de lançamento (2025-04-13, 31 retornáveis) é onde compra forte deve concentrar — próximo denominador barato, ainda não codificado.

## O que isto muda / próximo passo sem Walter

- Centro de compra South 10-11 continua **não validado**: agora com denominador — forte 0/3 verificado, 1/16 South declarado, 2/200 geral. Keyword 166/200 é interesse fraco, igual ao padrão 98/168 anterior.
- Problema que este denominador sustenta sozinho: **calendário por micro-região** (15 timing + 3 incerteza de região), incluindo a frase pronta de Punta Gorda (“am I in the south zone?”) e a queixa “I heard you tell central FL but not south”.
- Próxima coleta reversível, sem post/gasto: codificar os 31 comentários retornáveis do post de lançamento 2025-04-13 (compra forte) + os 48 restantes deste post, mantendo o mesmo código. Só então falar de compra com denominador dos dois lados do funil dela.
