# Artefatos / Banco — o que é exportável e o que falta
Leitura só de diretórios (21/12). app.db NÃO acessado direto, por regra da tarefa.

## Espaços vivos (workspace/ts-spaces/, 8)
agenda-kaizen, banco-outliers, base-walter, funil-ads-e-nomes, marca-mundo-e-rotinas, painel-de-ofertas, sistema-limpeza — cada um com app.db (modificado 20–21/12), client/, server/, drizzle/, DATA-PLAN.md, space.json.
decisao-nicho-limpeza-x-horta — estático (index.html, sem app.db na leitura).
Englobadores nomeados: Super Agenda Kaizen, Sistema Limpeza, Ads/Produto/Funil, Marca/Mundo/Rotinas, Base Walter, Banco Outliers, Painel Ofertas, Decisão Nicho.

## Banco Outliers
- Tópicos: 29 horta (Tier S, principal), 28 maquiagem 50+, 10 limpeza (Teste B), 31 Synthetic, 32 Dona Amellia.
- Regra: ≥2x média/92h, radar 90+, fonte única anti-duplicação; HOT 2 / SUPER HOT 3–5 / ULTRA HOT 6+.
- Arquivos exportáveis já fora do DB (exemplos lidos na raiz): `banco-outliers-dispensa-items.json` (56.630 B, 19/12), pastas banco90-92, banco107, banco-outliers-93-95, banco-outliers-run87-89. São fotos parciais, não o estado vivo.
- [FALTA] Export de registros vivos do Banco (e dos outros 6 app.db) via ação/export do próprio artefato — sem isso Grok recebe estrutura (DATA-PLAN/schema em drizzle/) sem dados. Agente 2/3: listar ações de cada artefato (artifact list_actions) e exportar JSON/CSV somente leitura; não abrir app.db na mão.

## Goals (17) como mapa de processo
13-window-agent-system-autopilot, 7-point-universe…, agenda-kaizen-de-processos, avatar-3-visual…, banco-outliers…, cleaning-guide…, cnpj-appyon (histórico, Appyon descartado), conte-do-do-dia…, editor-ninja…, florida-home-garden-brief-and-copies (Mapa3), funil-ads-e-nomes…, icloud-notes…, instagram-unfollow…, low-ticket…, poder-da-pergunta…, screen-pack…, shared-icloud… Cada goal: GOAL.md + crons/ + files/ + hidden_files/.

## CORREÇÃO 21/12 — ações de leitura mapeadas, registros ainda [FALTA]
Extraído do texto de `server/src/actions.ts`/`schema.ts` (nada executado, app.db nunca aberto). Detalhe em `export/artefatos/acoes-e-schema.json` + `space.json`/`DATA-PLAN.md` copiados por artefato (16 arquivos).
| artefato | ações | leitura | tabelas |
|---|---:|---|---:|
| agenda-kaizen | 40 | getState | 10 (processes, steps, items, checks, outlier_runs, voice_notes, ideas, routine_proposals, outlier_videos, plan_checks) |
| banco-outliers | 34 | getBank, getFeed | 7 (topics, videos, ads, runs, deliveries, references, decisions) |
| base-walter | 3 | listNotes | 1 (notes) |
| funil-ads-e-nomes | 56 | getState | 14 |
| marca-mundo-e-rotinas | 24 | getState | 11 |
| painel-de-ofertas | 7 | listOffers | 1 (offers) |
| sistema-limpeza | 17 | getState | 24 |
| decisao-nicho-limpeza-x-horta | estático | — | 0 |
Bloqueio exato: o namespace artifact exposto a este subagente só traz `artifact.restore` — sem list_actions/invoke_action, não consigo chamar getBank/getState/listNotes/listOffers. Registros vivos e contagens por tabela seguem [FALTA]; agente pai/main deve invocar essas 8 ações de leitura e salvar JSON em export/artefatos/. Foto parcial fora do DB: `banco-outliers-dispensa-items.json` = lista com 51 itens (19/12, não é estado vivo).
