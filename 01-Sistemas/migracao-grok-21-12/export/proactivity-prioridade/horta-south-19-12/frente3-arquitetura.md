# Frente 3 — Arquitetura do produto, entrega, primeira vitória e retenção
## Horta em casa Tier S — South Florida 10–11 primeiro (19/12/2026)

**Checkpoint Walter preservado:** nada aqui decide post, gasto, preço ou promessa. Nome “Mapa 3 Portões” é nome de trabalho interno. Âncoras de terceiros já estão em `frente2-concorrentes.md` e `frente3-mecanismo.md`; este arquivo não escolhe linha de preço.

**Estado da evidência (não reabrir sem dado novo):**
- Problema passa ≥3 independentes: conselho norte/genérico não serve; calendário invertido; quando plantar; transplant/iniciante; planta morre/custa; solo areia/calcário pH/nematoide.
- Compra forte atual de guia South **não** passa: IG/FB 0/168, Homegrown South verificado 0/3, YouTube South 0/17, Facebook 0/76, Reddit South estrito link de guia 0/18.
- Dinheiro forte observado: semente adaptada, insumo e serviço local — não guia genérico.
- Calendário é commodity: UF/IFAS grátis + PDF pago barato de terceiros. Não vender tabela.

Fontes internas: `sintese-4-frentes-essencial.md`, `frente1-comprador.md`, `frente2-concorrentes.md`, `frente3-mecanismo.md`, `frente4-objecoes-teste.md`, `framework-farnam-hormozi-infoproduto.md`.

---

## 1. Veredito em uma frase

Se houver produto, ele não é um curso nem um calendário: é um **sistema de decisão curto** que, a partir de cidade/zona + mês + espaço + chão, devolve **comprar / não comprar / comprar depois** — e só depois ganha sequência do ano, lembrete e triagem. Construir qualquer camada antes de sinal forte de compra South é acumular sem uso nomeado.

**Lead domino (Farnam):** acertar *quando + como começar + onde plantar* na primeira compra. Se esse domino não cai, layout, vídeo e comunidade só organizam o erro mais rápido.

---

## 2. Farnam essencial — só o que muda a arquitetura

| Princípio | Decisão de arquitetura que ele força |
|---|---|
| Classe de referência antes da história | Testar classe **sistema de decisão/ferramenta**, não PDF nem curso genérico. PDF tem prior baixo contra UF/IFAS grátis; método nomeado/ferramenta personalizada é a classe onde informação cobra forte (ver framework). |
| Mapa ≠ território | Keyword/like = interesse. Território = cidade/zona + problema + reação a preço/link, depois pagamento e uso repetido. Arquitetura nasce em camadas reversíveis, não completa. |
| Círculo de competência | Dentro: copy, sistema, decisão reduzida. Borda: horta South sem prova própria. Fora: prometer colheita. Logo: fonte nomeada por regra, limite honesto na tela, rota para Extension/teste de solo quando sai do mapa. |
| Inversão / pré-mortem | Fracassa se: “isso é o IFAS”, South raso após pagar, micro-região errada, suporte vira consultoria, Central dominar a resposta. Cada falha vira requisito: amostra local, exclusão explícita, teto de suporte, denominador South separado. |
| Hard-to-vary | Tirar um portão quebra a explicação do problema com fonte. Adicionar layout/companion/fertilizante fino ao núcleo não explica dor nova — é camada posterior, não essência. |
| Easy mode / posição | Preferir a decisão que cria menos problema futuro: regras simples + web mobile + imprimível, sem app nativo, sem conta complexa, sem produção mensal de vídeo antes de uso medido. |
| Reversibilidade + margem | Reversível e consequente = testar rápido com métrica. Irreversível (curso gravado, planner interativo, comunidade) só depois de pagamento/retenção. Threshold de construção acima do threshold de problema, porque errar para construir custa semanas. |
| Valor da informação / regra de parada | Mais pesquisa pública saturou. Só comportamento atual muda a decisão: teste reversível aprovado (frente 4). Sem ele, não construir camadas 2+. |
| No list maior que yes list | Não entra: fruta/food forest, ornamental, lawn, compostagem completa, enciclopédia Florida. Dilui South comida e repete a objeção “raso em tudo”. |

---

## 3. Equação de valor Hormozi aplicada ao Mapa 3 Portões

Valor = (Resultado dos sonhos × Probabilidade percebida) ÷ (Tempo até o resultado × Esforço/sacrifício)

| Termo | Como o Mapa mexe | Estado hoje | O que derruba / [FALTA] |
|---|---|---|---|
| **Resultado dos sonhos** | Não é “aprender horta”. É comprar certo esta semana, não matar planta/dinheiro, plantar na estação invertida certa para 10–11. | Problema com fonte; desejo de compra desse resultado **não medido** em South. | Centro de venda [FALTA]. Não transformar resultado plausível em promessa. |
| **Probabilidade percebida** | Especificidade South 10–11 + mês + chão dela; fonte UF/IFAS nomeada por regra; amostra local antes de pedir dinheiro; limites escritos (para quem não é). | **Termo mais fraco.** Sem rosto/prova South própria, sem compradora South repetida, substituto grátis universitário. | Prova própria [FALTA]; amostra auditada por cidade/zona [FALTA]; garantia é decisão Walter, não desta frente. |
| **Tempo até o resultado** | Decisão em uma sessão curta, antes da loja/plantio — não curso longo antes de agir. Colheita (45–110 dias) não é primeira prova. | Desenho passa; uso real não medido. | Testar se usuária sai com a lista em 1 sessão sem ajuda. Se precisar de suporte para concluir, o tempo real é outro. |
| **Esforço / sacrifício** | Done-for-you decision: 3 escolhas, não tabela de ~90 plantas; lista comprar/não comprar/depois; checklist de loja; lembrete na janela. | Desenho passa no papel. | Cada pergunta a mais no onboarding cobra esforço. Teto: só perguntar o que muda a saída. Pergunta que não muda decisão sai. |

**Leitura:** o Mapa ganha em tempo e esforço, empata/perde em probabilidade percebida, e o resultado ainda não tem compradora medida. Por isso a arquitetura prioriza **prova e amostra** (probabilidade) sobre **mais conteúdo** (que aumenta esforço e não mexe no termo fraco). Bônus genérico vira PDF commodity e não corrige o termo que falta.

---

## 4. Arquitetura em camadas (ordem de construção = ordem de prova)

Regra: camada nova só nasce quando a anterior tem uso/pagamento medido. Nenhuma camada é promessa de venda — é ordem interna de construção se o teste aprovar.

### Camada 0 — Amostra/prova (antes de produto)
- **É:** 1 página/decisão de um mês e zona nomeados (ex.: dezembro, 10b × 11a), com fonte UF/IFAS citada e limite honesto.
- **Não é:** mockup genérico, tabela completa, depoimento.
- **Função:** substituir rosto por trabalho mostrível; testar “isso é o IFAS?” antes de construir.
- **Gate para sair daqui:** sinal forte South repetido no teste da frente 4 (≥10 fortes independentes, ≥2 peças/canais, parte reagindo a preço/link concreto aprovado por Walter).

### Camada 1 — Núcleo: Mapa 3 Portões (o produto mínimo)
Entradas (só o que muda a saída):
1. Cidade ou zona (10a/10b/11a/11b; se não sabe, pergunta de localização simples — micro-região é objeção real).
2. Mês atual (automático, confirmável).
3. Espaço: chão / canteiro elevado / vaso / ainda não tem.
4. Sol aproximado e tamanho aproximado (só se mudar a escolha das 3 culturas).
5. Chão: areia solta? calcário/pH alto conhecido? planta já morreu com raiz com galha/murcha? encharca?
6. O que ela quer comer (lista curta fechada, não campo livre infinito).

Os 3 portões:
1. **Estação** — neste mês em 10–11: PLANTAR / ESPERAR / SÓ ESPECIALISTA DE CALOR. Mata o erro norte (tomate esperando verão).
2. **Começo** — muda pronta, semente direta ou semente interna contando semanas para trás da janela. Mata o “plant after last frost” do pacote. Se a janela de semente já passou: “compre muda ou espere” — nunca fingir que ainda dá.
3. **Chão** — areia/calcário pH/nematoide/encharque → chão amendado, elevado ou vaso + o que corrigir primeiro. Mata morte com data certa.

Saída (uma tela + imprimível):
- 3 culturas para o espaço dela neste mês (não 30).
- Lista **COMPRAR / NÃO COMPRAR / COMPRAR DEPOIS** desta semana, com o porquê em 1 linha cada.
- Data de começar semente ou “compre muda”.
- Decisão chão/elevado/vaso.
- O que **não** plantar agora e quando isso muda.
- Fonte de cada janela (UF/IFAS nomeado) + limite: sol, água e variedade ainda decidem; sem promessa de colheita.

- **Não é:** calendário completo, layout desenhado, diagnóstico de planta doente, resposta pessoal ilimitada.
- **Gate:** usuárias de teste concluem sozinhas e a saída bate com a fonte primária em auditoria regra a regra.

### Camada 2 — Ano Invertido + lembretes (retenção)
- Sequência completa: o que entra/sai por estação, verão especialista (quiabo, batata-doce, southern pea, Malabar spinach, Seminole pumpkin em vez de insistir no tomate), janela de solarização/nematoide no verão.
- Lembrete por email/.ics **antes** da janela fechar (começar semente, transplantar, trocar cultura) — não newsletter genérica.
- **Gate:** uso repetido medido da Camada 1 (volta no mês seguinte / abre lembrete / refaz o mapa). Sem retorno medido, lembrete é custo sem retenção provada.

### Camada 3 — Triagem quando algo morre
- Quiz guiado: calor × água × pH × praga/nematoide → próximo passo + quando chamar Extension / fazer teste de solo.
- Limite escrito: triagem, não diagnóstico garantido. Foto só se houver processo e teto de suporte definidos antes.
- **Gate:** demanda repetida de “minha planta está morrendo, e agora?” vinda de compradoras/usuárias reais + teto de suporte por pedido definido. Sem teto, vira consultoria grátis e quebra o filtro R$ 25.300/hora.

### Camada 4 — Expansão (só com retenção e pagamento provados)
- Layout simples (4×8 / vasos) como imprimível, não planner interativo concorrendo com ferramenta madura.
- Outras zonas (Central como variação, depois) reusando os mesmos 3 portões — nunca misturar calendário South × Central na mesma saída.
- Comunidade/conta/coach local licenciado: classe onde dinheiro forte aparece, mas exige prova, operação e suporte que hoje são [FALTA]. Não construir império antes do território.

**Fora da arquitetura nesta fase:** app nativo, conta complexa, vídeo mensal recorrente, planner interativo tipo GrowVeg, curso longo. Todos irreversíveis em tempo ou dependentes de rosto/prova que não temos.

---

## 5. Entrega

| Formato | Papel | Por quê |
|---|---|---|
| **Web mobile, iPhone-first** (1 coluna, botões de polegar, sem rolagem lateral) | Frente do núcleo | Responde às perguntas e devolve a lista na hora; backend/regras fora da tela; tela mostra decisão, não maquinaria. |
| **Imprimível 1 página** (geladeira/loja) | Junto com o núcleo | Leva à loja e evita a compra errada no ponto onde o dinheiro sai. Barato de entregar. |
| **Email/.ics de janela** | Camada 2 | Retenção: chegar antes da janela fechar. Nunca frente de aquisição. |
| PDF calendário | Só amostra grátis | Commodity contra UF/IFAS; como produto pago, comparação direta mata. |
| Vídeo curto por mês | Depois de sinal | Confiança/cena, mas produção recorrente e rosto/avatar [FALTA]. Não antes de uso medido. |

**Regras de entrega:**
- Cada regra técnica rastreável à fonte primária (UF/IFAS VH021/ENH1191 e equivalentes nomeados); síntese nossa rotulada como síntese.
- Data de revisão visível no material (calendário envelhece; “revisado para a estação X” é sinal de cuidado e de limite).
- Mesmo nome em perfil, página, recibo e email de suporte; suporte identificável é o rosto da marca sem rosto.
- Botão cinza explica o que falta; nada finge sucesso (ex.: “copiado” só se copiou) — padrão de design já decidido por Walter.
- Versão das regras guardada: se uma janela mudar, saber qual saída cada usuária recebeu.

---

## 6. Primeira vitória (desenho, não promessa)

**Definição:** em uma sessão curta ela sai com decisão sem desperdício — não com colheita, que leva 45–110 dias e não pode ser primeira prova.

Fluxo:
1. Cidade/zona + mês → portão Estação responde plantar/esperar/especialista de calor.
2. Espaço + o que quer comer → 3 culturas, não a tabela inteira.
3. Portão Começo → muda, semente direta ou data de semente contando para trás.
4. Portão Chão → chão/elevado/vaso e primeira correção.
5. Saída única: comprar / não comprar / comprar depois + imprimível de loja.

**Critérios medíveis da primeira vitória (antes de qualquer escala):**
- Conclui sem ajuda e sem suporte na maioria dos testes de uso [meta a fixar com Walter antes do teste, não inventar aqui].
- Sabe dizer, com as palavras dela, o que não vai comprar e por quê.
- A data de semente/transplant da saída confere com a fonte primária em auditoria.
- Não sai achando que colheita foi prometida (pergunta de compreensão no fim do teste de uso).

**Falha da primeira vitória = falha do núcleo**, mesmo com venda: se ela precisa de consultoria para concluir, ou erra transplant/semente depois do mapa, o mecanismo não entregou tempo/esforço da equação.

---

## 7. Retenção — por que ela voltaria

Horta South tem retenção natural **se** o produto acompanhar o ano invertido; sem isso, é compra única de dezembro.

| Loop | Gatilho de retorno | Valor na volta | Risco |
|---|---|---|---|
| Janela seguinte | Lembrete antes de fechar a janela de semente/transplant | Não perder o mês certo | Lembrete genérico vira spam e queima confiança |
| Troca de cultura | Cultura sai, próxima entra (sucessão) | Lista nova comprar/não comprar | Exige Camada 2 construída e auditada |
| Verão invertido | Calor chega: especialista de calor + solarização | Não insistir no tomate e matar tudo | É o momento de maior frustração — e de maior prova se acertar |
| Algo morre | Triagem guiada | Próximo passo sem adivinhar | Suporte/diagnóstico sem teto vira consultoria |
| Nova estação/ano | Refazer o mapa com chão e espaço atualizados | Decisão nova, não repetir PDF | Se a saída for igual todo mês, não há por que voltar |

**Métricas de retenção a medir (denominador sempre junto):** concluiu o mapa / voltou no mês seguinte / abriu e agiu no lembrete / refez mapa em nova estação / pediu triagem / reembolso e motivo. Keyword, like e view não são retenção.

**Regra:** nenhuma assinatura/continuidade antes de retorno medido. Planners de terceiros cobram recorrência com produto maduro; copiar o formato sem uso provado é inverter a ordem. Continuidade leve (“esta semana em 10–11”) só se o loop acima aparecer nos números.

---

## 8. Upsell — mais rápido/fácil, não resolver a vida toda

Ordem por proximidade do erro que ela acabou de evitar (preferência Walter: resultado mais rápido/fácil):

1. **Bump — Kit Loja:** imprimível comprar/não comprar + layout simples 4×8/vasos + espaçamento. Entrega barata, esforço cai na loja.
2. **Upsell 1 — Ano Invertido + lembretes:** sequência do ano e aviso antes da janela. É o “não perder a próxima janela” — maior alavanca de retenção e de valor por pedido.
3. **Upsell 2 — Triagem quando algo morre:** próximo passo guiado + rota Extension/teste de solo, com limite honesto.
4. **Downsell:** só o mapa do mês atual, se a frente um dia for o ano. Não decidir formato de frente aqui.
5. **Depois, só com prova:** comunidade/resposta pessoal/coach local; outras zonas/culturas reusando os portões.

Não empilhar bônus genérico para “aumentar valor percebido”: bônus que não reduz risco/esforço real vira PDF commodity e enfraquece probabilidade percebida. Cada upsell precisa de gate próprio (demanda repetida + custo de suporte medido) antes de existir.

---

## 9. Prova — o que falta, por camada

| Prova | Estado | Como fecha |
|---|---|---|
| Compradora South repetida (cidade/zona + problema + preço/link) | **[FALTA]** — 0 forte nos denominadores codificados | Teste reversível da frente 4, com regra de parada prévia |
| Amostra local auditada (mês × zona, fonte por regra) | **[FALTA]** | Construir Camada 0 e auditar contra UF/IFAS antes de mostrar |
| Precisão micro-região (10a × 10b × 11a × 11b, costa × interior) | **[FALTA]** — objeção real, regra não auditada | Tabela de regras com fonte por célula; onde a fonte não separa, dizer que não separa |
| Regras do Portão Chão (areia/pH/nematoide → decisão) | Fato de fundo com fonte; **regra de decisão nossa não validada** | Revisão contra fonte primária/Extension; limite escrito; nunca diagnóstico garantido |
| Variedade que aguenta calor/umidade por cultura | Sinal em semente adaptada (frente 1); lista nossa **[FALTA]** | Só recomendar variedade com fonte nomeada; sem fonte, recomendar critério, não nome |
| Primeira vitória em uso real (conclui sozinha, entende o não comprar) | **[FALTA]** | Teste de uso com critério pré-fixado |
| Retenção (volta mês seguinte / age no lembrete) | **[FALTA]** | Medir Camada 1 antes de construir Camada 2 |
| Suporte por pedido / tempo de triagem | **[FALTA]** | Teto definido antes de vender triagem; medir desde o primeiro pedido |
| Reembolso e motivo; conversão palavra→pagamento; CAC real | **[FALTA]** | Só território mede; sem base rate South, não inventar probabilidade |
| Prova própria (horta South, rosto, depoimento nosso) | **[FALTA]** — e nada fabricado | Amostra + fonte + limite substituem rosto até existir prova real; rosto sintético nunca apresentado como jardineira local real |
| Ads longevity de concorrentes (Ad Library ao vivo) | **[FALTA]** | Rota browser por anunciante, com start date/ID no dia |

---

## 10. Opções ranqueadas (evidência × reversibilidade)

**A — Camada 0 amostra → teste → Camada 1 Mapa 3 Portões web mobile + imprimível (recomendada)**
Menor construção que testa a classe certa (decisão, não tabela). Mata rápido se o sinal forte não vier.

**B — Ano Invertido com lembretes como frente**
Mais valor percebido, mas constrói 12 meses antes de provar que ela paga/usa o mês 1. Menos reversível. Só se A mostrar uso/compra.

**C — Calendário PDF pago**
Mais fácil, pior posição: comparação direta com UF/IFAS grátis e PDF barato de terceiros. Rejeitar como produto; usar só como amostra.

**D — Planner/layout interativo ou curso longo**
Concorre com produto maduro e exige rosto/prova/produção que são [FALTA]. Irreversível em tempo. Rejeitar nesta fase.

---

## 11. Critérios de morte / estreitamento (pré-registrar)

Matar ou voltar a [FALTA] se, em teste aprovado por Walter:
1. Sinal forte South não repetir (regra da frente 4: vivo ≥10 fortes independentes em ≥2 peças/canais; não vivo 0 fortes com ≥30 substantivos South).
2. Quem vê a amostra diz “isso é o IFAS” / pede só o link grátis em proporção dominante.
3. Primeira vitória não acontece: não conclui sozinha, ou erra semente/transplant depois do mapa.
4. Retenção não aparece: não volta no mês seguinte nem age no lembrete — então não há Camada 2 nem continuidade.
5. Suporte/triagem consome tempo acima do teto pré-definido — mecanismo virou consultoria.
6. Central dominar a resposta de novo — recorte South sozinho não se sustenta; decisão Walter: ampliar recorte ou matar.
7. Custo de aquisição real acima do teto da linha que Walter escolher, sem upsell medido compensando (contas de cenário em `frente3-mecanismo.md` §8; nenhuma linha escolhida aqui).

**Regra de parada:** arquitetura está desenhada o suficiente para o próximo passo. Mais módulo, mais pesquisa pública ou mais desenho não mudam a decisão. O que muda é comportamento no teste reversível — e preço, promessa, garantia, post e gasto continuam checkpoints de Walter.
