# Conteúdo do dia — edição de teste 2026-12-07 (rodada 05:08 -03)

## O que faltou verificar (sem inventar números)
- **Views e média do perfil: NÃO verificáveis.** O `instagram-cli` (conta @wtf.walt) devolve só curtidas/comentários por post de terceiros — sem campo Views (confirmado em `posts` de @riva.makes e em `post` de @eloura_studio30 e @cwknix). Logo, o critério ">2x a média de Views do perfil" ficou **não verificado** para todos os candidatos: `views=null`, `profileAvgViews=null`, `ratio=null` no espaço.
- **Drive: NÃO conectado.** `drive status` = not_connected. Link de conexão: https://agent.meta.ai/connectors/connect/google_drive — nada foi salvo na pasta "Conteúdo do dia" no Drive; `driveSaved=false` registrado no espaço.
- **Data:** verificável pela busca (UTC) + CLI. Janela de 72h a partir de 2026-12-07 05:08 -03 = corte 2026-12-04 08:08 UTC. Candidatos escolhidos estão dentro; horas aproximadas a partir do UTC da busca.

## 5 candidatos registrados (edição 1 do espaço, status ajuste)
1. **@eloura_studio30** — https://www.instagram.com/reel/DgnEyDCB3om/ — 2026-12-06, 8.954 curtidas, 91 comentários (CLI), 60s verificados. Propagação: tomate/pimenta/alho em potes reciclados, tubos de papelão e caixa de ovos. **MELHOR ESCOLHIDO** (duração verificável + método direto de horta).
2. @cwknix — https://www.instagram.com/reel/DgiprOwy8KS/ — 2026-12-04, 6.751 curtidas, 162 comentários (CLI), 112s. Tomateiro pendurado de cabeça para baixo em garrafa.
3. @ferafixes — https://www.instagram.com/reel/DgnsAV2gpV9/ — 2026-12-06, ~2,1K curtidas (busca). Canteiro de blocos de concreto.
4. @gardeningtipsujjal — https://www.instagram.com/reel/Dgm-I1DBzh2/ — 2026-12-06, ~1,2K curtidas (busca). Treliça de bambu em caixas.
5. @diypopi — https://www.instagram.com/reel/DgmZQbluNLP/ — 2026-12-06, 180 curtidas (busca). Hortaliças em cestos de roupa reaproveitados.

## Esqueleto do melhor (@eloura_studio30)
- Duração: 60s (CLI: 60000 ms).
- Gancho: montagem instrutiva, entra direto no fazer; sem conflito de abertura descrito.
- Cortes: 4 métodos em sequência rápida (pote de margarina/tomate → tubos de papelão/pimenta → caixa de ovos/alho → repetição tomate), cada um fecha com a planta adulta frutificando.
- Final: fecha no método repetido, sem CTA descrito na busca.

## Versão Walter (salva no espaço)
Roteiros PT e EN + legendas Instagram/Facebook/TikTok/Shorts salvos via `savecontent` na edição 1, com CTA "PLAN + cidade" e fecho-pergunta. Texto completo está no espaço Conteúdo do dia (getedition id=1).

## Pendente para aprovar
Walter: aprovar/rejeitar a edição no espaço. Para o critério 2x Views e o salvamento no Drive funcionarem na rotina das 8h, é preciso (a) conectar o Google Drive e (b) uma fonte que exponha Views por Reel de terceiros — hoje o CLI não expõe.
