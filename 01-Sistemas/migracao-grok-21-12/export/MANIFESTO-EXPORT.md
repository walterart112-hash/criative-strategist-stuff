# Manifesto do export — contagens e tamanhos
Fonte das contagens/tamanhos agregados: `../INVENTARIO-E-LIMITES.md` (21/12) + leitura direta de diretórios pelo Agente 1 em 21/12 noite. Tamanhos por arquivo (bytes) estão em `../MANIFESTO-ARQUIVOS.md`. Checksums: [FALTA] — ver GAPS-BLOQUEIOS.md.

| Bloco | Onde | Contagem | Tamanho | Estado p/ Grok |
|---|---|---:|---:|---|
| Repo local | `workspace/obsidian-walter/` | 1.089 arquivos | ~14 MB | Parcial no GitHub; master ≠ main default; divergente |
| Skills custom | `workspace/custom-skills/` | 55 pastas/SKILL.md | ~11 MB | Fora do repo principal; listar/anexar à parte |
| Proactivity recente | `workspace/proactivity/` | dezenas de pastas 15–21/12 | ~19 MB | Fora do GitHub; prioridade 21/12 abaixo |
| Agentes/janelas | `workspace/agentes/` | 13 janelas + 12 docs raiz | — | Espelho parcial em repo `01-Sistemas/janelas/` (13) |
| Goals | `workspace/goals/` | 17 goals | — | GOAL.md + crons/files/hidden por goal |
| Artefatos vivos | `workspace/ts-spaces/` | 8 espaços, 7 com app.db | — | DB não exportado (não acessar app.db direto) |
| Placeholders artefato | `workspace/space_data/` | 22 pastas | vazias na leitura | Não é fonte de dados |
| Crons ativos | cron.list 21/12 | 37 (12 usuário incl. heartbeat + 25 sistema) | — | Não migram; ver CRONS.md |
| Pacote migração | `workspace/migracao-grok-21-12/` | 5 docs + backup/ + export/ | manifesto 34.768 B | Backup bundle existe; não verificado por Agente 1 |

## Repo — estrutura lida (21/12)
`00-Inbox/` (1), `01-Sistemas/` (núcleo; incl. `MIGRACAO-GROK.md`, `AGENTS.md` raiz apontando p/ ele — criados 21/12 20:48 BRT por outro agente, estado pode mudar), `02-Ofertas/` (6), `03-Conteudo/` (+conteudo-do-dia/), `04-Copy/` (SKILLS-INDICE + notas-brutas/ + skills/), `05-Pesquisa/` (15+ subpastas), `06-Bastidor/ 07-Prompts/ 08-Receitas/ 99-Arquivo/` vazias na leitura, `README.md`.
Foto anterior (`../backup/status-antes.txt`, ahead12/behind18) obsoleta: em 21/12 à noite o `master` remoto foi atualizado e verificado, local sincronizado. Auditoria dos 3 arquivos do merge em `../AUDITORIA-CONFLITOS-MERGE.md`.

## Skills — 55 (nomes exatos, leitura 21/12)
ad-psychology-4-sales, almanaque-naval, audience_grounded_creative_audit, avatar-visual-estrategia, betina-rudolf-audiencia-avatar, briefing-estrategico-copy, chefe-cozinha-contexto-consciencia, cofre-de-insights, connected_artifact_system_build, copywriting-canalizar-desejo, design-ios-vidro-botoes, editor-ninja, engenharia-reversa-crencas, escala-1mm-dia-infoprodutos, escala-infoproduto-1-expert, estrutura-ancoragem-persona, farnam-street-parceiro-decisao, fechamento-invertido, funil-inevitavel-vsl, ganchos-visuais-criativos, iceberg-advertorial, keyword-ads-scaling, lancamento-pago-hubla, leads-100m, leis-anuncio-aida-matriz-hooks, low_ticket_audience_research, marcas-copy, marcas-fundamentos, marcas-hero-brand, marcas-irresistiveis, marcas-pos-venda, marcas-prova, marcas-universo, marcos-paulo-balbi-house, marcos-paulo-conc-revenue, micro-crencas-dtc, micro-crencas-memoria-escala, model_winning_reels_and_write_dtc_copy, modo-compra, oferta-100m, poder_pergunta_nivel6, primeiros-principios-constituicao, screen-pack-edicoes, simple_sequential_decisions, sinestesia-universo, skills-60-ofertas, social-growth-vince, source_to_skill_coverage, tomada-decisao-gancho, upsell-quiz-franklim, vaca-roxa, velocity-spike, vsl-alta-conversao, web-app-seguro-vercel, webinar-vsl-consciencia.
Prioridade Grok: primeiros-principios-constituicao (v2 aprovada 21/12), chefe-cozinha, farnam, leis-aida, micro-crencas-dtc, poder_pergunta_nivel6, oferta-100m, betina, ganchos-visuais, audience_grounded_creative_audit, simple_sequential_decisions.
Aviso: skills contêm scripts (ex. editor-ninja/scripts/*.py), PDF (Naval 1.342.092 B), imagens de referência — tratar como código/ativos, não só texto.

## Proactivity prioritária (ler primeiro no Grok)
- `atencao-confianca-venda-21-12/` — SISTEMA (8.447 B), MAPA-FATIA-CONSCIENCIA-SOUTH (4.736 B), DOUG-CRIATIVOS-ESTRUTURA (6.742 B)
- `fase1-sharlen-21-12/PECA-FASE1-PRONTA.md` (5.019 B) + imagem webp 1.131.566 B
- `mapa3-post-segunda-21-12/PACK-POST-B-SEGUNDA-21-12.md` (6.064 B) + mapa3-fx-b-instagram.jpg 154.994 B
- `preflight-mapa3-21-12/PREFLIGHT-21-12.md`, `noite-21-12/NOITE-21H.md`, `sharlen-rosto-21-12/SHARLEN-A-FICHA.md`, `pov-farnam-21-12/POV-FARNAM-TESTE.md`, `perfil-ig-segunda-21-12/PERFIL-IG-PRONTO.md`, `auditoria-segunda-21-12/`
- Base South 19/12: `horta-south-19-12/` (denominadores FB/Reddit/YT/Homegrown, verbatim, peça Mapa 3), `mapa3-pack-post-19-12/`, `mapa3-beta-kit-19-12/`, `mapa3-entrega-desproporcional/`, `mapa3-teste-fx-19-12/`
- Decisões: `decisoes-simples-20-12/`, `contas-segunda-20-12/`, `distribuicao-south-20-12/`, `semana-natal-20-12/`, `primeiros-principios-20-12/`
- `hidden_files/` em proactivity: bookkeeping de agentes — não é conteúdo p/ Grok.

## Docs de sistema fora do repo
`~/AGENTS.md, SOUL.md, IDENTITY.md, USER.md, MEMORY.md` (memória curada; detalhe em `~/memory/topics/copy-research-detail.md`), `workspace/HANDOFF.md`. Memória viva completa NÃO migra por prompt — exportar resumo/decisões (este pacote) e manter Neto como fonte até teste comparativo.

## CORREÇÃO 21/12 ~20:55 BRT (gatekeeper)
Texto anterior sobre divergência ahead12/behind18 e checksums/cópia bloqueados está OBSOLETO. Estado atual lido em `obsidian-walter/AGENTS.md` + `01-Sistemas/MIGRACAO-GROK.md` (13.741 B): 55 skills em texto integral sincronizadas em `04-Copy/skills/`, pacote em `01-Sistemas/migracao-grok-21-12/`, push em master com verificação remota relatados por outro agente; divergência local antiga resolvida no master atual; branch padrão continua `main` antiga 0464969 (Walter muda em Settings→Branches ou aceita master como porta). Checksums/cópia de texto feitos read-only nesta correção (ver CHECKSUMS-*.txt e PROACTIVITY-PRIORIDADE-MANIFESTO.md); nenhum código de arquivo executado.
