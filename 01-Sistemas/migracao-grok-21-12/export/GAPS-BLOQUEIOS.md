# Gaps e bloqueios — explícitos, sem maquiagem

## Bloqueio de segurança (Agente 1, 21/12)
A primeira listagem via terminal do workspace/repo falhou numa checagem de risco de execução. Regra aplicada: não executar/clonar/extrair/instalar/buildar/testar/importar o conteúdo sinalizado, não rodar git dentro dele, não copiar/mover seus arquivos; só leitura simples de texto.
Consequência direta:
- [FALTA] Checksums SHA-256 de repo/skills/proactivity — não calculados.
- [FALTA] Cópia integral dos arquivos para dentro de export/ — não feita; export referencia caminhos + manifesto com tamanhos.
- Verificação git ao vivo feita pelo Agente 2 em 21/12 à noite: `master` remoto com a migração, `main` em `0464969`, local sincronizado. A foto ahead12/behind18 é anterior e obsoleta.
- `../backup/repo-antes-migracao.bundle` existe (21/12 20:48 BRT) mas Agente 1 não o abriu/verificou.
Pergunta simples p/ Walter (via agente pai): "Um aviso de segurança barrou processar/copiar esses arquivos porque processar pode rodar código. Posso seguir mesmo assim para gerar checksums e a cópia integral?" Sem esse sim, manter só leitura.

## Gaps de migração (mesmo sem o bloqueio)
1. GitHub no Grok abre default `main` antiga — trocar default p/ master ou apontar Grok p/ master; reconciliar divergência antes.
2. Skills (55, ~11 MB), proactivity (~19 MB), memória viva, goals: fora do repo — anexar/subir à parte ou aceitar Neto como executor.
3. Artefatos: 7 app.db sem export de registros — dados vivos não migram por prompt/GitHub.
4. Crons (12 do Walter) e conectores sociais/cards de aprovação: recriar/reconectar no destino ou manter Neto.
5. iCloud não está integral no repo (brutos fora); clone mobile incompleto.
6. Estado muda durante a noite de 21/12: posts 21:00/21:15/21:30, triagem 22:20, edições de outros agentes no repo (MIGRACAO-GROK.md etc.) — refazer foto antes de declarar migração completa.
7. Pendências de decisão listadas em DECISOES-CONTAS.md não são resolvidas por migração.

## Para Agente 2/3
- Não afirmar push/migração completa sem mostrar branch/link/contagem que Walter abre.
- Exportar corpos exatos dos crons (cron.view) e registros dos artefatos via ações, somente leitura.
- Resolver default branch + divergência com backup antes; nada postar/gastar/promessa nova.

## CORREÇÃO 21/12 ~20:55 BRT (gatekeeper)
Texto anterior sobre divergência ahead12/behind18 e checksums/cópia bloqueados está OBSOLETO. Estado atual lido em `obsidian-walter/AGENTS.md` + `01-Sistemas/MIGRACAO-GROK.md` (13.741 B): 55 skills em texto integral sincronizadas em `04-Copy/skills/`, pacote em `01-Sistemas/migracao-grok-21-12/`, push em master com verificação remota relatados por outro agente; divergência local antiga resolvida no master atual; branch padrão continua `main` antiga 0464969 (Walter muda em Settings→Branches ou aceita master como porta). Checksums/cópia de texto feitos read-only nesta correção (ver CHECKSUMS-*.txt e PROACTIVITY-PRIORIDADE-MANIFESTO.md); nenhum código de arquivo executado.
