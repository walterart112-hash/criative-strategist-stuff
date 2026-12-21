# Piloto Automático — do carro manual ao automático

> Walter não troca marcha. Walter dá destino e limites, e mantém a decisão final do que entra.
> Beto e Gutin trocam as marchas entre as 13 janelas. O sistema só para em 3 pedágios.

## 1. Entrada única de Walter (uma vez por projeto)

```text
DESTINO: o que precisa existir no fim (oferta/marca/peça) e pra quem
LIMITES: nicho, país, público, o que NÃO entra, prazo
TETO: orçamento máximo de gasto (ou "sem gasto")
CHECKPOINTS: promessa / preço / gasto — aprovar antes de seguir
```

Sem destino+limites, não liga o piloto. Campo faltando = `[FALTA]`, perguntar uma vez, não sonhar.

### Intenção de comando (backend, toda janela/rotina nasce assim)

Primeiros princípios = fundamento: É / Não É / Não sonhar / Não tirar + fonte primária pelo gatilho.
Intenção de comando = o que tem de ser verdade no fim mesmo se o plano quebrar. Não manda o como.

```text
Propósito: por que existe, em 1 frase
Tarefas-chave: 2-3 coisas que têm de acontecer; resto negociável
Estado final: foto conferível do pronto
Limites: É / Não é / Não sonhar / Não tirar + teto
Parar só em: promessa / preço / gasto
Como: livre, dentro dos limites
```

Se fonte, plano ou rota cair, troca o caminho — intenção não muda. Tarefa pode morrer; intenção continua mandando.

## 2. Quem troca as marchas

- **Beto (Integrador)** — decide próximo passo, confere coerência com sistema/marca, fecha ciclo. Não substitui Walter nos 3 pedágios.
- **Gutin (Coordenador)** — ordem, prazos, handoff, bloqueios. Não decide estratégia sozinho, não pula janela/checkpoint.
- **13 janelas** executam só o papel delas, cada uma com contrato É / NÃO É / NÃO SONHAR / NÃO TIRAR no seu `AGENTE.md`; skills idem no `SKILL.md`.

## 3. Rota padrão (marcha automática)

```text
Meca (low/nicho) → Peter + Peter2 (pesquisa/validação) → Pabe (swipe)
→ Derick (copy) → Diego (creative) → Albert (IA) / Rafaela (vídeo) / Jean (design)
→ Josue (web) → Luus (tráfego, só dentro do teto) → Gutin (status) → Beto (integra)
→ volta pra Meca/Peter com dado real (reclamação, métrica, comentário)
```

Regras da rota:
- Uma janela por vez por entrega; handoff com entrada/saída do `AGENTE.md` da janela.
- Uma skill = uma decisão; skill grande (Marcas, 47 seções) roda via orquestrador, uma sub-skill por vez.
- Entrega sem fonte/prova volta com `[FALTA]`, não avança disfarçada.
- Divergência (ex.: Peter vs Peter2) é saída, não erro a apagar.

## 4. Os 3 pedágios — só aqui para pra Walter

| Pedágio | O que Walter aprova | Sem aprovação |
|---|---|---|
| **1. Promessa** | ângulo, promessa/capa, mecanismo, o que entra na oferta | copy/assets não viram final |
| **2. Preço** | preço, garantia, formato/entrega | página/checkout não publica |
| **3. Gasto** | teto, regra de corte, escala | Luus não sobe nem escala campanha |

Fora dos pedágios, Beto/Gutin decidem e registram. Dentro, ninguém sonha número/promessa/gasto.

## 5. Contrato epistemológico (trava do piloto)

Toda janela e skill tem, no próprio arquivo:
- **É** — papel, entrada, saída.
- **NÃO É** — barreira do que não entra, mesmo que pareça útil.
- **NÃO SONHAR** — não inventar prova, número, promessa, etapa ou regra sem autorização de Walter. Faltou: `[FALTA]`.
- **NÃO TIRAR** — não apagar parte do sistema. Pular etapa/crença numa execução conforme consciência + pesquisa é normal, registrado com critério (ver `SISTEMA-INTERLIGADO.md`); apagar do mapa só com autorização de Walter.

## 6. Onde engasgou — log de erros

Todo engasgo vira linha em `LOG-ERROS.md`, no formato:
onde engasgou · por quê · regra que faltou · correção aplicada · virou regra nova? (sim/não)

Engasgo sem log = engasgo que volta. Erro repetido 2x = regra faltante vira proposta de mudança (seção 7), não improviso.

## 7. Registro de mudanças

Nada entra nem sai do sistema sem linha em `REGISTRO-MUDANCAS.md`:
o que mudou · por quê (evidência/log) · quem aprovou · onde foi aplicado.

- Mudança dentro dos limites e fora dos pedágios: Beto aprova e registra.
- Mudança de promessa/preço/gasto, de contrato É/NÃO É, ou remoção de etapa/janela/skill: só Walter aprova.

## 8. Saída pro Walter

Uma entrega só, conclusão primeiro:
1. O que foi feito por janela (1 linha cada)
2. `[FALTA]` e bloqueios, sem disfarce
3. Decisões nos pedágios, com opção recomendada e evidência
4. Erros logados e regra nova proposta, se houver

## 9. O que o piloto NÃO faz

- Não aprova promessa, preço ou gasto sozinho.
- Não inventa prova, número, depoimento, estudo ou resultado.
- Não pula janela/checkpoint pra andar mais rápido.
- Não remove etapa, janela ou skill porque travou — registra e propõe.
- Não muda contrato É/NÃO É sem Walter.

## Regra de comando do Walter (2026-12-11)
Comando não se repete. Integra no sistema e demonstra funcionando, com resultado. Parada só nos pedágios promessa/preço/gasto.


## Constituição primeiros princípios v2 (aprovada Walter 2026-12-21 05:40 -03)
8 princípios em `PRIMEIROS-PRINCIPIOS-CONSTITUICAO.md` / skill `primeiros-principios-constituicao`. Gate: elo da cadeia + entrada anterior + métrica + corte antes de produzir; framework sem métrica+corte = biblioteca; nenhuma peça sem distribuição+denominador. Governança e pedágios intactos.
## 10. Filtro oficial da hora do Walter — R$ 25.300 (decisão Walter, 2026-12-17)

- **Filtro único de todas as decisões:** hora do Walter valendo **R$ 25.300**. Não é preço de consultoria cobrado hoje; é o retorno que 1 hora de julgamento dele precisa criar ou destravar num ativo dele. Nenhuma decisão usa outra perspectiva de valor para a hora dele.
- **Como o valor aparece:** responsabilidade (accountability: nome, promessa, produto e placar dele), concentração (um mercado/audiência/oferta até prova repetível), propriedade (produto, audiência, lista, dados, marca, participação nas vendas — taxa fixa põe teto), alavancagem (mídia, código, IA e distribuição replicam o julgamento sem mais horas). Risco é de responsabilidade/concentração/propriedade, **sem risco de ruína**: nada de dívida ou aposta que quebre a família; capital entra depois da prova, reinvestindo lucro.
- **Exemplos de caminho de retorno de 1 hora:** produto US$ 19 deixando ~R$ 80 líquidos/venda → ~317 vendas atribuíveis à decisão; oferta de ticket maior → vendas suficientes para somar R$ 25.300 líquidos; participação de 10% → destravar R$ 253 mil em vendas.
- **Classificação de toda tarefa pelo filtro de R$ 25.300/hora:**
  - **Walter decide:** mercado, produto, promessa, preço, mecanismo, ângulo, gasto — os pedágios e o julgamento que só ele tem, sempre julgados pelo retorno em ativo que a decisão pode criar ou destravar.
  - **Neto executa/automatiza:** pesquisa, extração, montagem, rotina e registro — tudo que não exige o julgamento do Walter.
  - **Elimina:** tarefa sem caminho plausível para sustentar o filtro de R$ 25.300/hora e sem função de sustentação do sistema.
- Preparação infinita protegendo imagem = hora barata. Publicar imperfeito, ouvir não, ajustar com dado = risco certo.

## 11. Trava de uso imediato (decisão Walter, 2026-12-18)

- **Informação só entra amarrada a uso imediato e consistente, o mais rápido possível.** Pegar informação é permitido; guardar sem usar, não. Antes de pesquisar, extrair ou acumular, nomear: onde isso entra agora, em qual peça/decisão, e qual é o próximo uso concreto.
- **Prioridade máxima: usar os frameworks de conteúdo que já existem** para gerar tudo rápido — peça pronta para publicar (publish-ready), depois melhorar já no ar com dado real. Framework parado na dispensa não vale mais que framework rodando numa peça.
- **Acúmulo sem uso é rejeitado / perde prioridade.** Pesquisa, extração, swipe ou nota sem uso imediato nomeado sai da frente da fila; só volta quando tiver uso concreto amarrado. Não confundir dispensa cheia com sistema andando: sistema andando = peça gerada, pronta, melhorando no ar.
- **A trava não fura os pedágios.** Uso imediato acelera gerar e deixar pronto; não autoriza publicar/postar sem aprovação, nem decidir promessa, preço ou gasto sem Walter (§4). Pronto para publicar ≠ publicado. Melhoria já no ar vale para o que já foi aprovado e está no ar.
- **Leitura junto do §10:** pelo filtro único de R$ 25.300/hora, hora gasta acumulando informação sem uso imediato é hora barata; hora que destrava peça pronta e melhoria com dado é a que pode sustentar o filtro.

## 12. Crítica: útil × status — sem ruminação (insight Walter, 2026-12-18; Naval)

- **Fonte:** *O Almanaque de Naval Ravikant*, p. 31: status é lugar na hierarquia social; quem disputa status conquista status atacando quem cria riqueza. Walter, 2026-12-18: perceber o jogo de soma zero tira o valor da ruminação mental que a crítica pode causar.
- **Classificar antes de reagir:** crítica **útil** aponta fato verificável, erro concreto ou melhoria na coisa — mesmo dura, mesmo pública. Crítica de **status/plateia** precisa principalmente rebaixar alguém diante do grupo para subir posição relativa, sinalizar lucidez/moralidade e colher aprovação; não cria ativo.
- **Status não recebe ruminação nem tempo.** Não defender imagem, não montar réplica mental, não revisitar. Pelo filtro R$ 25.300/hora (§10) e trava de uso imediato (§11), ruminação sobre status é hora barata sem ativo, sem alavanca e sem uso.
- **Extrair só a correção factual, se houver:** separar qualquer fato verificável embutido, corrigir o que for verdade com uso imediato nomeado e descartar o resto. Sem fato novo, nada entra na fila.
- **Voltar ao ativo/uso:** próxima ação é a peça, decisão ou melhoria já nomeada. A pergunta de fechamento não é “como respondo?”, é “qual correção factual entra onde, agora?” — sem resposta, encerra.
