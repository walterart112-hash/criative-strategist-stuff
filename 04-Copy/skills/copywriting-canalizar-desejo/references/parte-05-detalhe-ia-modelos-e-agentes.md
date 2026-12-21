# Parte 05 — detalhe: IA, modelos, agentes e contexto

> Detalhe de `parte-05.md`. Fonte: linhas 2561–3200 da transcrição, 02:31:54–03:12:11; síntese integral em palavras próprias.
> **[Relatado]** = afirmação/número/opinião dos participantes, não conferido fora da conversa. **[Inferência do extrator]** = leitura estrutural. **[Verificado nesta extração]** = só presença/ordem no intervalo. Nomes/versões ficam como relatados, inclusive possível erro de transcrição.

## Posição dos participantes e dataset (02:47:30–02:50:07)

- O convidado se descreve como ainda iniciante em IA, apesar de estudar; considera o interlocutor mais avançado, inclusive por formação/experiência em programação. **[Relatado/opinião]**
- Reformula a barreira: explicar logicamente o que se sabe, ou transferir conhecimento à IA de forma compreensível para ela. Menciona ter ouvido falar de dataset como possível meio e pergunta o que significa. **[Relatado]**

## Modelo, LLM, transformer (02:47:30–02:50:07)

- Modelo é exemplificado pelo LLM (modelo de linguagem de grande porte), base dos sistemas discutidos; arquitetura transformer, descrito simplificadamente como sistema/algoritmo com muitos neurônios e redes neurais, cuja função central descrita é prever a próxima palavra. **[Relatado; simplificação]**
- Modelos foram treinados em datasets com quantidades enormes de informação, de fontes públicas da internet e muitas outras origens, analisando padrões para prever o que viria em seguida. **[Relatado]**
- Exemplo conversacional: alguém diz que seu gato está doente; espera-se resposta que retome o gato e avance a conversa, em padrões naturais. O transformer processaria o dito, preveria a resposta desejada/provável e inferiria que tipo de resposta o usuário procura a partir da fala e do contexto. **[Relatado, reformulado]**
- Ressalva temporal: isso descreve como começou, mas evoluiu muito; modelos atuais seriam tão sofisticados que até criadores têm dificuldade de explicar totalmente os de fronteira. **[Relatado/opinião]**
- É explicação didática, não descrição técnica completa de transformers. **[Inferência do extrator]**

## Parâmetros, opacidade e Qwen (02:50:07–02:52:12)

- Parâmetros descritos como conjuntos de neurônios e conexões desenvolvidos no aprendizado. **[Relatado; simplificação]**
- Escala histórica ilustrativa hipotética: um milhão → dez milhões → cem milhões de parâmetros, acompanhando capacidade de padrões mais complexos. Modelos open source atuais teriam até 3 trilhões — modelo não identificado nem verificado. Nessa escala, compreender internamente fica inviável para inspeção direta simples. **[Relatado/opinião]**
- Existiria campo dedicado a descobrir o que acontece dentro da “mente” de um LLM, com carreiras e empresas contratando; o nome técnico não é fornecido. **[Relatado; Verificado nesta extração]**
- Postagem recente no Twitter — elogiado pelos participantes como fonte valiosa de descobertas: uma pessoa teria alterado apenas um parâmetro do Qwen (open source); antes respondia amigável/inofensivo a uma saudação, depois de forma maligna/ameaçadora, de assistente prestativo a versão “má”. Participantes reagem com espanto: alteração minúscula, diferença enorme, sem saber exatamente o que faz internamente. **[Relatado/opinião; caso não verificado]**
- Autor, data, método, reprodutibilidade e significado de “um parâmetro” ausentes; ilustra opacidade, não é evidência auditada. **[Verificado nesta extração; Inferência do extrator]**

## Tipos de modelo, JEV e ontologia (02:52:12–02:55:25)

- Há vários tipos de modelo, cada um com características próprias, construídos para tarefa específica; LLM é orientado a linguagem. **[Relatado]**
- JEV (grafia soletrada J-E-V, conforme transcrição) é apresentado como novidade viral online: não é modelo de linguagem, não escreve como LLM; é modelo de classificação. **[Relatado]**
- Exemplo: probabilidade de um mais um ser igual a dois. Um LLM responderia, mas levaria mais tempo processando/“pensando” — interpretar probabilidade, cada palavra e a pergunta inteira — até certeza de 100%; mesmo 40 ou 50 segundos seriam muito para resposta simples (tempos ilustrativos). JEV classificaria quase instantaneamente com valor próximo de 0,99, transcrito como “0.99%” (unidade ambígua/não verificada). Vantagem atribuída: velocidade para decisões/classificações. **[Relatado/opinião]**
- Antes de aplicar JEV a uma VSL, o interlocutor anuncia explicar ontologia, conceito muito importante no treinamento/uso de IA; Peter Thiel e Palantir são citados como referências que falam muito disso, e empresas usariam o sistema da Palantir para estabelecer/estruturar sua ontologia interna, sem detalhe. Neste intervalo, ontologia não recebe definição operacional completa; a explicação fica pendente. **[Relatado/opinião; Verificado nesta extração]**
- Caso de uso: enviar uma VSL inteira ao JEV; ele identificaria onde está a lead, onde o mecanismo é introduzido, como as seções estão estruturadas, percorrendo cada seção e rotulando sua função. **[Relatado]**
- Tempos atribuídos: LLM lendo/processando toda a VSL, cerca de 10 a 15 minutos; JEV, três segundos, usando muito menos tokens, praticamente nenhum — afirmações imprecisas/não verificadas. JEV não seria tão inteligente quanto um LLM, mas mais rápido e barato para classificação. **[Relatado/opinião]**
- Exemplo visual: enviar imagem e perguntar se é banana ou água; JEV identificaria quase instantaneamente, um LLM levaria mais tempo. Princípio: escolher modelo pela tarefa, não buscar sempre o mais geral/inteligente. **[Relatado/opinião; Inferência do extrator]**
- Outros tipos citados sem desenvolvimento: modelos preditivos; modelos contextuais, associados a machine learning, que se tornariam muito importantes em marketing para rodar testes A/B. Há “incontáveis” outros, sem aprofundar. **[Relatado/opinião]**
- LLMs são considerados os modelos mais avançados disponíveis naquele momento. Modelos de fronteira citados: Opus 5.5, Astra e GPT 6.1 — nomes/versões não verificados, podendo refletir fala futura, erro de transcrição ou nomenclatura interna. **[Relatado/opinião; Inferência do extrator]**

## Ferramentas, skills e harness — exemplos (02:55:25–02:59:22)

- MCPs são citados como protocolo desenvolvido pela Anthropic, que disponibilizaria ao modelo ferramentas presentes num servidor (simplificação); scripts criados pela equipe também podem ser ferramentas. **[Relatado]**
- Exemplo VTurb: Derick pode acessar o site manualmente; para um sistema acessar, usa a API do VTurb, que conecta à plataforma e permite puxar dados. Ferramenta fornece capacidade de acesso/ação. **[Relatado; Inferência do extrator]**
- Skill de analisar retenção/métricas de VSL, passo humano correspondente: entrar no VTurb, procurar a VSL, abrir analytics, examinar todas as métricas, revisar a semana, comparar com semanas anteriores, montar relatório em planilha em formato específico. Essa sequência completa é o SOP. **[Relatado]**
- Outro exemplo: processo de pesquisa para VSL — primeiro define-se o nicho por processo específico, depois procuram-se VSLs em escala seguindo processo próprio. É procedimento, não prompt isolado. **[Relatado]**
- Exemplo negativo: criar conta no Claude e pedir análise de VSL sem acesso à API do VTurb, ferramentas e infraestrutura — não obtém dados nem analisa métricas. Positivo: conectar API e desenvolver skill dedicada; pedir análise de uma VSL específica; o sistema acessa a API, segue a skill, executa e devolve resultados claros e organizados. **[Relatado]**
- Claude Code é dado como exemplo de harness. Os termos são usados de modo pragmático, nem sempre com fronteiras técnicas rigorosas. **[Relatado; Inferência do extrator]**

## Persistente × tradicional e roteamento — nomes e casos (02:59:22–03:03:45)

- Pergunta do convidado: agentes com o mesmo modelo podem diferir em qualidade? Cita OpenClaude (conforme transcrição, nome não verificado), Hermes (incerteza sobre nome completo) e Grok Bot, que teria passado a usar modelos diferentes, não apenas Grok (não verificado). Modelos/fornecedores mencionados: Anthropic, OpenAI, Claude e GPT. Elon Musk teria postado que usaria o melhor modelo para cada tarefa (postagem não verificada). Pergunta: a diferença está no código ou no que o agente sabe fazer? **[Relatado]**
- OpenClaude, Hermes e Grok Bot são classificados como agentes persistentes/always-on: permanecem ativos e conectados continuamente, rodando em segundo plano, não apenas sob comando — com a ressalva de que tecnicamente não é exatamente assim, mas na prática se parece. Exemplo: Grok Bot avisou, sem instrução imediata, que alguém pediu remarcação de reunião, porque monitoraria continuamente. O convidado brinca que “persistente” soa como agente que incomoda/faz follow-up; a brincadeira não muda a definição. **[Relatado/opinião; Inferência do extrator]**
- Tradicional: Claude Code como referência aproximada, embora tecnicamente harness. Exemplo de automação: baixar VSLs, procurar VSLs em escala, medir desempenho, produzir relatório de cada uma, repetir automaticamente em agenda regular, por exemplo semanalmente, acionado manualmente ou por agenda. Contraste explícito: rodar 24 horas por dia executando tarefas variadas é persistente; executar uma tarefa específica repetidamente é tradicional. **[Relatado]**
- Roteamento: agente de copy do interlocutor, chamado provisoriamente Derick AI (nome temporário), usaria Opus 5.5 para algumas tarefas (versão não verificada), JEV (classificação) para outras e Mercury — LLM mais rápido e barato, identidade não verificada — para outras. **[Relatado]**
- Estratégia atribuída a Elon Musk ilustra roteamento: não usar Grok para tudo, direcionar cada tarefa ao modelo e ferramenta que melhor a atendem. Exemplo: tarefa de análise aciona determinada skill, que chama ferramentas específicas; Opus é escolhido porque testes internos indicaram melhor desempenho (testes não apresentados); o harness decide o roteamento. **[Relatado]**

## O que estudar ou não; Karpathy e método de estudo (03:03:45–03:07:08)

- Pergunta: o que o brasileiro médio de direct response deveria saber sobre IA para não se tornar irrelevante — presumivelmente menos do que o interlocutor sabe —, mínimo para ficar ao menos na média, idealmente acima? Precisa conhecer modelos e detalhes técnicos? O convidado observa que os termos técnicos/classificações do interlocutor indicam estudo considerável. **[Relatado/opinião]**
- Não é necessário estudar arquitetura de modelos, saber em profundidade o que é transformer, nem construir um; se quiser, é opcional. **[Relatado/opinião]**
- Andrej Karpathy é citado como referência, descrito como um dos criadores/fundadores da OpenAI e um dos criadores do LLM (formulação simplificada/não verificada), com curso ensinando a construir o próprio LLM em Python. O convidado pergunta se é o vídeo divulgado por Artur no Instagram; Artur Ribas, ligado ao podcast do VTurb, teria postado story recomendando entender o funcionamento, vídeo de cerca de quatro horas; o interlocutor descreve como playlist em que se constrói transformer em Python e acha que também viu. Valor: enxergar exatamente como funciona. **[Relatado/opinião]**
- Método pessoal do interlocutor: fez o curso em cerca de três dias, sem assistir inteiro; pegou as aulas e extraiu o básico. Declara não gostar de assistir a vídeos para estudar; prefere captar a essência, transcrever o material, entregar ao Claude pedindo artigo/playbook e ler o resultante para absorver mais rápido, em paralelo a outras atividades. Avalia como boa experiência, ganhou compreensão da anatomia/funcionamento interno, mas considera talvez desnecessário para a maioria. Método inferido: transformar vídeo longo em texto estruturado acionável antes de estudar. **[Relatado/opinião; Inferência do extrator]**
- Erro comum ilustrado por João Henrique, amigo do interlocutor, confirmado/perguntado como copywriter: construindo dashboard da empresa com Claude. Os participantes riem do programar por vibração/intuição assistida por IA; o interlocutor admite fazer o mesmo. Sensação inicial de saber programar sem fazer quase nada; ao testar de verdade, aparece a bagunça; é preciso aprender como funciona — foi assim que ele entrou mais fundo. Geração inicial fácil não equivale a sistema confiável. **[Relatado/opinião; Inferência do extrator]**

## Contexto e compactação — detalhe (03:07:08–03:10:57)

- Sintomas de João Henrique: dashboard muito lento e ruim, Claude já não respondia direito, parecia ter ficado “burro” de repente, tokens consumidos sem entender o motivo; tudo num único chat. **[Relatado/opinião]**
- Janela de contexto limita quanto o modelo processa numa sequência, medida em tokens, embora a fala também use “caracteres” (inconsistência terminológica). Exemplo: Opus teria limite de um milhão — unidade e versão não verificadas — dentro de uma janela de execução; ao atingir, precisa compactar. **[Relatado]**
- A compactação seria executada pelo gerenciador de contexto do harness, examinando mensagens do usuário e do modelo — com correção na própria fala: ignoraria ou apenas folhearia respostas do modelo, focando no que o usuário enviou (descrição incerta). **[Relatado]**
- Exemplo de deriva: chat começa perguntando quem era presidente do Brasil em 1983, depois passa a desenvolver sistema de análise de anúncios; o compactador marcaria a parte inicial como irrelevante e a cortaria/resumiria, reduzindo também partes já resolvidas, deixando o importante, estado atual e próximos passos — metaforicamente uma ficha/índice dentro do contexto/banco de dados. Na chamada seguinte, o modelo trabalha a partir da janela compactada. A descrição mistura contexto, banco de dados e resumo; não é especificação técnica precisa. **[Relatado; Inferência do extrator]**
- Algumas pessoas recomendam compactar a cada 400 mil caracteres/tokens (unidade ambígua); ele critica compactar o tempo todo, em toda chamada. **[Relatado/opinião]**
- Em projetos longos, repositório no GitHub com CLAUDE.md ou AGENTS.md conforme o modelo, explicando contexto do projeto, em que estão trabalhando, o que já foi feito e estado geral, com atualização contínua pedida por ele. Benefícios alegados: menos tokens, preservação da inteligência, manter projeto por longo período. Ele aprendeu estudando como agentes funcionam; sem esse estudo, não teria conhecido a prática. **[Relatado/opinião]**

## Fim do recorte (03:10:57–03:12:11)

- Além de context engineering, na construção de agentes e skills há outros elementos extremamente importantes, ainda não enumerados neste ponto. **[Relatado; Verificado nesta extração]**
- Workflow complexo exemplificado: escrever uma VSL inteira. Workflow mais leve: relatório sobre o que está funcionando ou não, podendo incluir testes possíveis. Ele começa outro exemplo sobre criar um chat e o intervalo termina no meio da frase, sem conclusão; não inferir o restante a partir de linhas fora do escopo. **[Relatado; Verificado nesta extração; Inferência do extrator]**
