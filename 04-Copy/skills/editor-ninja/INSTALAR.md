# Editor Ninja 1.33 (versão de teste): como instalar e começar

> ⚠️ **Versão de teste.** Pode ter erro. Achou qualquer problema, fale **"Ninja, reporta um erro"** dentro do Claude: ele monta um relatório. Mande pro **Gustavo, no PV do WhatsApp ou no direct do Instagram**.

O Editor Ninja edita seus Reels em **tela dividida** (9:16) e **16:9** direto no seu computador, pelo Claude Code.

## Você vai precisar
- **Claude Code** (app do Claude para desktop, aba Code, ou o `claude` no terminal), com plano pago do Claude.
- Windows 10/11 ou Mac. Uns **3 GB livres** e internet na primeira vez.
- Placa de vídeo NVIDIA é opcional (só deixa a transcrição mais rápida).

## 1. Instalar a skill (escolha um jeito)
**A) Pelo app do Claude (mais fácil):** em claude.ai, vá em Configurações, área de **plugins**, e envie o arquivo `editor ninja V1.33 - versão de teste.zip`. Se der erro no envio, use o jeito B e avise o Gustavo.

Ela aparece sozinha no Claude Code do app (aba Code). **Não roda no chat comum do claude.ai**: precisa do Python e do ffmpeg do seu computador.

**B) Na mão:** descompacte e copie a pasta `skills/editor-ninja` para:
- Windows: `C:\Users\SEU_USUARIO\.claude\skills\editor-ninja`
- Mac: `~/.claude/skills/editor-ninja`

## 2. Começar
1. Crie uma **pasta vazia só pro Ninja** (ex.: `Documentos\Editor Ninja - SeuNome`). Ela vira o cérebro do seu editor: vídeos, edições e a **memória** do seu gosto, que cresce a cada vídeo.
2. No app do Claude, aba **Code**, escolha essa pasta como pasta do projeto (no terminal: entre na pasta e rode `claude`) e digite: **Ninja, quero começar no meu projeto**
   - Se você abrir o Ninja em outra pasta (Downloads, Área de Trabalho...), ele para e te ensina a criar a pasta certa.
   - **Sempre abra essa mesma pasta** pra editar. Outra pasta = ele começa do zero.
3. O Ninja explica o que vai instalar e prepara tudo sozinho: confere o Python e o ffmpeg (se faltar, mostra o comando e pede pra rodar), instala as bibliotecas, baixa as fontes e o modelo de transcrição (~1,5 GB, uma vez só) e testa sua placa de vídeo. Leva de 5 a 15 minutos.
4. Ele faz até 7 perguntas rápidas sobre você (nicho, público, tom). Nenhuma sobre edição: isso é com ele.
5. No fim, cria as pastas do projeto e o **GUIA_DO_CRIADOR.md** (como gravar, como pedir, como dar feedback).

Se o Python não estiver instalado: Windows `winget install Python.Python.3.12`, Mac `brew install python`. Depois feche e abra o Claude Code.

## 3. Editar
Jogue o vídeo em `brutos/` e peça:
- **Ninja, edita brutos/meu_video.mp4 em tela dividida**
- **Ninja, edita brutos/meu_video.mp4 em 16:9**

Ajuste: **Ninja, ajusta o último: legenda maior no 0:12**

Deu erro de instalação no meio do caminho? **Ninja, roda o setup de novo**.
Qualquer outro erro: **Ninja, reporta um erro** e mande o relatório pro Gustavo (PV do WhatsApp ou direct do Instagram).
