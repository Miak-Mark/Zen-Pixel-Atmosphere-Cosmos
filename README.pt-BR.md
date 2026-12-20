# 🌌 Zen Pixel Atmosphere Cosmos

**Tema de nebulosa para o Zen Browser**

*Leve uma nebulosa às barras do navegador sem mudar suas páginas.*

![Version | 0.1.6](https://img.shields.io/badge/Version-0.1.6-8b92c8) ![Status | Beta](https://img.shields.io/badge/Status-Beta-795bb3) ![Target | Linux and Windows](https://img.shields.io/badge/Target-Linux%20%7C%20Windows-4c9a83)

[English](README.md) · **Português (Brasil)**

---

> **Independente por padrão.** O Cosmos não exige o Zen Pixel Font Control nem modifica a tipografia. É um mod local não oficial, não uma publicação no catálogo de temas.
>
> **Validação da versão beta.** O instalador Linux foi testado em perfil simulado. O pacote Windows foi inspecionado, mas não foi executado no Windows. A aparência e o painel de opções não foram validados em uma sessão real do Zen durante esta preparação.

## 📖 Sumário

[Visão geral](#visão-geral) · [Recursos](#recursos) · [Requisitos](#requisitos) · [Instalação](#instalação) · [Personalização](#personalização) · [Modo alternativo](#modo-alternativo) · [Desinstalação](#desinstalação) · [Solução de problemas](#solução-de-problemas) · [Estrutura do projeto](#estrutura-do-projeto) · [Validação](#validação) · [Créditos e referências](#créditos-e-referências)

---

## Visão geral

O Cosmos é um mod local para o [Zen Browser](https://zen-browser.app/). Ele aplica uma textura de nebulosa embutida nas barras lateral e superior, enquanto o Zen continua controlando o fundo geral da janela. Não estiliza sites, muda a tipografia nem altera o layout ou o comportamento do modo compacto.

## Recursos

| Controle | Opções |
| --- | --- |
| Paleta | Aurora, Pulsar, Órion |
| Nebulosa lateral | Média, Intensa, Suave, Desligada |
| Nebulosa superior | Suave, Intensa, Desligada |
| Aba ativa | Feixe, Fio, Sem faixa |

A textura vem embutida no CSS. O tema não faz requisições externas para carregar a imagem.

## Requisitos

- **Linux:** Zen Browser e Python 3. Execute como usuário normal, sem `sudo`.
- **Windows 10/11:** Zen Browser, Windows PowerShell 5.1 e .NET Framework. Não exige administrador nem alteração das políticas do Windows.
- Acesso ao perfil ativo do Zen e ao arquivo `prefs.js`.

---

## Instalação

### 1. Baixe o pacote e localize o perfil

[ZIP para Linux](downloads/v0.1.6/Zen-Pixel-Atmosphere-Cosmos-0.1.6-Linux.zip) · [ZIP para Windows](downloads/v0.1.6/Zen-Pixel-Atmosphere-Cosmos-0.1.6-Windows.zip) · [SHA-256](downloads/v0.1.6/SHA256SUMS.txt)

Versões anteriores: [0.1.5](downloads/v0.1.5/) · [0.1.4](downloads/v0.1.4/)

Extraia o ZIP inteiro. No Zen, abra `about:support`, localize **Pasta do perfil** e copie o caminho da pasta que contém `prefs.js`. Feche todas as instâncias do Zen antes de continuar.

### 2. Instale no Linux

Abra um terminal na pasta extraída `Cosmos`, ao lado de `manage.py`. Substitua o caminho de exemplo pelo caminho do seu perfil e execute:

```bash
PROFILE='/caminho/absoluto/do/seu/perfil'

python3 manage.py install "$PROFILE"
python3 manage.py install "$PROFILE" --apply
```

O primeiro comando simula sem gravar nada. O segundo instala ou atualiza o mod e cria um backup `zpac-backup-*` dentro do perfil.

### 3. Instale no Windows

Execute `Instalar-Cosmos.cmd` como usuário normal. Escolha **Sim** para instalar ou atualizar, selecione `prefs.js` do perfil ativo, confira o caminho e confirme. O arquivo identifica o perfil; o instalador não o edita.

### 4. Ative e confira

Reabra o Zen e procure **Zen Pixel Atmosphere Cosmos** em **Zen Mods**. Se necessário, desative e reative o mod para recarregar o CSS.

---

## Personalização

Use as listas de opções em **Zen Mods**: **Paleta**, **Nebulosa lateral**, **Nebulosa superior** e **Aba ativa**.

## Modo alternativo

No Linux, se o mod não carregar, abra `about:config`, anote o valor original de `toolkit.legacyUserProfileCustomizations.stylesheets`, defina a preferência como `true` e feche o Zen. No mesmo terminal, com o caminho do perfil definido, execute:

```bash
python3 manage.py fallback "$PROFILE" --apply
```

Isso desativa a entrada local do Cosmos e adiciona um bloco próprio a `chrome/userChrome.css`, com as opções visuais padrão. Para voltar ao painel Zen Mods, refaça a instalação normal.

## Desinstalação

- **Linux:** Feche o Zen e execute `python3 manage.py uninstall "$PROFILE" --apply`. Se usou o modo alternativo, restaure a preferência de CSS apenas se nenhuma outra personalização depender dela.
- **Windows:** Feche o Zen, execute `Instalar-Cosmos.cmd` e escolha **Não** para desinstalar. Selecione o mesmo perfil e confirme.

Os backups permanecem no perfil. Não apague toda a pasta `chrome` do perfil.

---

## Solução de problemas

| Sintoma | O que conferir |
| --- | --- |
| O instalador não localiza o perfil | Use o perfil ativo indicado em `about:support`. |
| O mod não aparece ou não faz efeito | Se estiver visível, desative e reative o mod. Reinicie o Zen ou teste o modo alternativo no Linux. Se outro mod estilizar as mesmas barras, desative-o temporariamente para comparar. |
| A barra superior não mostra a nebulosa | Confira o controle da barra superior e se a barra de endereço está integrada à lateral. Esse layout pode ocultar o fundo superior. |

## Estrutura do projeto

```text
.
├── README.md
├── README.pt-BR.md
├── CHANGELOG.md
├── LICENSE.txt
├── downloads/v0.1.6/    # Pacotes Linux/Windows e hashes
├── linux/              # manage.py
├── windows/            # Instalar-Cosmos.cmd
└── mod/                # CSS, preferências e metadados compartilhados
```

Para rodar um instalador a partir do código-fonte, copie `mod/` para dentro de `linux/` ou `windows/`. Os ZIPs de distribuição já incluem essa pasta.

## Validação

| Teste | Resultado |
| --- | --- |
| Linux, perfil simulado do Zen | Simulação, instalação, reinstalação, modo alternativo, retorno ao modo de instalação pelo painel, remoção, backups e preservação de configurações alheias foram conferidos. |
| Windows | Pacote inspecionado; execução nativa não verificada. |
| ZIPs publicados | Os testes de integridade e os hashes SHA-256 dos dois pacotes foram conferidos. |

O comportamento visual, o painel de opções e a compatibilidade entre versões do Zen ainda precisam de testes no navegador real.

## Créditos e referências

- Tema Cosmos e arte da nebulosa por **Miak-Mark**.
- Instalador adaptado do [Zen Pixel Font Control](https://github.com/Miak-Mark/Zen-Pixel-Font-Control).
- Consulte [LICENSE.txt](LICENSE.txt) para os avisos de licença e os créditos de origem. Referência do Zen: [Edição de CSS em tempo real](https://docs.zen-browser.app/guides/live-editing).

Este projeto não é afiliado nem endossado pelo Zen Browser.
