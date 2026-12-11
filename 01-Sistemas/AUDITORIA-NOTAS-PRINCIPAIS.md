# Auditoria — Notas Principais vs Repositório

Data: 2026-12-11. Escopo: notas principais lidas integralmente (dough 4 + 6 copywriting + Poder da Pergunta PDF) contra `04-Copy/skills/` e `01-Sistemas/`. Ruído fora; só engenharia.

## Conclusão
Sistema executável está no repo. O que ficou de fora não é regra central, é: (1) títulos literais Marcas, (2) texto bruto das notas, (3) detalhe amostrado do Briefing, (4) exemplos longos do Cofre. Sem isso a skill roda, mas não é arquivo fiel da nota.

## Gaps importantes pra engenharia

### 1. Marcas Irresistíveis — 19 seções sem título literal
- Copy 26–32, Prova 35, Pós-venda 36–45 e 47: função descrita, título `[FALTA título literal — confirmar na nota]`.
- 44, 45, 47: nem função confirmada, só `[FALTA seção]`.
- Risco: orquestrador audita I–VII sem saber o que 44/45/47 exigem. Fechar relendo só esses trechos no iCloud.

### 2. Texto bruto das notas principais não está no repo
- Repo tem skill derivada, não a nota integral: Guia 47 seções, Micro crenças, Iceberg, Tomada de decisão, Engenharia reversa, Briefing, Cofre, Modo Compra, Skills 61, Doug.
- Walter definiu GitHub como fonte sem resumo. Hoje a fonte ainda é iCloud; repo é interpretação executável.
- Fechar: pasta `04-Copy/notas-brutas/` com transcrição integral por nota, skill linkando pra ela.

### 3. Briefing Estratégico — gatilhos amostrados
- Skill tem 10 campos e gatilhos resumidos em 1 linha. Nota tinha gatilhos item a item (prova social, razão lógica, especificidade, reafirmar crenças, encarar ceticismo, autoridade, humildade) com exemplo por item.
- Risco: Derick preenche campo 9 genérico. Fechar transcrevendo lista completa de gatilhos.

### 4. Cofre de Insights — exemplos resumidos
- Diagrama e regra presentes; longa sequência de exemplos curtos da nota virou lista parcial ("entre eles").
- Risco menor: exemplos são calibragem de olhar, não regra. Importante só se time novo for usar sem Walter.

### 5. Poder da Pergunta — depende de PDF fora do repo
- Skill manda ler `workspace/user/files/O_Poder_da_Pergunta...pdf`, que não está no GitHub. Quem clona repo não executa fiel.
- Fechar: subir PDF ou transcrição integral em `04-Copy/notas-brutas/`.

### 6. Doug Demarco — nota dough sem arquivo próprio
- Banimento, números e estrutura estão só em memória/resumo, sem skill nem nota bruta no repo. É bastidor/prova de sistema, não regra. Entrar como nota bruta, não skill.

## Não é gap (ruído / vazio na origem)
- Modo Compra: exemplos práticos vazios nos itens 1,3,4,5,7 — vazio na nota original, preservado corretamente. Não inventar.
- Skills: descrição diz "63", nota tem 61 (21+20+20) — corrigir descrição, conteúdo íntegro.
- [FALTA] de execução (preço, prova, público) nas skills: é contrato, não perda de nota.
- Editor Ninja no repo: terceiro, não é nota de Walter.

## Ordem de fechamento
1. Reler Marcas 26–32, 35–47 títulos + 44/45/47 conteúdo.
2. Transcrever notas brutas principais pra `04-Copy/notas-brutas/`.
3. Gatilhos completos do Briefing.
4. PDF Poder da Pergunta no repo.

## Fechamentos 2026-12-11 (noite)
- Gap 5 fechado: `poder-da-pergunta-nivel6.pdf` em `04-Copy/notas-brutas/`. Junto entraram os 3 PDFs originais de Walter: Ferrari, ganchos virais, mini-advertoriais/formatos nativos.
- Descrição Skills corrigida: 63 → 61 (repo e skill local), conforme a nota (21+20+20).
- Pendente honesto: Lote 01 afirma Micro crenças (12), Iceberg (10 etapas) e Construção de crenças (7 etapas) "transcritas na conversa", mas o texto integral NÃO está no repo — só o resumo em LOTE-01.md. Skill micro-crencas-dtc segue com 6. Fechar transcrevendo as 12 da nota iCloud, sem reconstruir de memória.
