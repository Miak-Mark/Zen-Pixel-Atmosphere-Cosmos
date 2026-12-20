# Zen Pixel Atmosphere Cosmos · 0.1.6 beta

Mod local para o Zen Browser no Linux. O fundo geral da janela fica a cargo do Zen. Para atualizar, use install no mesmo perfil ou fallback se já utilizava esse modo. Use com ou sem o Zen Pixel Font Control. Não altera tipografia, largura, posição, comportamento do modo compacto ou páginas da web. A prévia HTML é uma simulação. A nebulosa no centro da prévia representa um arquivo de imagem aberto, sem substituir a página inicial.

## Instalar no Debian

1. Extraia o ZIP. Em about:support, copie o caminho da pasta do perfil em uso, onde fica prefs.js.
2. Feche o Zen completamente e abra um terminal na pasta Cosmos, ao lado de manage.py.
3. Substitua o caminho abaixo pelo seu. Execute como usuário normal, sem sudo.

```bash
PERFIL="/caminho/do/seu/perfil"
python3 manage.py install "$PERFIL"
python3 manage.py install "$PERFIL" --apply
```

O primeiro comando Python simula. O segundo aplica e cria um backup zpac-backup-* dentro do perfil. Guarde a pasta do instalador para remover depois.

4. Reabra o Zen e procure Zen Pixel Atmosphere Cosmos em Zen Mods. Se necessário, desligue e ligue o mod para recarregar o CSS. Experimente as opções Aurora, Pulsar e Órion. Cada barra tem sua própria intensidade. Em layouts com a barra de endereço integrada à lateral, o fundo superior pode ficar oculto. Se outra personalização pintar essas áreas, teste desativá-la temporariamente.

## Alternativa para uma versão do Zen que ignore o mod

Ative toolkit.legacyUserProfileCustomizations.stylesheets em about:config, anote o valor anterior e feche o Zen. No mesmo terminal, com PERFIL definido, execute

```bash
python3 manage.py fallback "$PERFIL" --apply
```

Isso desativa a entrada do Cosmos e coloca o CSS em um bloco próprio em chrome/userChrome.css. Use os padrões visuais nesse modo. Para voltar ao painel, repita a instalação normal.

## Remover

Feche o navegador e, com PERFIL definido como acima, execute

```bash
python3 manage.py uninstall "$PERFIL" --apply
```

O registro e o bloco alternativo do Cosmos são removidos. Os backups permanecem. Se mudou a preferência do modo alternativo, restaure o valor anterior caso nenhum outro CSS dependa dela.

## Origem e testes

Instalador adaptado de https://github.com/Miak-Mark/Zen-Pixel-Font-Control. Imagem pessoal Nebulosa Cósmica em Turbilhão embutida no CSS, sem acesso à rede. Testes em perfil simulado com registro do mod de fontes. A aparência, o modo compacto e o painel ainda precisam de validação no Zen real.
