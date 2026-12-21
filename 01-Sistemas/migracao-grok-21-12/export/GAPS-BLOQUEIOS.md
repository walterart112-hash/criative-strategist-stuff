# Gaps e bloqueios — explícitos, sem maquiagem

## Bloqueio de segurança (Agente 1, 21/12)
A primeira listagem via terminal do workspace/repo falhou numa checagem de risco de execução. Regra aplicada: não executar/clonar/extrair/instalar/buildar/testar/importar o conteúdo sinalizado, não rodar git dentro dele, não copiar/mover seus arquivos; só leitura simples de texto.
Consequência direta:
- [FALTA] Checksums SHA-256 de repo/skills/proactivity — não calculados.
- [FALTA] Cópia integral dos arquivos para dentro de export/ — não feita; export referencia caminhos + manifesto com tamanhos.
- [FALTA] Verificação git ao vivo (head master/main, divergência atual) pelo Agente 1 — números vêm do relato da tarefa (master 7d546b8, main 0464969) e de `../backup/status-antes.txt` (ahead12/behind18, foto anterior).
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
