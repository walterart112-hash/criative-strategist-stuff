# Parte 06 — detalhe: webinar, cashback e convite no WhatsApp

> Seções integrais 1–9 da parte-06 (transcrição linhas 4101–4897, ~04:02:56–04:50:51), em checklist pt-BR com palavras próprias: vias de backend, preço/cashback e sua operação, convite imediato com timer, métricas do fluxo, agenda seg/qui, recuperação de quem ficou fora e presença. Preservar números, nomes, ressalvas, dúvidas, contradições e limites ditos; não transformar hipótese, piada ou crença pessoal em fato comprovado; quando os falantes corrigem um número ou admitem não lembrar, as duas versões ficam registradas. Números são relato não verificado.

## 1. Transição: custo do front-end e entrada no back-end

- [ ] O trecho começa no meio de uma frase sobre custo.
- [ ] Esse custo representaria cerca de 50% da receita.
- [ ] Por isso, ele é descrito como um dos maiores custos da operação.
- [ ] O custo citado é o de vender o produto front-end.
- [ ] Depois do front-end, a conversa muda para o back-end.
- [ ] Na parte da oferta, já tinha sido mencionado um bônus.
- [ ] Esse bônus é um ingresso para a pessoa participar de uma aula.
- [ ] O entrevistador supõe que dentro dessa aula existe um pitch.
- [ ] Nesse desenho, a aula funcionaria como um webinar.
- [ ] A pergunta é dirigida a quem já tem uma VSL rodando.
- [ ] Também a quem já está escalando essa VSL.
- [ ] O objetivo dessa pessoa seria maximizar o lucro.
- [ ] Como vender, então, o produto back-end que foi criado?
- [ ] Seria por webinar?
- [ ] Seria por outro funil?
- [ ] Como esse back-end deveria ser desenhado?
- [ ] O pedido é explorar essa parte do negócio a partir daí.

## 2. As duas vias principais: webinar e time de vendas

- [ ] Existem algumas formas de vender o back-end.
- [ ] As duas principais seriam o webinar e o time de vendas.
- [ ] O webinar é apontado como a principal delas.
- [ ] Um time de vendas também é considerado bom.
- [ ] Outras vias existem.
- [ ] Dá para fazer lançamentos meteóricos.
- [ ] Dá para levar essa base para dentro de um lançamento.
- [ ] Dá para fazer “um monte de coisas”.
- [ ] Mesmo assim, para o convidado, a melhor via é o webinar.
- [ ] O entrevistador pergunta por que justamente essas duas são as principais.
- [ ] Para quem vem de lançamentos, o movimento natural seria fazer um lançamento.
- [ ] O que o webinar e o time de vendas têm de diferente?
- [ ] E por que o webinar, especificamente?
- [ ] Resposta: o webinar é mais fácil do que um lançamento.
- [ ] O convidado diz ter rodado inúmeros testes A/B sobre isso.
- [ ] Convidar alunos do front-end para um lançamento que já aconteceria é pior.
- [ ] Ou, no máximo, é muito parecido com o webinar.
- [ ] Criar um lançamento novo para esses alunos também não supera o webinar.
- [ ] Convidar para uma aula feita para alunos vence o lançamento que já existia.
- [ ] Um lançamento só para alunos é, na prática, o próprio webinar.
- [ ] A diferença é ser uma aula só, em vez de três aulas.
- [ ] Conclusão dele: o webinar é, honestamente, o melhor que existe para isso.

## 3. Preço da ascensão e cashback do que já foi pago

- [ ] O webinar é descrito como o melhor funil de ascensão deles.
- [ ] Nele, vende-se um produto de R$ 1.000.
- [ ] O preço cheio desse produto é R$ 1.500.
- [ ] Como o aluno já pagou R$ 300 no front-end, ele recebe R$ 500 de desconto.
- [ ] Com esse desconto, o valor cai para R$ 1.000.
- [ ] Se ele também pagou o upsell, soma-se o cashback do upsell.
- [ ] É nesse funil que a maioria sobe para o programa principal.
- [ ] O entrevistador interrompe para recuperar uma dúvida anterior.
- [ ] A dúvida é justamente sobre esse mecanismo de cashback.
- [ ] Como isso é administrado na prática?
- [ ] Seria algo como “entre com seu e-mail e ganhe o desconto”?
- [ ] Que tecnologia gera esses descontos automáticos?
- [ ] Como funciona?

## 4. Como o cashback é entregue na prática

- [ ] A resposta é que o processo é bem simples.
- [ ] O próprio convidado chama o método de meio arcaico.
- [ ] Provavelmente existe um jeito mais fácil.
- [ ] Mas o jeito atual funciona.
- [ ] O pitch é feito dentro da aula, no webinar.
- [ ] O preço apresentado é o cheio: R$ 1.000, na fala dele nesse momento.
- [ ] Antes de abrir as inscrições, eles avisam os alunos do upsell.
- [ ] O aviso é para ficar de olho no WhatsApp.
- [ ] Eles receberão uma mensagem privada com o link de cashback.
- [ ] Esse link devolve, em desconto, o que já foi pago.
- [ ] Esse aviso é dito explicitamente durante a aula.
- [ ] Operacionalmente, eles cruzam dois conjuntos de dados.
- [ ] Um é o de todos que estão no grupo do lançamento/webinar.
- [ ] O outro é o de quem comprou o upsell.
- [ ] Assim identificam quem está no grupo e comprou o upsell.
- [ ] Essas pessoas estão participando do webinar.
- [ ] No momento do pitch, enviam a mensagem pela API oficial para todos eles.
- [ ] A mensagem diz, em essência: “seu cashback está aqui”.
- [ ] A pessoa está assistindo ao webinar.
- [ ] A mensagem de WhatsApp aparece bem quando falam do cashback.
- [ ] Cerca de 5% erram e compram pelo preço cheio, na primeira estimativa.
- [ ] Nesse caso, eles simplesmente reembolsam o upsell.
- [ ] Assim a conta fecha, porque o reembolso equivale ao cashback.
- [ ] Não vira um problema.
- [ ] O entrevistador acha isso maluco e pergunta o motivo.
- [ ] Seria só empolgação?
- [ ] O convidado corrige a própria estimativa.
- [ ] Ele foi generoso ao dizer 5%.
- [ ] Na verdade, seria mais perto de 20%.
- [ ] O entrevistador chama isso de bizarro.
- [ ] Registra que entendeu.
- [ ] E retoma: o webinar vence o lançamento.
- [ ] É melhor levar os alunos para a aula-webinar.
- [ ] Pede então mais detalhes de como esse webinar funciona.

## 5. Convidar imediatamente depois da compra do front-end

- [ ] O entrevistador diz já ter percebido algumas coisas sobre webinars.
- [ ] A primeira é considerada superimportante.
- [ ] Assim que alguém entra no front-end, deve receber o convite.
- [ ] Quanto mais se espera para convidar para a aula, pior.
- [ ] A taxa de presença cai.
- [ ] A conversão também cai.
- [ ] Há um detalhe prático importante nessa automação.
- [ ] Ao montar a automação da API oficial do WhatsApp, é preciso um timer.
- [ ] O convite automático após a compra do front-end deve esperar 20 minutos.
- [ ] Vinte minutos é a duração da VSL do upsell.
- [ ] Assim, a pessoa não recebe o convite do webinar durante o upsell.
- [ ] Isso evita que ela saia do vídeo do upsell por causa da mensagem.
- [ ] É um cuidado necessário.
- [ ] Se o upsell dura 20 minutos, enviar aos 25 minutos, por segurança.
- [ ] Feito isso, a pessoa recebe a mensagem pela API oficial do WhatsApp.
- [ ] A mensagem dá boas-vindas ao produto.
- [ ] Diz que ali está o ingresso para a tal aula.
- [ ] Reforça que ela ganhou um ingresso gratuito para a aula.
- [ ] Apresenta a promessa do que será obtido nela.
- [ ] Pede o clique logo abaixo para se inscrever.

## 6. Métricas do convite e fluxo todo no WhatsApp

- [ ] Na primeira mensagem, o CTR é de 78%.
- [ ] Arredondando para baixo: três quartos das pessoas.
- [ ] Três quartos clicam para entrar e saber mais.
- [ ] Existe um pequeno fluxo de mensagens depois do clique.
- [ ] Esse fluxo mostra a data do próximo webinar.
- [ ] Eles rodam webinar toda semana.
- [ ] O fluxo traz a data do próximo webinar.
- [ ] Traz também o que a pessoa vai aprender, em tópicos.
- [ ] A explicação é descrita como superdidática.
- [ ] Na quarta mensagem, vai o link para entrar no grupo de alunos.
- [ ] O grupo é montado como grupo de lançamento.
- [ ] Tem a data do lançamento/webinar e o nome do evento.
- [ ] Então a pessoa entra no grupo.
- [ ] 88% de quem clicou na primeira mensagem clica para entrar no grupo.
- [ ] Na prática, basicamente todo mundo que clicou segue até o grupo.
- [ ] O entrevistador confirma o entendimento.
- [ ] Envia-se a API oficial com botão no WhatsApp para entrar no grupo.
- [ ] Ele pergunta se a primeira mensagem já é a do grupo.
- [ ] Não é.
- [ ] A primeira mensagem é para clicar e saber mais.
- [ ] Depois descrevem o evento.
- [ ] Na quarta mensagem, convidam para o grupo.
- [ ] Não há landing page nesse caminho.
- [ ] É tudo pelo WhatsApp.
- [ ] Inclusive a explicação do evento.
- [ ] Depois, o grupo.
- [ ] Em seguida há um follow-up do tipo “você conseguiu entrar?”.
- [ ] Se entrou, a orientação é marcar no calendário e guardar o horário.
- [ ] Se não entrou, a pessoa é direcionada ao suporte.
- [ ] O suporte verifica por que ela não conseguiu entrar.
- [ ] Mas, normalmente, as pessoas conseguem.
- [ ] A taxa citada nesse momento é de 98%.
- [ ] Atenção: 88% e 98% aparecem em falas diferentes do mesmo fluxo.
- [ ] As duas cifras ficam registradas, sem forçar uma reconciliação.
- [ ] O número do grupo é considerado muito relevante.
- [ ] Três quartos clicam na primeira mensagem.
- [ ] Depois, quase todo mundo entra no grupo.

## 7. Agenda: segunda e quinta, às 20h

- [ ] Depois de levar as pessoas ao grupo, vem a pergunta: o que fazer?
- [ ] No dia anterior ao webinar começa a sequência de aquecimento.
- [ ] O webinar roda duas vezes por semana.
- [ ] Os dias são segunda-feira e quinta-feira.
- [ ] O horário é às 20h.
- [ ] Quem entra na terça, na quarta ou na quinta até as 19h vai para a quinta.
- [ ] Essa pessoa recebe automaticamente a mensagem do webinar de quinta.
- [ ] Quem entra na quinta depois desse webinar vai para a segunda.
- [ ] O mesmo vale para quem entra de sexta até segunda.
- [ ] O trabalho operacional é basicamente trocar a data na automação da API.
- [ ] E criar um novo grupo com a nova data.
- [ ] Isso é descrito como super-fácil.
- [ ] As mensagens já estão prontas.
- [ ] São sempre as mesmas.
- [ ] Isso funciona porque os alunos são sempre novos.
- [ ] Um dia antes, enviam uma mensagem de boas-vindas ao grupo/evento.
- [ ] Avisam que é amanhã.
- [ ] No dia da aula, constroem a antecipação.
- [ ] As mensagens dizem que é hoje.
- [ ] Dizem quantas horas faltam.
- [ ] Dizem que falta uma hora.
- [ ] Perguntam onde a pessoa está.
- [ ] Nesse ponto é dito que o carrinho fica aberto por um dia.
- [ ] O detalhamento exato da janela do carrinho vem mais adiante.

## 8. Quem entra tarde e recuperação de quem ficou fora do grupo

- [ ] O entrevistador pergunta se as mensagens dependem do tempo até o webinar.
- [ ] Se faltam três dias, avisam que o webinar é em três dias?
- [ ] Se a pessoa entra no dia do webinar, ela não recebe as mensagens anteriores.
- [ ] Recebe só as mensagens daquele dia.
- [ ] Se entra faltando uma hora, recebe só a mensagem de uma hora.
- [ ] Isso é confirmado.
- [ ] Ela só estará no grupo por aquela hora.
- [ ] Não voltará para ver o restante das mensagens antigas.
- [ ] É por isso que essas mensagens ficam nos grupos.
- [ ] Além disso, existe um follow-up ativo.
- [ ] Ele mira quem não entrou automaticamente no grupo.
- [ ] Cerca de 30% não entram no grupo.
- [ ] Cerca de 25% não abrem a primeira mensagem.
- [ ] Logo, aproximadamente 30% ficam fora do grupo.
- [ ] Para esses 30%, cruzam a lista de alunos com a lista do grupo.
- [ ] Identificam quem ainda não entrou no grupo naquela semana.
- [ ] Enviam mais um convite para essas pessoas.
- [ ] O envio é pela API oficial.
- [ ] Na verdade, são dois convites adicionais.
- [ ] Um no dia anterior.
- [ ] Outro no próprio dia.
- [ ] Também enviam um lembrete no dia, pela API oficial.
- [ ] São as mesmas mensagens do grupo.
- [ ] Assim, existem dois canais alcançando a pessoa.
- [ ] Um é o grupo.
- [ ] O outro é a API oficial.
- [ ] São só esses dois canais.

## 9. Presença ao vivo: 45% a 55% do grupo

- [ ] A métrica seguinte é a de presença.
- [ ] Metade das pessoas do grupo entra ao vivo.
- [ ] A faixa citada é de 45% a 55%, dependendo do dia.
- [ ] Segunda-feira traz mais gente.
- [ ] O motivo disso é desconhecido para eles.
- [ ] A presença gira em torno dessa porcentagem do grupo.
- [ ] Depois vêm as métricas da aula em si.
