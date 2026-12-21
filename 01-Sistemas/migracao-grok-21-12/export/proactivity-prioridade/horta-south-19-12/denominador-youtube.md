# Denominador YouTube — South Florida 10–11 horta em casa (19/12/2026)

## Veredito em uma linha
Agora existe denominador YouTube codificado: **193 comentários extraídos, 180 de audiência, 13 de criador, 159 autores de audiência únicos, em 10 vídeos**. Compra paga de guia/livro/curso/ebook: **0/180 audiência e 0/17 South verificado**. Intenção de guia/coaching: **1/180, geografia desconhecida**. O YouTube reforça problema South (quando plantar, iniciante/transplant, solo) com ≥3 autores South em cada um; **não valida centro de compra**. Nada postado, sem gasto, sem preço/promessa nossos.

## Regra de parada e seleção
- Parada combinada: até 10 vídeos relevantes ou 200 comentários de audiência. **Bateu 10 vídeos primeiro, com 180 de audiência** (<200).
- Buscas web (3): `South Florida gardening zone 10b December what to plant tomato pepper beginner`, `Miami Broward Palm Beach vegetable garden zone 10a 11 planting December`, `Naples Fort Myers Florida garden zone 10 tomato pepper winter planting`. Resultado: **0 vídeos YouTube** nas páginas retornadas; vieram páginas SEO de calendário e 1 Instagram. Por isso a descoberta de vídeos foi por `yt-dlp ytsearch` (8 consultas: South Florida December, Miami beginner zone 11, zone 10b tomato/pepper, Broward/Palm Beach, Naples/Fort Myers, South garden tour December, beginner transplant, Homegrown Florida calendar).
- Ordem de codificação pré-definida por relevância: South explícito/iniciante primeiro; depois Florida dezembro/tomate com CTA de guia/loja. Não troquei vídeo depois de ver comentário.
- `yt-dlp` não estava no PATH. Instalei em venv temporário `/tmp/yt/venv` (versão 2026.12.12) só para esta coleta.

## Vídeos codificados (views/data como retornados em 19/12/2026)
`cc meta` = total de comentários nos metadados antes da extração (inclui replies). `extraídos` = comentários efetivamente codificados.

| # | Vídeo | Canal | Data | Views | cc meta | extraídos | audiência | criador | Geo audiência S/F/O/U | CTA na descrição |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| 1 | [A Beginner's Guide to Starting a Florida Vegetable Garden](https://www.youtube.com/watch?v=Yu9oQvJuGeA) | South Florida PBS | 2026-02-20 | 22.205 | 25 | 25 | 23 | 2 | 5/7/1/10 | pergunta “hardest plant”, guia UF |
| 2 | [What to Plant in South Florida in November \| Zone 10A & 10B](https://www.youtube.com/watch?v=piese-GLpYc) | FruitfulFloridaGarden | 2026-11-02 | 252 | 0 | 0 | 0 | 0 | 0/0/0/0 | guides mensais, comentário |
| 3 | [South Florida Fall Vegetable Garden: Starting ALL My Seeds](https://www.youtube.com/watch?v=MwfsOMiA0so) | Nature Refuge | 2026-09-13 | 2.463 | 6 | 6 | 3 | 3 | 1/0/0/2 | comprar starts na feira (Southwest Ranches) |
| 4 | [Winter Veggie Garden Tour \|\| South Florida \|\| Pt 2](https://www.youtube.com/watch?v=P4WHJzma670) | Our Tropical Soil | 2019-01-25 | 2.978 | 36 | 17 | 17 | 0 | 4/0/1/12 | loja de sementes |
| 5 | [South Florida 10B suburban Garden December 2021](https://www.youtube.com/watch?v=f10Cz9an_J0) | Fernandez Farm | 2021-12-12 | 67 | 9 | 9 | 5 | 4 | 0/0/0/5 | nenhum |
| 6 | [Growing Your Own Food in Urban South Florida](https://www.youtube.com/watch?v=eLm-D_3-_TA) | South Florida PBS | 2022-12-02 | 2.083 | 3 | 3 | 3 | 0 | 0/0/0/3 | classes UFI Oakland Park |
| 7 | [36 Awesome Veggies You Should Plant in December](https://www.youtube.com/watch?v=Wz6a1rjygUE) | Homegrown Florida | 2025-11-29 | 18.321 | 82 | 37 | 37 | 0 | 1/4/5/27 | **guia pago + planner eBook grátis** + Amazon |
| 8 | [How To Plant Tomatoes in Florida Fall Heat](https://www.youtube.com/watch?v=QVSX0QIuzWk) | Homegrown Florida | 2026-09-16 | 15.486 | 92 | 41 | 41 | 0 | 3/5/1/32 | **guia/ebooks pagos + planner grátis** + Amazon |
| 9 | [What to Plant in December in Florida \| Vegetable Garden Guide](https://www.youtube.com/watch?v=sj-8SXY3LDo) | Wild Floridian | 2026-11-21 | 22.787 | 46 | 24 | 24 | 0 | 1/6/0/17 | membership + planner |
| 10 | [What to Plant in December in Florida \| Don't Miss Your Planting Window!](https://www.youtube.com/watch?v=pgGIFgEm38I) | Jerra's Garden | 2026-12-01 | 12.892 | 31 | 31 | 27 | 4 | 2/6/4/15 | checklist grátis + loja sementes/plantas + sale + seed club |
|  | **Total** |  |  |  | **330** | **193** | **180** | **13** | **17/28/12/123** |  |

## Codebook (aplicado comentário a comentário)
- **Audiência × criador:** `author_is_uploader` do yt-dlp. Criador fora do denominador de audiência.
- **Geografia (só audiência, estrita):** S = South 10–11 verificado no texto do comentário ou em outro comentário do mesmo autor no conjunto (South Florida, SW Florida, Fort Myers, Fort Lauderdale 11a, South FL 10b, mudando para South FL 10A). F = Florida geral/outra região (Central, North, Panhandle, Orlando, Clearwater, Pasco, Seminole County 10a, south-central, “Florida zone 10a” sem cidade = ambíguo, fica F). O = fora da Florida/zona não-South explícita. U = desconhecida. **Username sozinho não verifica** (ex.: @HomewithNadineFlorida, @VirginiaFruitGrower = U).
- **Compra forte separada:** guia (guia/livro/curso/ebook/planner/membership/coaching) × produto (semente/planta/start/fertilizante/ferramenta/loja). Dentro de cada um: pago (comprou/pediu/esperando envio) × intenção/link (pede link, onde acha, quer comprar, pergunta se tem ebook).
- **Fraco:** elogio/agradecimento lexical, pergunta com `?`, palavra-chave de CTA. Preço contado à parte.
- **Problema:** autores independentes por categoria; um autor pode entrar em mais de uma categoria, mas conta 1 vez por categoria.

## Contagens principais
### Geografia da audiência
- South 10–11 verificado: **17/180 comentários (9,4%), 11 autores**. Concentração: 1 autora (@SouthFloridaSunshineTropicals) responde por **7/17** comentários South.
- Florida geral/outra região: **28/180, 20 autores**. Fora/não-South: **12/180, 10 autores**. Desconhecida: **123/180 (68,3%), 118 autores**.
- Nenhum comentarista verificado de Miami, Broward, Palm Beach ou Naples neste conjunto. South verificado veio de: South Florida genérico, SW Florida, Fort Myers, Fort Lauderdale 11a e uma mudança Rhode Island → South FL 10A.
- Vídeos South-explícitos (#1–6) geraram só **51/180** comentários de audiência; Florida-geral dezembro/tomate (#7–10) geraram **129/180 (71,7%)**. É aí que a geografia vaza.

### Compra: guia × produto
| Tipo | Pago (comentários/autores) | Intenção/link (comentários/autores) | South pago | South intenção |
|---|---:|---:|---:|---:|
| **Guia/livro/curso/ebook/planner/membership/coaching** | **0/180 (0)** | **1/180 (1)** | **0/17** | **0/17** |
| Produto (semente/planta/start/insumo/ferramenta/loja) | 16/180 (14 autores) | 6/180 (6 autores) | 2 comentários, 1 autora | 2/2 autores |

- A única intenção de guia: “do you have any 1:1 coaching or ebook for beignners to learn?” — @avishtengry, Homegrown tomate (QVSX0QIuzWk), geografia desconhecida. Não é South, não é pagamento, não tem preço.
- Mesmo com CTA de guia pago em 2 vídeos Homegrown (78 comentários de audiência extraídos) e planner/membership no Wild Floridian (24), **nenhum comentarista disse que comprou o guia**. Isso é ausência em comentário, não prova de zero venda fora do comentário.
- Produto pago concentra em Jerra's Garden (loja + sale + seed club na descrição): pedidos de onion starts, strawberries, potatoes esperando envio. Geografia desses: maioria desconhecida; Central Florida 1 autora, Houston 1, South 1 autora.
- Preço mencionado pela audiência: **0/180**. Palavra-chave tipo PLAN/GUIDE: **0/180**.

### Fraco (interesse, não compra)
- Elogio/agradecimento lexical: **80/180**. Pergunta com `?`: **41/180**. Elogio ou pergunta: **107/180**. South: elogio 8/17, pergunta 5/17.
- Leitura: comentário de YouTube aqui é majoritariamente elogio/pergunta de cultivo. Sem CTA de palavra-chave, não infla como no IG/FB; mas também não mostra compra de guia.

## Problema — repetição por autores independentes
| Problema | Autores total | Autores South | Passa ≥3 South neste conjunto? |
|---|---:|---:|---|
| Quando plantar / tarde demais / estação invertida | 9 | 3 | **Sim** |
| Iniciante / novo na Florida / transplant de outro clima | 7 | 3 | **Sim** |
| Solo areia/calcário/pH/nematoide/drenagem | 7 | 4 | **Sim** |
| Calor/chuva/podridão/praga/bolt matando planta | 17 | 4 | **Sim** |
| Tomate/pimenta não produz, variedade errada, planta mirrada | 9 | 1 | Não (South fino) |
| Conselho genérico/big-box não serve aqui | 2 | 1 | **Não neste conjunto** |

Detalhe honesto: o centro já validado antes (“conselho do norte/genérico não serve”) aparece no YouTube em só 2 autores — @gdub999tub. (Clearwater, Central) e @SouthFloridaSunshineTropicals (South). O YouTube sozinho não fecha ≥3 nessa frase exata; ele fecha em quando/iniciante/solo/calor.

### Verbatim curto (problema/compra, com fonte)
- “Is it too late to start tomato seeds? I am in South Florida, 10b. I couldn't start earlier.” — @ayellowpencil, Homegrown tomate, https://www.youtube.com/watch?v=QVSX0QIuzWk
- “I live in South Florida and I want to start with tomatoes in a planter. Am I too late to buy the seeds?” — @Cs-nb4og, idem. (produto-intenção South, não guia)
- “Yes, for South Florida even April is too late for many crops.” — @SouthFloridaSunshineTropicals, South Florida PBS, https://www.youtube.com/watch?v=Yu9oQvJuGeA
- “Yes - the Lowes offerings don't work for Florida! It's as though they have a one-size-fits-all approach.” — @gdub999tub., Clearwater, idem.
- “I'm new to Fort Myers coming from New York and Pennsylvania where I loved growing in the spring summer” — @2075vj, Homegrown dezembro, https://www.youtube.com/watch?v=Wz6a1rjygUE
- “moving to South FL in the next several months … I'm going from Zone 7A -10A, and know this is going to be a learning journey” — @TheHandmadeHomesteadandGarden, Nature Refuge, https://www.youtube.com/watch?v=MwfsOMiA0so
- “Fellow South Florida gardener here... Where did you find the tomato seeds or plants (the hybrid ones UM developed)? I would love to get some” — @erinkastenschmidt8441, Our Tropical Soil, https://www.youtube.com/watch?v=P4WHJzma670 (produto-intenção South; queixa: Brandywine/Green Zebra rendem mal)
- “are you sowing seeds directly in our native south Florida soil? Or are you adding amendments first?” — @barbaraperry2796, idem.
- “SW Florida here. You absolutely have to combat calcium carbonate that pushes pH up.” — @joeyl.rowland4153, Homegrown tomate.
- “im in 11a in Fort Lauderdale very close to the beach” — @Fabelleified, Wild Floridian dezembro, https://www.youtube.com/watch?v=sj-8SXY3LDo (pergunta a zona da criadora; sem problema/compra)
- “Same, I ordered mine Nov. 12 does anyone know when they are shipping out” — @SouthFloridaSunshineTropicals, Jerra's Garden, https://www.youtube.com/watch?v=pgGIFgEm38I (produto pago South: onion starts, não guia)
- “do you have any 1:1 coaching or ebook for beignners to learn?” — @avishtengry, Homegrown tomate. (única intenção de guia; geografia desconhecida)

## Viés (por que não ler como mercado inteiro)
1. **Algoritmo de busca:** ytsearch devolve Florida-geral grande (Homegrown, Wild Floridian, Jerra/Orlando) acima de South pequeno. Vídeo South-explícito tem 67–22 mil views e poucos comentários; o denominador é dominado por audiência Florida-geral/desconhecida.
2. **CTA do criador fabrica o tipo de comentário:** Jerra com loja/sale → comentário de pedido de produto. Homegrown com guia pago + planner grátis → mesmo assim 0 compra de guia dita. South PBS com pergunta “hardest plant” → problema. Fernandez sem CTA → só elogio.
3. **Ordenação/extração:** 6 vídeos extraíram todos os comentários (ordenação irrelevante). Em 4 vídeos (Our Tropical Soil, Homegrown ×2, Wild Floridian) só o nível superior (top) foi acessível: **137 replies ficaram fora** (36−17, 82−37, 92−41, 46−24). Reply de criador/comprador pode estar aí; o denominador é “extraído”, não “todos os comentários do YouTube”.
4. **Autosseleção e elogio:** quem comenta é fã/assinante; 80/180 elogio. Comprador silencioso não aparece. Ausência de compra dita ≠ ausência de venda.
5. **Idade misturada:** 2019, 2021, 2022 (South pequeno) com 2025–2026 (Florida-geral). Preço/formato de hoje não se lê dos antigos.
6. **Concentração:** 7/17 comentários South são da mesma autora prolífica em thread. Contar comentário sem autor infla South; por isso autor independente é a unidade do problema.

## Rotas inacessíveis — exato
- Busca web comum: 0 vídeos YouTube retornados nas 3 consultas acima (SEO de calendário dominou).
- `yt-dlp ytsearch`: timeouts de leitura com retry nas primeiras consultas; depois retornou listas utilizáveis.
- Comentários com replies (`--write-comments` padrão, sort newest e sort top, e cliente `mweb`): **HTTP 403 Forbidden na API de comentários** em Yu9oQvJuGeA (1ª tentativa; depois top funcionou), P4WHJzma670, Wz6a1rjygUE, QVSX0QIuzWk, sj-8SXY3LDo — a falha acontece ao baixar reply threads. Rota que funcionou nesses 4: `max_comments=200,all,0,0;comment_sort=top` (só comentários-pai). Replies = inacessíveis nesta coleta, 137 no total pelos metadados.
- `browser.open` na página do vídeo Wz6a1rjygUE: **HTTP 429**, sem retry (regra da rota). Comentário por página fetchada: não obtido.
- piese-GLpYc (South 10A/10B, o mais exato geograficamente): **0 comentários** — denominador zero, não é falha de acesso.
- Transcrição: não coletada; não era necessária para denominador de comentário e descrição já dava CTA/geografia do criador. [FALTA se quiser fala do criador palavra por palavra]

## O que muda / não muda
- **Muda:** prior “YouTube comentários 0/3 recuperáveis” está morto. Denominador real: 180 audiência, 17 South, guia pago 0, guia intenção 1 desconhecida, produto pago existe mas é planta/start, não guia.
- **Não muda:** centro de compra South continua [FALTA]. Somando IG/FB forte 0/168 + YouTube guia pago 0/180 (0/17 South), a evidência pública de comentário não sustenta promessa/preço de guia novo.
- **Problema:** quando plantar (3 autores South), iniciante/transplant (3), solo (4), calor/praga (4) repetem no YouTube. Peça-pergunta sobre dezembro tomate/pimenta South continua defensável; peça-venda, não.
- Informação que mudaria a decisão agora não é mais elogio: é comportamento (resposta substantiva zona/cidade/problema × palavra vazia em teste aprovado por Walter), ou replies/compradores do guia Homegrown por rota que abra reply, ou review de compra South recente com texto. Sem isso, mais busca pública repete o mesmo.
