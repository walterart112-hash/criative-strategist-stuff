# Data Plan

## Context provenance
- Pedido verbatim: verificar repetidos/sobressalentes, excluir os que já têm artefato que faz literalmente a mesma coisa, e criar artefato junto com os que não estão dentro dos que englobam.
- Verificação em ~/workspace/ts-spaces (16/12/2026): 19 artefatos. Sistema Limpeza engloba 10 primos (Conteúdo do dia, Mesmo corpo, Aprovar padrão, Comentários nível, Suporte FAQ, Produto ordem do desejo, Bônus, Upsell bloqueado, Acesso vitalício, Atualização segurança) — os 10 individuais já foram excluídos do disco durante a verificação (restaram 9 pastas). Englobadores que ficam: Agenda Kaizen, Sistema Limpeza, Funil/Ads/Nomes, Marca/Mundo/Rotinas. Órfãos fora de qualquer englobador: e-nao-e-indice-por-topico, framework-agentes-e-skills, ofertas-direct-response-na-historia, sistema-walter-github — 4 primos de base, juntados nesta Base Walter.

## Tested sources
### Artefatos órfãos (index.html estáticos)
**Used by**: conteúdo das 4 áreas (client/src/data.json)
**Test command**: node /tmp/extract.js — extrai var CONCEPTS/TOPICS/AGENTS/FLOW/SIM/EVAL, PHASES/PIPE/AGENTS/GROUPS/STEPS/GLOSS, CASES/MAP/PATTERNS, FOLDERS/FLOW/AGENTS/SKILLS/ONTO/FAMS/TL
**Sample output**: CONCEPTS 6, TOPICS 24, AGENTS 13, CASES 27, MAP 60, PATTERNS 9, SKILLS 28, TL 11 — JSON de 104KB em /tmp/base-data.json
**Processing**: copiar integral pro client, renderizar em listas iOS com busca/filtro e copiar direto; nenhuma invenção, números e fontes como estavam (ofertas: pesquisa 6/12/2026, não verificada ao vivo — rótulo mantido; GitHub: retrato 12/12/2026 commit caaabb7).

## Long-term data behavior
- **Refresh policy**: sem rotina. A pedido do Walter, nenhuma data de calendário aparece na tela (verificação, retrato, dossiê e linha do tempo sem data); anos históricos dos casos de Ofertas seguem como contexto. Anotações do Walter persistem no banco.
- **Growth**: anotações por área (adicionar/excluir).
- **Ordering**: ordem original dos artefatos-fonte.
- **Time semantics**: datas dos retratos como texto da fonte.

## Rejected approaches
- **Tried**: excluir artefatos de dentro do builder
  **Why rejected**: sem ferramenta de exclusão aqui; os 10 repetidos já saíram do disco. O Mapa mostra o resultado pra conferência.

## Design — referência por decisão (RocketMove)
Método lido do PDF que o Walter liberou (rocketmovesaas.com/blog/front-end-original) e guardado na skill `design-ios-vidro-botoes`: cada tela facilita uma decisão em 1 frase (backend, não despejar na tela); referência entra pela decisão que resolve, adaptando sem copiar identidade. Aplicado aqui só nos buracos reais: filtros com contagem de ativos + limpar tudo + vazio nomeado (Airbnb), anotações com carregando/erro recuperável/offline e texto preservado no retry (Framer), Desfazer com barrinha do tempo real, vidro só no que flutua (barra de baixo e aviso; blur saiu de botão inline/chip). Já estava: uma cor de selecionado (MUJI), ação frequente fixa na barra (Linear), hierarquia de título longo (Pentagram), reduzir movimento (Apple), botões vivos.

## Filtro oficial — R$ 25.300/hora
- Walter: R$ 25.300/hora é o filtro oficial do sistema e o único filtro de valor da hora; a perspectiva anterior de valor/hora foi descartada e não aparece em nenhuma decisão.
- Onde mora: Mapa (seção completa com 5 perguntas Sim/Não, conta horas × R$ 25.300 ÷ líquido por venda, copiar direto), Framework (1ª pergunta do handoff) e GitHub (1ª linha do Contrato + piloto automático). Busca no client/server/data.json: nenhum valor antigo de hora restou.

## Correção — produtos históricos fora
- Walter: produtos históricos não deveriam existir; produto de hoje vem do nosso Banco (ad rodando hoje → produto dele). Aba Ofertas na História removida da Base (componente + dados `ofertas` fora do client); Mapa registra a regra. Enum `ofertas` segue só no servidor pra não apagar anotação antiga gravada.

## Trava uso imediato
- Walter: pode pegar informação, mas a prioridade máxima é o uso consistente de informação o mais rápido possível — usar todo framework de criação de conteúdo que já tem pra gerar tudo o mais rápido possível e melhorar enquanto já está no ar.
- Onde mora: Mapa (seção Trava uso imediato, logo depois do filtro R$ 25.300/hora, com copiar direto), Framework (2ª pergunta do handoff), GitHub (linha no Contrato + piloto automático, depois do filtro) e anotações de todas as áreas.
- Servidor: `addNote` exige `usoImediato` (mín. 3 caracteres, erro em texto PT); sem uso nomeado, rejeita e não grava. Coluna `notes.uso_imediato` (migração 0003); anotações antigas sem uso seguem visíveis, marcadas despriorizadas até ganhar uso — nada apagado.
- Não muda: filtro R$ 25.300/hora, sem datas na tela, produto de hoje vem do Banco, paradas promessa/preço/gasto e aprovação antes de postar.
