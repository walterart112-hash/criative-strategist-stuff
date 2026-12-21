# Pack post B — segunda 21/12/2026
NÃO POSTADO em 20/12. Postar só na janela abaixo.

## Decisões de Walter (20/12, simples)
1. Variante **B** (nota 4/10 × 10/10 primeiro), segunda **21/12/2026**.
2. Canais: **Facebook + Instagram + Threads** (vários canais de aquisição; regra vivo ≥10 fortes em ≥2 canais volta a ser possível).
3. Beta: **10 vagas**.
4. Checkout: **Cakto** (não trava o post; US$19 só depois de decisão útil; confirmar recebimento moeda estrangeira CPF antes de prometer link/cobrar).
5. Garantia precisão contra a fonte: **prazo/canal decidir depois do sinal**, antes de cobrar.
6. Horário: **Neto escolhe** (abaixo).

## Horário escolhido por Neto
Segunda 21/12, noite do público South Florida, com Walter acordado pra triagem da 1ª hora:
- **21:00 America/Sao_Paulo = 19:00 EST** — Facebook
- **21:15 BRT = 19:15 EST** — Instagram
- **21:30 BRT = 19:30 EST** — Threads
Hipótese rotulada: noite = scroll + comentário substantivo; escalonar 15 min permite conferir cada post antes do próximo. Não é dado medido da conta.

## Contas decididas/verificadas em 20/12 (leitura, nada postado)
- Facebook: Walter escolheu página/grupo nomeado e mandou https://www.facebook.com/share/1U6gTqTGmp/?mibextid=wwXIfr — link decodificado para https://facebook.com/people/Dicas-Ty/61594942054771/ : **Dicas Ty**, conta profissional, 6 seguidores (leitura pública 20/12). **Não é grupo e não é o perfil Walter Junio.** Se Walter gerencia/consegue postar como Dicas Ty: **[FALTA confirmar]** — `pages list` retornou consentimento profissional requerido e `profile info` retornou não acessível. Segunda: postar só como Dicas Ty; se não der, parar canal Facebook e reportar simples — **não cair para o perfil Walter Junio** sem Walter decidir de novo.
- Instagram: Walter decidiu final em 21/12 06:10 BRT **usar `@sharlentomashealthrecipes` hoje + aplicar bio e foto**, revertendo a decisão das 06:09 de manter `@aelive.co`. Motivo UGC/persona: Sharlen parece pessoa, `@aelive.co` parece marca; pessoa ganha guarda baixa/rotina/confiança. Bio+foto já aplicadas e verificadas pelo pai: bio South Florida zones 10–11, buy / don't buy yet / buy later, Season × Start × Ground, sources shown; foto de perfil não-anônima. `@aelive.co` conectado 0/0, mas **não usado hoje**. Sharlen não pode fingir teste/colheita que não fez — nenhum teste pessoal inventado. Não voltar para `@aelive.co` sem Walter decidir de novo. Card de aprovação mostra a conta exata.
- Threads: **`@wtf.walt`** conectado.

## Texto B — Facebook (colar inteiro)
Seed packet or transplant — in a South Florida December cart, one scores 4/10 and the other 10/10. Which one are you holding?

Guess before you scroll. The answer isn't the plant. It's the order.

Here's how I score it — Season, Start, Ground:
December in South Florida (zones 10–11) is transplant time, not spring. A healthy transplant in a container with clean mix: **10/10**. A seed packet today: **4/10** — it needs 4–8 weeks before it can even start. That same transplant in untested alkaline ground drops to **7/10** — right plant, ground decides.

My rule is simple: fail one gate, don't buy yet. That's the safe default — your money stays in your pocket until the plan passes.

No harvest promise. Sun, water, variety and frost still decide. The facts are UF/IFAS and free — I just turn your city, start and ground into one call: buy / don't buy yet / buy later.

Next score is yours. Tell me three things: your city or zone, what already died on you, and what you can't decide right now. I'll score your plan and give you the verdict before you pay for anything. [mapa3-fx-b]

## Instagram
Imagem: `mapa3-fx-b-instagram.jpg` (1080×1350, nota dividida 4/10 × 10/10, fonte UF/IFAS na imagem).
Legenda = mesmo texto B do Facebook acima (código `[mapa3-fx-b]` no fim).

## Threads (414/500 caracteres, mesma abertura B)
Seed packet or transplant — in a South Florida December cart, one scores 4/10 and the other 10/10. Which one are you holding?

December (zones 10–11) is transplant time. Seed needs 4–8 weeks first. Transplant in clean mix: 10/10. Untested alkaline ground: 7/10.

Fail one gate = don't buy yet. No harvest promise. Source: UF/IFAS.

Send city/zone + what died + what you can't decide. I'll score yours. [mapa3-fx-b]
Imagem opcional: mesma `mapa3-fx-b-instagram.jpg`.

Nota de formato: Threads encurta o corpo (limite 500) e Instagram leva imagem — abertura B e CTA iguais; diferença de canal/formato registrada, não é teste A/B/C.

## Medição (pré-registrada, não muda depois)
- Registro único: `../conc-revenue-19-12/operacao-bowtie/registro-unico-bowtie.csv` (0 linhas em 20/12), 1 linha por comentário/caso, incluindo negativo; `codigo_h=mapa3-fx-b`, canal Facebook/Instagram/Threads, data.
- Forte South independente: cidade/zona 10–11 + problema específico + 3 dados ou pede lista/preço. Autor repetido conta 1.
- **Vivo: ≥10 fortes em ≥2 canais.** Cinza 3–9: repetir 1 rodada. Kill: 0 forte em ≥30 substantivos South, ou forte <3, ou só-IFAS dominante, ou Central dominar.
- Janela Natal: medição fecha **quarta 23/12 à noite**; 24–27 só registra tardio sem veredito; denominador aberto = cinza-por-feriado, repetir 28/12, nunca kill.
- Views/like/palavra solta não decidem. HERBS segurada.
- Beta 10 vagas só pra fortes, decisão DFY primeiro, US$19 depois de útil via Cakto (confirmar antes), garantia Y depois do sinal e antes de cobrar.

## Agendamento
- Cron `mapa3-post-b-segunda-21-12`: segunda 21/12 ~20:55 BRT, postar na sequência 21:00 Facebook **Dicas Ty** / 21:15 Instagram **@sharlentomashealthrecipes** / 21:30 Threads **@wtf.walt**, com aprovação de cada publicação; se conta/página divergir do pack, parar aquele canal e perguntar simples.
- Cron `mapa3-medicao-fecha-quarta-23-12`: quarta 23/12 21:00 BRT, coletar comentários dos 3 posts, contar comentário a comentário no registro único, veredito vivo/cinza/kill/cinza-por-feriado pela regra acima.
