---
name: web-app-seguro-vercel
description: Web App seguro no Vercel para entrega de guia/produto no celular com upsells visíveis e bloqueados (LTV) — auth, entitlement server-side, webhook de pagamento verificado, secrets em env, rate limit, headers, deploy e checklist de auditoria. Dono Josue, pedágios Beto/Walter.
---
# Web App Seguro — Vercel (entrega + upsell bloqueado = LTV)

Origem: decisão de Walter 12/12/2026 — Vercel conectado, entrega como **Web App** (não Static Site): guia no celular, upsells visíveis e bloqueados dentro do produto melhoram LTV porque ela vê o próximo nível toda vez que usa. Skill de execução técnica; promessa/preço/gasto continuam pedágios de Walter.

## É / NÃO É / NÃO SONHAR / NÃO TIRAR
É: arquitetura e auditoria de entrega paga segura — quem comprou acessa, quem não comprou vê bloqueado, ninguém destrava sem pagar. NÃO É: copy/promessa, escolha de preço, provedor de pagamento decidido, nem garantia de "inviolável" — segurança é camadas + teste, não selo. NÃO SONHAR provedor, stack fechada, número de conversão ou claim de segurança sem fonte/teste; faltou, `[FALTA]`. NÃO TIRAR camada de segurança porque atrapalhou velocidade/conversão; remover só com registro e ok de Walter.

## Crença principal
Bloqueio que mora no navegador não é bloqueio, é enfeite: qualquer pessoa abre o DevTools e destrava. O cadeado de verdade mora no servidor — o conteúdo pago **não é enviado** pra quem não tem entitlement. Upsell visível vende (LTV); conteúdo vazado no cliente mata a venda e a confiança.

## Arquitetura mínima (ordem de construir)
1. **Auth** — login por magic link/e-mail ou OAuth (provedor `[FALTA escolher: Auth.js/Clerk/Supabase Auth]`). Sessão em cookie `HttpOnly + Secure + SameSite=Lax`, expiração curta com refresh, logout invalida no servidor. Nunca guardar token em `localStorage`.
2. **Entitlement server-side** — tabela `entitlements(user_id, product_id, status, source, granted_at, revoked_at)`. Toda rota/página paga confere no servidor antes de renderizar ou responder API. Front só mostra cadeado; quem decide é o servidor. ID de produto/preço sempre validado contra catálogo no servidor, nunca aceito do cliente.
3. **Conteúdo protegido** — texto/vídeo/arquivo pago servido por rota autenticada ou URL assinada de curta duração. Nada de PDF/link público "escondido", nada de conteúdo pago embutido no bundle JS.
4. **Pagamento → webhook** — checkout no provedor `[FALTA: Stripe/Hubla/outro]`, cartão nunca toca nosso servidor. Webhook é a única fonte de verdade do acesso (não a página de "obrigado", que qualquer um abre).
5. **Upsell bloqueado visível** — card do próximo nível sempre visível na home do app (cadeado + benefício + preço aprovado), desbloqueio pelo mesmo fluxo webhook→entitlement. Upsell acelera/facilita, nunca "sem isso não funciona" (regra Gustavo/Walter, evita reembolso).
6. **Deploy Vercel** — preview por branch, produção só de `main`, domínio próprio com HTTPS, rollback de 1 clique conhecido antes de precisar.

## Webhook de pagamento (onde a maioria vaza)
- Verificar **assinatura** do provedor sobre o **corpo bruto** (raw body, antes de parsear JSON) com o secret do webhook; assinatura inválida = 400 e log, sem conceder nada.
- **Idempotência:** gravar `event_id` processado; evento repetido não concede duas vezes nem quebra.
- **Replay/ordem:** aceitar só eventos recentes na janela do provedor; tratar evento fora de ordem (refund antes de grant) pelo estado final no provedor, não pela ordem de chegada.
- Conceder em `payment_succeeded/checkout_completed`; **revogar** em refund, chargeback e cancelamento de assinatura — acesso segue o dinheiro, sempre.
- Responder 200 rápido e processar pesado depois; falha nossa não pode fazer o provedor desistir de avisar.
- Testar com eventos de teste do provedor: compra, refund, chargeback, assinatura inválida, evento duplicado. Sem esse teste, não está pronto.

## Secrets e ambiente
- Secret só em **Environment Variables do Vercel** (Production/Preview separados), nunca no repo, nunca em chat, nunca em log. `.env*` no `.gitignore` desde o primeiro commit.
- Prefixo público (`NEXT_PUBLIC_*`) só pra valor que pode ir pro navegador (URL pública, chave publicável). Chave secreta, webhook secret e URL de banco **jamais** com prefixo público.
- Rotação: vazou ou saiu alguém do time = rotacionar secret e redeployar. Preview deployment não usa secret de produção nem banco de produção.

## Defesas de aplicação
- **Rate limit** em login, magic link, webhook e APIs (por IP + por usuário): força bruta e spam de e-mail morrem aqui. `[FALTA ferramenta: Vercel Firewall/Upstash/outro]`
- **Headers:** HSTS, `Content-Security-Policy` restritiva, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `frame-ancestors` (anti-clickjacking). Testar no deploy, não só no código.
- **CSRF:** mutação só com método não-GET + token/checagem de origem; cookie `SameSite` não dispensa.
- **Validação de entrada** no servidor em toda rota (tipo, tamanho, formato); query sempre parametrizada/ORM (sem concatenar SQL); saída escapada (sem `dangerouslySetInnerHTML` com dado do usuário).
- **Autorização por objeto:** usuário A não acessa dado/entitlement de B trocando ID na URL — conferir dono em cada leitura/escrita, não só "está logado".
- **Dependências:** lockfile commitado, `npm audit`/Dependabot ligado, atualizar sem deixar CVE crítico aberto; nada de pacote abandonado no caminho de auth/pagamento.
- **Logs sem PII/secret:** logar evento e ID, nunca cartão, token, senha ou e-mail completo em log de erro.
- **Proteção de preview:** deployment preview com proteção do Vercel ligada — link de preview não é página pública indexável.

## Dados e privacidade
- Coletar o mínimo: e-mail, entitlement, progresso. Consentimento e política de privacidade antes de vender; mercado EUA = regra de privacidade aplicável `[FALTA confirmar com fonte]`, não inventar conformidade.
- Exportar/apagar dados do usuário a pedido; backup do banco testado (restaurar uma vez, não só "backup ligado").
- Analytics/tracking sem dado sensível em URL (nada de e-mail/token em query string).

## Deploy Vercel (rotina)
1. Branch → preview → testar fluxo completo no preview (login, compra teste, desbloqueio, refund revoga).
2. Merge `main` → produção → conferir URL retornada e status do deployment antes de dizer "no ar".
3. Env vars conferidas por ambiente; domínio/HTTPS ok; headers testados na URL real.
4. Erro em produção: logs do Vercel primeiro, rollback pro deployment anterior, corrigir em branch — nunca hotfix direto sem preview.
5. Compra de domínio/upgrade/plano: só com cotação mostrada e aprovação explícita de Walter (pedágio gasto).

## Integração com o sistema
Josue dono (página/app/checkout/tracking/velocidade); Beto valida pedágios promessa/preço/gasto; Derick copy da tela de bloqueio (benefício, não ameaça); Meca/Luus leem LTV: % que vê upsell → % que clica → % que desbloqueia entra na matemática de gargalo (funil-inevitavel-vsl). Entrega no celular 1 tela por receita (promessa do guia) é requisito de produto, não enfeite. Ontologia oferta-vsl-funil antes de construir; índice por tópico aponta esta skill no gatilho entrega/web app.

## Auditoria (antes de vender — tudo sim ou não vende)
- [ ] Conteúdo pago ausente do bundle e de URL pública? (testar deslogado e com conta sem compra)
- [ ] Entitlement conferido no servidor em toda rota paga, inclusive API direta?
- [ ] Webhook: assinatura no raw body, idempotente, refund/chargeback revoga — testado com eventos reais de teste?
- [ ] Secrets só em env do Vercel, nenhum no repo/bundle/log; preview sem secret de produção?
- [ ] Cookie HttpOnly/Secure/SameSite; rate limit em login/webhook; headers presentes na URL de produção?
- [ ] Trocar ID na URL não acessa dado de outro usuário?
- [ ] Upsell visível bloqueado, preço aprovado por Walter, desbloqueio pelo mesmo webhook?
- [ ] Rollback conhecido, backup restaurado uma vez, logs sem PII?
- [ ] `[FALTA]` fechados ou marcados: provedor pagamento, provedor auth, rate limit, privacidade?
