# Migração Neto → Grok (2026-12-21)
Walter decidiu testar migrar organização/copy para Grok. Este pacote não apaga nada, não muda agenda, não posta.
## Ordem
1. Cole `PROMPT-MESTRE-GROK.md` como instrução inicial.
2. Anexe/submeta arquivos do `MANIFESTO-ARQUIVOS.md` (prioridade 1 primeiro).
3. Rode `TESTE-COMPARATIVO.md` antes de confiar: mesma tarefa, eval cego.
4. Só depois decidir o que fica no Neto (conectores, crons, artefatos vivos) e o que vai pro Grok.
## Verdade operacional
- GitHub: divergência antiga resolvida em 21/12 à noite; `master` remoto é a porta de trabalho (verificar head ao vivo antes de afirmar). Branch padrão ainda `main` antiga — Walter troca em Settings → Branches → Default branch → `master`. Artefatos vivos/crons/conectores continuam fora do repo.
- Artefatos/Banco têm dados vivos fora de arquivos; exportar antes de migrar decisão.
- Conectores sociais, cards de aprovação e crons não migram por prompt.
