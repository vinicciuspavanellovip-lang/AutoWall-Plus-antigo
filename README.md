<p align="center"><img src="imagens/logo.png" width="112" alt="AutoWall Plus"></p>
<h1 align="center">AutoWall Plus</h1>
<p align="center">Vídeo como papel de parede no Windows 11. Leve, portátil e simples.</p>
<p align="center"><img src="imagens/tocando.png" width="560" alt="Janela do AutoWall Plus"></p>

## O que faz

- **Vídeo ou pasta inteira:** arraste para a janela e clique em **Aplicar**. Uma pasta vira playlist.
- **Pausa sozinho** quando uma janela maximizada ou em tela cheia cobre o fundo, e volta quando a tela fica livre.
- **Inicia com o Windows** e lembra o último vídeo.
- **Embaralhar**, **Parar** e linha de status com o que está tocando.
- **Português, inglês e espanhol**, tema claro e escuro.
- Não instala nada: é só extrair e abrir.

## Como usar

1. Baixe o ZIP em **Releases** e extraia em uma pasta.
2. Abra `AutoWall Plus.exe`.
3. Arraste um vídeo ou uma pasta para a janela e clique em **Aplicar**.

O Windows pode mostrar o aviso do SmartScreen, porque o programa não tem assinatura digital paga. O código-fonte está em [`src`](src/AutoWall-Plus.au3).

## Limites conhecidos

- **Várias telas é experimental:** ainda não foi testado em dois monitores reais.
- Testado no Windows 11. No Windows 10 ainda não foi testado.

## In English

Video wallpaper for Windows 11: drop a video or a folder, click **Apply**. It pauses when a window covers the desktop, starts with Windows and needs no installation. Multi-monitor support is experimental.

## Compilar

Com o [AutoIt 3](https://www.autoitscript.com/), compile `src/AutoWall-Plus.au3` com o Aut2Exe. Os programas `mpv`, `weebp` e as ferramentas da pasta `tools` vêm no ZIP da release. O arquivo-fonte foi recuperado do executável do AutoWall original e traz as bibliotecas padrão do AutoIt já embutidas; a parte do programa começa depois delas.

## Créditos e licença

- **AutoWall Plus:** [@ihpavanello](https://www.instagram.com/ihpavanello)
- **AutoWall original:** [SegoCode](https://github.com/SegoCode/AutoWall). Este projeto é uma versão derivada e **não é o oficial**.
- [mpv](https://github.com/mpv-player/mpv), [weebp](https://github.com/Francesco149/weebp) e fonte [Geist](https://github.com/vercel/geist-font) (SIL OFL 1.1).

Licença [GPL-3.0](LICENSE). Detalhes das mudanças em [ATRIBUICAO.md](ATRIBUICAO.md).
