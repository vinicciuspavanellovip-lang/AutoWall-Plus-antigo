# AutoWall Plus

Versão derivada do [AutoWall](https://github.com/SegoCode/AutoWall), de SegoCode, licenciado sob **GPL-3.0** (ver `LICENSE.txt`).

## O que mudou em relação ao original
- Playlist por tela: vários vídeos em sequência, com repetição e opção de aleatório (`playlistShuffle`).
- Pasta inteira como playlist (botão **Pasta**).
- Pausa automática quando uma janela cobre o fundo, e retomada ao liberar a tela (`pauseWhenCovered`).
- Botão **Parar**, último vídeo lembrado e linha de status com o que está tocando.
- O wallpaper volta sozinho se o Explorer reiniciar (processo `/watch`).
- Só encerra o mpv do wallpaper, nunca o que você usa para ver vídeos.
- Interface em português, inglês e espanhol (pasta `lang`). O idioma segue o do Windows; dá para fixar com `language=pt-BR` no `config.ini`.
- Verificação de atualização desativada: ela apontava para as releases do projeto original.
- Config com quebras de linha CRLF: o original tem quebras LF soltas, e o leitor de configurações ignora o arquivo inteiro nesse caso.

## Autoria e modificações
- Código original: SegoCode e colaboradores (AutoWall), GPL-3.0.
- Modificações desta versão: AutoWall Plus, por @ihpavanello, GPL-3.0. O código-fonte modificado está em `fonte/AutoWall-Plus.au3`.
- O AutoWall Plus não é o projeto oficial do autor original.

## Fonte
- Geist, de The Geist Project Authors (Vercel), SIL Open Font License 1.1 (`fonts/OFL.txt`). Pesos estáticos gerados a partir da versão variável.
