# Guia do criador: como tirar o máximo do Editor Ninja

O Ninja é um editor de Reels que roda no seu computador, dentro do Claude Code. Ele edita **dois formatos**:
- **Tela dividida** (9:16 vertical): vídeo do assunto em cima, você embaixo, legenda no meio.
- **16:9** (horizontal): clima de cinema, legenda grande, takes reais por cima quando a fala pede.

Você manda o bruto e diz o formato. Ele decide o resto (cortes, legenda, música, takes) e entrega o vídeo pronto.

---

## 0. Esta pasta é a memória do seu editor
O Ninja trabalha **sempre nesta pasta**. É aqui que ele guarda seus vídeos, as edições e a **memória**: cada vídeo editado e cada ajuste que você pede ficam registrados em `memoria/`, e ele vai conectando os padrões (o que você aprova, o que sempre pede pra mudar, como você fala). Quanto mais vocês editam juntos, mais ele edita do seu jeito.
- **Sempre abra esta mesma pasta** no Claude Code pra editar. Em outra pasta ele começa do zero.
- Não apague `memoria/`, `perfil/` nem o `CLAUDE.md`. Quer levar pra outro PC? Copie a pasta inteira.

## 1. Como pedir
```
Ninja, edita brutos/meu_video.mp4 em tela dividida
Ninja, edita brutos/meu_video.mp4 em 16:9
Ninja, ajusta o último: legenda maior e tira o take do carro
```
Quanto tempo leva depende do seu computador (o Ninja mede no setup): **PC forte** (placa NVIDIA + processador bom) até 10 minutos; **médio** uns 15; **mais simples** uns 20–25 (funciona igual, só demora mais). Ele te avisa no começo de cada edição. O vídeo final cai em `prontos/` (mais uma versão `_sem_musica`).

## 2. Como gravar pra edição ficar boa
O Ninja melhora o vídeo, mas não faz milagre com bruto ruim. O que mais faz diferença:
- **Áudio limpo é o mais importante.** Microfone de lapela ou o celular perto da boca. Sem ventilador, TV ou eco.
- **Luz na cara.** Janela na sua frente (nunca atrás). À noite, uma luz forte de frente.
- **Enquadramento:**
  - Tela dividida: grave em **vertical**, rosto no meio do quadro, com espaço acima da cabeça.
  - 16:9: grave em **horizontal**. Você de um lado do quadro (opinião/história) ou no centro (frases fortes).
- **Errou? Volte e repita a frase inteira.** Não precisa parar a gravação. O Ninja mantém a última versão boa e corta o erro.
- **Comece falando a 1ª frase útil** e termine no CTA. O que vier antes e depois ele corta.
- Formatos aceitos: mp4, mov. Vários arquivos curtos (ex.: takes de 8 s de avatar de IA) também: ele junta na ordem do nome (1, 2, 3...).

## 3. Material que sobe o nível (opcional, mas faz muita diferença)
- **Suas filmagens de celular** (rua, viagem, treino, bastidores, amigos, família): coloque em `biblioteca/broll/`. O Ninja usa como take em vídeo de história pessoal. Take seu > qualquer take da internet.
- **Um áudio que é a sua cara** (trend do TikTok, música de edit): mande o link ou o mp4. Vira o áudio padrão quando o clima do vídeo combina.
- **Prints reais** (resultado, depoimento, site) quando você citar algo concreto: jogue na pasta da edição ou em `biblioteca/broll/`. O Ninja **nunca inventa** número, print ou prova.

## 4. Como dar feedback (é assim que ele aprende o seu gosto)
- Seja específico: "a legenda tá pequena", "música alta", "esse take do 0:12 não tem nada a ver", "cortou minha frase no 0:30".
- Use o tempo do vídeo (0:12) sempre que puder.
- Quando um gosto é fixo ("odeio zoom", "sempre música mais baixa"), fale "**sempre**". O Ninja guarda na memória (`memoria/ajustes.md` e `perfil/perfil_criador.json`) e não erra de novo.
- Fala "**aprovado**" quando gostar: isso também vira memória.
- Gostou de algo? Fala também ("esse take ficou ótimo"). Ele guarda o que funciona.

## 5. O que esperar (e limites honestos)
- **Takes da internet:** o Ninja caça vídeos reais (gente filmando de celular) no YouTube, TikTok e Instagram. Nunca banco de imagem. TikTok e Instagram às vezes bloqueiam a busca automática: aí ele usa o que achou ou te pede um link.
- **Música:** escolhida pelo clima do que você fala. Se o Instagram silenciar por direito autoral, poste o `_sem_musica.mp4` e coloque o som pelo próprio app.
- **Velocidade:** com placa de vídeo NVIDIA a transcrição é rápida. Sem ela funciona igual, só mais devagar.
- **Conferência:** antes de entregar ele sempre confere os frames do vídeo (QA). Em PC mais simples faz uma prévia rápida antes do final.
- **Seus arquivos de `brutos/` nunca são alterados.**

## 6. Pastas do projeto
```
brutos/      seus vídeos crus (o Ninja nunca mexe)
prontos/     vídeos finais
edicoes/     uma pasta por edição (transcrição, plano, QA)
biblioteca/  musicas/, broll/ (suas filmagens), sfx/
perfil/      perfil_criador.json (quem você é + o que aprendeu com seus ajustes)
```

## 7. Versão de teste: achou erro? Reporta!
Esta é a **versão 1.33, de teste**. Qualquer erro (travou, deu mensagem de erro, vídeo saiu estranho, demorou demais):
1. Fale **"Ninja, reporta um erro"** e conte o que aconteceu.
2. Ele cria um arquivo `RELATORIO_DE_ERRO_<data>.md` nesta pasta (sem seus vídeos e sem dados pessoais).
3. Mande esse arquivo pro **Gustavo, no PV do WhatsApp ou no direct do Instagram**.

## 8. Outros problemas
- Diga "**Ninja, roda o setup de novo**": ele confere tudo e reinstala o que faltar.
- Vídeo com erro? Descreva o que viu e em que segundo. Ele corrige e renderiza de novo.
