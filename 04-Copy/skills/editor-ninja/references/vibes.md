# Vibe: como o Ninja decide o clima

Ordem de decisão:
1. **Receita** (references/referencias.md) → define layout, legenda, ritmo, quantidade de B-roll, SFX (quase sempre zero).
2. **Atmosfera da fala de hoje** → define a música e o tipo de take.
3. **Perfil** → só limites (o que o criador odeia, CTA, tom geral). Perfil intenso NÃO significa phonk em todo vídeo.

## Atmosfera da fala → música e takes
| O que ele fala (peso emocional) | Música (buscar no TikTok/YouTube) | Takes |
|---|---|---|
| Perda, tristeza, saudade (ex.: perdeu o cachorro) | piano triste / cinematic emocional / "sad edit audio" | lembranças, arquivo pessoal, cenas reais calmas |
| Superação, virada, "eu era X hoje sou Y" | cinematic que cresce, "motivational edit audio" | antes/depois, arquivo pessoal (W3) |
| Disciplina, foco, cobrança, raiva | hardstyle / phonk / "gym edit audio" (só aqui) | treino, rua à noite, trabalho real |
| Ambição, dinheiro, IA, oportunidade | trap/eletrônico escuro, "luxury edit audio" | prints reais, telas, carro, cidade (S3) |
| Alerta de saúde, dor, erro comum | tensa e baixa, ambiente, ou quase nada (S1/S2) | UGC de pessoas sentindo a dor |
| Dica / explicação calma | lo-fi/piano bem baixo ou nenhuma (S1) | UGC literal do que ele cita |
| Humor, dia a dia | áudio viral leve do momento | UGC engraçado/real |

Regras:
- Música é instrumental (ou slowed sem voz forte). Nada de voz cantada por cima da fala.
- **Voz sempre na frente, música audível.** O render mede e deixa a música ~15 dB abaixo (`abaixo_da_voz_db`, mínimo 12), ducking suave. Música protagonista = errado; música que ninguém ouve no celular (20 dB + ducking forte) também.
- Se o criador tem áudio padrão (`perfil.musica.padrao`), ele vem antes desta tabela.
- Lição/aula que USA uma história triste de exemplo não é vídeo triste: a atmosfera é a da lição (confiante), não a do exemplo.
- Se a fala é íntima/pesada e nada encaixa, sem música é melhor que música errada.
- Proibido: música genérica de banco (Pixabay etc.), "elevador"/corporativa.

## SFX (medido nas 6 referências)
- 16:9 (W1, W2, W3): **zero** SFX. Picos de som nos cortes iguais ou abaixo do acaso.
- Tela dividida: S1/S2 praticamente zero; S3 no máximo um whoosh baixo em troca forte de B-roll.
- **Nunca** SFX em entrada de legenda, destaque ou todo corte. Nunca som sintético.
- `sfx_auto` não existe mais. SFX só manual, máx. 3, com motivo escrito no direcao.md.

## Cor
- `cor: "auto"` (padrão): o render mede a luz. Gravação de dia → `natural_quente` leve. Noite → `nenhum` (já é escuro, não piora).
- Filtros noturnos (`noturno_frio`, `noturno_verde`, `escuro_intenso`) só em gravação já noturna. Em vídeo de dia o render bloqueia.
- Grão: 0 a 0,3. Vinheta: só noite/cinema (W3).
- Takes têm que combinar com a luz do A-roll (dia com dia, noite com noite).
