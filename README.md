# Zen Pixel Atmosphere Cosmos

Tema local de galáxia para o [Zen Browser](https://zen-browser.app/). A nebulosa aparece nas barras lateral e superior, sem substituir o fundo geral do navegador nem estilizar páginas da web. Compatível em intenção com o Zen Pixel Font Control: o Cosmos não altera a tipografia.

**Versão 0.1.4 beta.** [ZIP para Linux](downloads/v0.1.4/Zen-Pixel-Atmosphere-Cosmos-0.1.4-Linux.zip) · [ZIP para Windows](downloads/v0.1.4/Zen-Pixel-Atmosphere-Cosmos-0.1.4-Windows.zip) · [SHA-256](downloads/v0.1.4/SHA256SUMS.txt). Três paletas (Aurora, Pulsar e Órion), intensidade independente por barra e três opções de destaque da aba ativa. O CSS usa uma textura embutida, sem downloads em tempo de execução.

## Linux

Baixe o ZIP **Linux** no link acima, extraia tudo e abra o Zen em `about:support`. Copie o caminho da pasta do perfil que contém `prefs.js` e feche o Zen completamente. No terminal, entre na pasta extraída `Cosmos` e execute:

```sh
PERFIL="/caminho/do/perfil"
python3 manage.py install "$PERFIL"          # simulação, não grava
python3 manage.py install "$PERFIL" --apply # instala ou atualiza
```

Use Python 3 como usuário normal, sem `sudo`. Abra o Zen e confira **Zen Mods → Zen Pixel Atmosphere Cosmos**. Em layouts com a barra de endereço integrada à lateral, o fundo superior pode não aparecer.

### Alternativa no Linux: userChrome.css

Se o mod não carregar pelo painel, ative `toolkit.legacyUserProfileCustomizations.stylesheets` em `about:config`, anote o valor anterior e feche o Zen. Rode `python3 manage.py fallback "$PERFIL" --apply`. Esse modo usa os padrões visuais via um bloco próprio em `chrome/userChrome.css`. Para voltar ao painel, rode o comando de instalação normal novamente.

### Remover no Linux

Com o Zen fechado, use `python3 manage.py uninstall "$PERFIL" --apply`. Os backups `zpac-backup-*` continuam no perfil. Caso tenha usado a alternativa de CSS, restaure a preferência anterior se nenhum outro tema depender dela.

## Windows 10 e 11

Baixe o ZIP **Windows**, extraia a pasta inteira, localize o perfil em `about:support` e feche o Zen. Abra `Instalar-Cosmos.cmd` como usuário comum. Escolha **Sim** para instalar/atualizar ou **Não** para remover. Selecione o `prefs.js` do perfil e confira o caminho antes de confirmar. O instalador usa Windows PowerShell 5.1 e .NET Framework. Ele não requer administrador nem altera as políticas do Windows.

## Código-fonte e compatibilidade

A pasta `mod/` é compartilhada pelos dois instaladores. Para testar pela árvore do repositório, copie `mod/` para dentro de `linux/` ou `windows/` antes de executar o instalador correspondente; os ZIPs já vêm montados.

O instalador Linux foi validado em perfil simulado: simulação sem escrita, instalação, atualização, fallback, retorno ao painel, remoção, backups e preservação de regras/mods alheios. O pacote Windows foi inspecionado, mas não executado no Windows. A aparência e o painel ainda não foram validados no Zen real durante esta preparação. O tema depende da interface atual do Zen e pode precisar de ajustes após atualizações. Veja a [documentação oficial sobre CSS de perfil](https://docs.zen-browser.app/guides/live-editing).

## Créditos

Tema e arte do projeto Cosmos: Miak-Mark. Instalador adaptado de [Zen Pixel Font Control](https://github.com/Miak-Mark/Zen-Pixel-Font-Control). A imagem de nebulosa está embutida no CSS. O aviso original de licença e os créditos de origem estão em [LICENSE.txt](LICENSE.txt). Não é um produto oficial do Zen Browser.
