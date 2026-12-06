<div align="center">

[ **English** ](README.md) &nbsp;•&nbsp; [ **Türkçe** ](README.tr.md) &nbsp;•&nbsp; [ **Deutsch** ](README.de.md) &nbsp;•&nbsp; [ **Español** ](README.es.md) &nbsp;•&nbsp; [ **Português (BR)** ](README.pt_BR.md) &nbsp;•&nbsp; [ **Français** ](README.fr.md)

<br/>

<img src="assets/sourcedock_128.png" width="96" alt="Logotipo do SourceDock" />

# SourceDock

**Aplicativo de desktop e gerenciador de pacotes Linux nativo em GTK 3.**

[![SourceDock CI](https://github.com/aliafacan/SourceDock/actions/workflows/ci.yml/badge.svg)](https://github.com/aliafacan/SourceDock/actions) [![Licença: GPL-3.0](https://img.shields.io/badge/License-GPLv3-blue.svg)](LICENSE)

</div>

O SourceDock reúne a busca, instalação, atualização e remoção de aplicativos APT, Flatpak, Snap e pacotes locais em uma interface responsiva. As consultas são assíncronas e os erros de cada provedor são mostrados separadamente.

## Novidades da versão 2.1.0

- **Acompanhamento ao vivo de atualizações em lote:** Cada aplicativo mostra seu estado real; é possível abrir os detalhes individuais ou todos e tentar novamente apenas as falhas que ainda têm atualização.
- **Colunas persistentes:** As larguras de Aplicativos instalados são salvas independentemente do idioma e valores truncados aparecem completos ao passar o mouse.
- **Datas Snap confiáveis e limpeza de atalhos:** Eventos locais do snapd fornecem as datas e atalhos de usuário inválidos são revisados após a remoção.

![Atualizações em lote — execução bem-sucedida, tema claro](docs/screenshots/v2.1.0/bulk-update-progress-success-light.png)
![Atualizações em lote — execução bem-sucedida, tema escuro](docs/screenshots/v2.1.0/bulk-update-progress-success-dark.png)
![Atualizações em lote — falha parcial, tema claro](docs/screenshots/v2.1.0/bulk-update-progress-failure-light.png)
![Atualizações em lote — falha parcial, tema escuro](docs/screenshots/v2.1.0/bulk-update-progress-failure-dark.png)

### Anteriormente em 2.0.0

- **Configurações em abas e política de atualizações:** Agendamentos independentes para APT/Nativo, Flatpak e Snap com salvamento instantâneo e controle do `snapd`.
- **Limpeza de disco e cache:** Inspecione e limpe cache APT, pacotes órfãos, revisões antigas do Snap e runtimes Flatpak.
- **Aplicativos de inicialização:** Abas de Usuário e Sistema para ativar, editar, testar e adicionar entradas.

![Permissões](docs/screenshots/v2.0.0/permissions-dark.png)
![Limpeza](docs/screenshots/v2.0.0/cleanup-dark.png)
![Inicialização](docs/screenshots/v2.0.0/autostart-light.png)

### Anteriormente em 2.0.0

- **Permissões de aplicativos:** uma janela com abas e ícone apresenta as informações de segurança de Flatpak, Snap e pacotes nativos. É possível adicionar ou remover pastas autorizadas para Flatpak e alterar as conexões Snap disponíveis.
- **Controles confiáveis:** o estado exibido muda apenas após o sucesso da operação. Cancelar a senha ou receber um erro mantém o estado anterior. Uma autorização Snap bem-sucedida é reutilizada por até 15 minutos.
- **Interface consistente:** o texto acompanha a escala do aplicativo e os controles de janela combinam melhor com os demais botões do cabeçalho.

## Melhorias da versão 1.4.11

- Melhor descoberta e atualização de pacotes Pacman; correções APT para multiarch e Linux Mint.
- Controles de janela aprimorados no KDE Plasma, Cinnamon e MATE, além de detalhes de operações mais legíveis.

## Melhorias da versão 1.4.10

- **Inicialização mais rápida:** a lista salva é reutilizada quando os bancos de pacotes e os indicadores de instalação não mudam. Alterações externas, cache expirado ou F5 iniciam uma nova varredura. O Antigravity é associado à classe definitiva da janela.
- **Listas estáveis:** após instalar, remover ou atualizar, apenas a fonte afetada é reconciliada, sem recarregar a página ou repetir a busca de atualizações.
- **Filtro Sistema separado:** runtimes Flatpak e pacotes base Snap instalados ficam visíveis mesmo sem atualizações. Sua remoção exige aviso claro e confirmação digitando o nome do pacote.
- **Continuar durante operações:** a busca e os filtros permanecem disponíveis. Gerenciadores diferentes podem trabalhar em paralelo; alterações na mesma base de pacotes entram em fila.
- **Alterar a fonte de um aplicativo:** instalações nativas, Flatpak e Snap equivalentes são reconhecidas. Instale em paralelo ou altere a fonte. A nova instalação é verificada antes de remover apenas a cópia antiga escolhida, sem purge. Perfis e sessões não são transferidos automaticamente.
- **Progresso mais claro:** uma única barra de progresso medido, registros detalhados opcionais, seletor de arquivos legível e melhores ícones e integração de janelas Electron portáteis.
- **Busca robusta:** Snap recebe até 15 segundos; resultados rápidos de outras fontes aparecem sem esperar. Tempos esgotados exibem mensagens traduzidas para tentar novamente, em vez de comandos internos.

Use [build.sh](build.sh) para empacotar e instalar as fontes atuais. O script verifica o checksum e instala ou reinstala com APT; solicita privilégios de administrador apenas para instalar.

```bash
./build.sh
```

## Capturas de tela

Novas capturas da versão 1.4.10: janelas principais em 1366×768 e diálogos em seu tamanho próprio.

![Loja e descoberta](docs/screenshots/v2.0.0/discover-light.png)
![Aplicativos instalados](docs/screenshots/v2.0.0/installed-dark.png)
![Central de atualizações](docs/screenshots/v2.0.0/updates-dark.png)

### Alterar a fonte de um aplicativo

![Alterar a fonte de um aplicativo](docs/screenshots/v1.4.10/source-switch-dark-pt_BR.png)

### Componentes compartilhados do sistema

![Componentes compartilhados do sistema](docs/screenshots/v1.4.10/system-dark-pt_BR.png)

Capturas do SourceDock 1.4.10 com metadados reais consultados em modo somente leitura; nenhuma operação de pacotes foi executada.

## Recursos

- Visões unificadas para aplicativos instalados, pacotes, atualizações e loja.
- Seções claras para loja, aplicativos instalados, atualizações, operações, pacotes do sistema, instalação de pacotes, configurações e ajuda; as atualizações são agrupadas em aplicativos, sistema, runtimes e firmware.
- APT como integração nativa principal; DNF, Pacman e Zypper são experimentais; Flatpak e Snap são opcionais.
- Pré-visualização de pacotes `.deb` com versão, arquitetura, dependências e status.
- Temas escuro, claro e do sistema, escala de 90–125 % e seis idiomas.
- Verificação periódica de releases do GitHub e autoatualização por DEB com SHA-256 verificado.
- Operações assíncronas seguras, com bloqueios, limites de tempo e proteção de credenciais.

## Instalação

Baixe o [SourceDock 2.1.0](https://github.com/aliafacan/SourceDock/releases/tag/v2.1.0) e o checksum:

```bash
sha256sum -c sourcedock_2.1.0_all.deb.sha256
sudo apt install ./sourcedock_2.1.0_all.deb
sourcedock
```

Quando uma nova versão está disponível, o SourceDock pode baixar o DEB do GitHub, verificar o checksum e abrir o fluxo normal de pré-visualização e autorização. A instalação sempre exige confirmação do usuário; depois é necessário reiniciar o aplicativo.

### Desinstalação

Para remover o SourceDock mantendo as configurações do usuário:
```bash
sudo apt remove sourcedock
```

Para remover completamente o SourceDock, a configuração do pacote e o cache local:
```bash
sudo apt purge sourcedock
rm -rf ~/.cache/sourcedock ~/.config/sourcedock
sudo apt autoremove
```

Se o pacote antigo `voltapp` estiver instalado:
```bash
sudo apt purge voltapp
```

## Compatibilidade

- Zorin OS 18.1: instalação real e ciclo APT verificados.
- Ubuntu 22.04 e 24.04: cobertos pelo fluxo CI com Xvfb/Openbox, unittest, Ruff, compileall e compilação `.deb`; não afirmamos aqui um resultado remoto atual.
- Debian 12: compatível; Debian 11 requer Python 3.10 ou mais recente.
- Fedora, openSUSE e Arch: suporte experimental, sem pacotes nativos por enquanto.

Consulte a [matriz de compatibilidade](docs/COMPATIBILITY.md).

## Desenvolvimento

Requisitos: Python 3.10+, PyGObject, GTK 3, Xvfb, Openbox e `dpkg-dev`.

```bash
python3 main.py
xvfb-run -a bash -c 'openbox >/dev/null 2>&1 & wm=$!; trap "kill $wm 2>/dev/null || true" EXIT; /usr/bin/python3 tools/run_tests.py --require-wm'
bash packaging/build_deb.sh dist
```

Veja o [guia de contribuição](CONTRIBUTING.md), o [código de conduta](CODE_OF_CONDUCT.md), a [política de segurança](SECURITY.md), a [arquitetura](docs/ARCHITECTURE.md), a [localização](docs/LOCALIZATION.md), o [changelog](CHANGELOG.md) e a [licença](LICENSE).
